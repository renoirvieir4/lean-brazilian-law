#!/usr/bin/env python3
"""Local command line for the Brazilian law skill. JSON on stdout except for draft."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from corpus import Corpus, TEXTS
from dossier import assess, render


def root_dir():
    root = os.environ.get("BRAZILIAN_LAW_ROOT")
    # Never execute a lakefile from an unrelated client's working directory.
    candidate = Path(root).expanduser().resolve() if root else Path(__file__).resolve().parent.parent.parent.parent
    if not (candidate / "BrazilLaw/Joint.lean").is_file() or not (candidate / "tools/agent-data.sha256").is_file():
        raise ValueError("Set BRAZILIAN_LAW_ROOT to your trusted lean-brazilian-law checkout.")
    return candidate


def unique(items):
    obj = {}
    for k, v in items:
        if k in obj:
            raise ValueError("Duplicate JSON field")
        obj[k] = v
    return obj


def reject_number(number):
    raise ValueError("Use integers in the units of the model, without NaN or infinity.")


def read_json(name):
    text = sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")
    return json.loads(text, object_pairs_hook=unique, parse_float=reject_number, parse_constant=reject_number)


class Lean:
    """Build once per invocation. Neither case data nor document text belongs in argv."""

    def __init__(self, root):
        self.root = root
        self.built = False

    def __call__(self, domain, query=None):
        if not self.built:
            lake = shutil.which("lake") or str(Path.home() / ".elan/bin/lake")
            env = os.environ.copy()
            env.setdefault("LEAN_NUM_THREADS", "2")
            build = subprocess.run([lake, "-q", "build", "law"], cwd=self.root, env=env,
                                   stdout=subprocess.DEVNULL)
            if build.returncode:
                raise ValueError("Lean build failed. Check 'lake build law' in the repository.")
            self.built = True
        if query is not None and not isinstance(query, dict):
            raise ValueError("Expected one JSON query object.")
        args = [self.root / ".lake/build/bin/law", domain]
        if query is not None:
            args.append("-")
        result = subprocess.run(args, cwd=self.root, text=True, capture_output=True,
                                input=json.dumps(query, ensure_ascii=False), timeout=45)
        if result.returncode:
            raise ValueError(f"Invalid {domain} request. Check the exact Lean input schema.")
        if query is None:
            return [json.loads(line) for line in result.stdout.splitlines()]
        return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("verify", help="verify source and index hashes, then report coverage")
    search = commands.add_parser("search", help="find all terms, ignoring accents and case")
    search.add_argument("terms", nargs="+")
    search.add_argument("--domain", choices=TEXTS)
    search.add_argument("--limit", type=int, default=10)
    search.add_argument("--include-inactive", action="store_true")
    view = commands.add_parser("show", help="retrieve sources, annotations, references and findings")
    view.add_argument("refs", nargs="+", metavar="REF")
    view.add_argument("--article", action="store_true", help="expand each reference to its whole article")
    catalog = commands.add_parser("catalog", help="look up an exact unit in its Lean catalog")
    catalog.add_argument("ref")
    sample = commands.add_parser("samples", help="list exact Lean inputs and results")
    sample.add_argument("domain", choices=TEXTS)
    run = commands.add_parser("run", help="pass one query to Lean")
    run.add_argument("domain", choices=[*TEXTS, "compare"])
    for cmd in [run, commands.add_parser("review", help="review a structured argument against the snapshot"),
                commands.add_parser("draft", help="render a reviewed Portuguese working draft")]:
        cmd.add_argument("file", nargs="?", default="-", help="JSON file or - for stdin")
    args = parser.parse_args()
    root = root_dir()
    corpus, lean = Corpus(root), Lean(root)
    code = 0
    if args.action == "verify":
        result = corpus.summary
    elif args.action == "search":
        result = corpus.search(" ".join(args.terms), args.domain, args.limit, args.include_inactive)
    elif args.action == "show":
        result = []
        for ref in args.refs:
            if args.article:
                label = ref.partition("#")[0]
                if label not in corpus.articles or ("#" in ref and ref not in corpus.units):
                    raise ValueError(f"Unknown reference: {ref}")
                result.extend(corpus.show(unit) for unit in corpus.articles[label])
            else:
                result.append(corpus.show(ref))
    elif args.action == "catalog":
        unit = corpus.show(args.ref)
        result = dict(ref=args.ref, status=unit["status"], findings=unit["findings"],
                      entries=lean(unit["domain"], {"catalog": {"label": unit["label"], "path": unit["path"]}}))
    elif args.action == "samples":
        result = lean(args.domain)
    elif args.action == "run":
        query = read_json(args.file)
        if not isinstance(query, dict):
            raise ValueError("One JSON object is required.")
        result = lean(args.domain, query)
    else:
        data = read_json(args.file)
        result = assess(data, corpus, lean)
        code = 2 if result["open_items"] else 0
        if args.action == "draft":
            print(render(data, result))
            return code
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.TimeoutExpired, RecursionError) as exc:
        print(f"law: {exc}", file=sys.stderr)
        sys.exit(1)
