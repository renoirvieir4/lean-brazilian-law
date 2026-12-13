"""Read-only local index over the source data used to generate the Lean libraries."""
import hashlib
import json
import unicodedata
from collections import defaultdict
from pathlib import Path

TEXTS = {"constitution": "corpus", "civil": "cc", "criminal": "corpus"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fold(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.casefold())
                   if not unicodedata.combining(c))


def key(label, path):
    return label + ("#" + path if path else "")


def qualify(domain, label):
    return "CC:" + label if domain == "civil" else label


def ancestors(ref):
    label, _, path = ref.partition("#")
    yield label
    if path:
        parts = path.split("/")
        for end in range(1, len(parts) + 1):
            yield key(label, "/".join(parts[:end]))


def rows(path):
    with path.open(encoding="utf-8") as file:
        for line in file:
            if line.strip():
                yield json.loads(line)


class Corpus:
    def __init__(self, root: Path):
        self.root = root
        manifest = root / "tools/agent-data.sha256"
        self.snapshot = digest(manifest)
        checksums = dict(line.split("  ", 1)[::-1] for line in manifest.read_text().splitlines())

        def verified(name):
            path = root / name
            if checksums.get(name) != digest(path):
                raise ValueError(f"Unverified data file: {name}. Review the change before use.")
            return path

        self.units, self.stats = {}, {}
        self.articles = defaultdict(list)
        self.findings, self.rules, self.refs = (defaultdict(list) for _ in range(3))
        self.targets = defaultdict(list)
        checked = {}
        for domain, dataset in TEXTS.items():
            data = json.loads(verified(f"{domain}/data/{dataset}.json").read_bytes())
            instruments = data.get("instruments", [data])
            before = len(self.units)
            for instrument in instruments:
                src = instrument["source"]
                file = f"{domain}/{src['file']}"
                if file not in checked:
                    checked[file] = digest(root / file)
                if checked[file] != src["sha256"]:
                    raise ValueError(f"Source hash mismatch: {file}")
                identifier = instrument.get("id", "CC")
                source = dict(file=file, sha256=src["sha256"], url=src["url"],
                              title=instrument.get("title") or src.get("title"),
                              excerpt=instrument.get("excerpt", False))
                for art in instrument["articles"]:
                    label = identifier + ":" + art["label"]
                    for u in art["units"]:
                        ref = key(label, u["path"])
                        if ref in self.units:
                            raise ValueError("Ambiguous unit: " + ref)
                        self.articles[label].append(ref)
                        self.units[ref] = dict(ref=ref, domain=domain, instrument=identifier,
                            label=label.removeprefix("CC:"), path=u["path"], status=u["status"],
                            kind=u["kind"], printed=u["printed"], words=u["words"],
                            notes=u["notes"], rubric=u.get("rubric"), source=source)
            self.stats[domain] = dict(instruments=len(instruments), units=len(self.units) - before,
                                      articles=sum(len(i["articles"]) for i in instruments))
            for rule in rows(verified(f"{domain}/results/rules.jsonl")):
                self.rules[key(qualify(domain, rule["art"]), rule["path"])].append(rule)
            for hit in rows(verified(f"{domain}/results/faults.jsonl")):
                self.findings[key(qualify(domain, hit["label"]), hit["path"])].append(hit)
            for edge in json.loads(verified(f"{domain}/data/refs.json").read_bytes()):
                site = edge["site"]
                self.refs[key(qualify(domain, site["art"]), site["path"])].append(edge)

        cross = list(rows(verified("constitution/results/cross/faults.jsonl")))
        self.summary = dict(snapshot=self.snapshot, domains=self.stats, units=len(self.units),
                            cross_findings=len(cross), source_files=len(checked),
                            annotations=sum(map(len, self.rules.values())))
        for hit in cross:
            self.findings[key(hit["label"], hit["path"])].append(hit)
            for article, path, _ in hit["targets"]:
                self.targets[key(article, path)].append(hit["id"])

    def warnings(self, ref):
        return [hit for parent in ancestors(ref) for hit in self.findings.get(parent, [])]

    def show(self, ref):
        if ref not in self.units:
            raise ValueError(f"Unit absent from snapshot: {ref}")
        return dict(self.units[ref], findings=self.warnings(ref),
                    referenced_by_cross_findings=self.targets.get(ref, []),
                    annotations=self.rules.get(ref, []), references=self.refs.get(ref, []))

    def search(self, query, domain, limit, include_inactive):
        words = fold(query).split()
        if not words or not 1 <= limit <= 100:
            raise ValueError("Supply search terms and a limit between 1 and 100.")
        matches = []
        for ref, u in self.units.items():
            if domain and u["domain"] != domain:
                continue
            if not include_inactive and u["status"] != "inForce":
                continue
            text = fold(" ".join([ref, u["rubric"] or "", u["words"]]))
            if all(w in text for w in words):
                matches.append(dict(ref=ref, status=u["status"], words=u["words"],
                                    excerpt=u["source"]["excerpt"],
                                    findings=[h["id"] for h in self.warnings(ref)]))
        return dict(total=len(matches), results=matches[:limit])
