#!/usr/bin/env python3
"""Check a reading of the cross-check (review/cross/out/<batch>.json), a review of it (review/cross/review/<batch>.json,
with --review) or the third reading (review/cross/third.json, with --third): shape, kinds, every site a unit in force of
the batch's code, every target a unit in force of the Constitution, every quote copied from its unit's words, and (first
reading) every article of the batch listed as read. Prints OK or the problems.

    python3 tools/cross_check.py cc-01
    python3 tools/cross_check.py --review cc-01
    python3 tools/cross_check.py --third
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cross_sweep as X  # noqa: E402

ROOT = X.ROOT
KINDS = {"contradiction", "conflictingFigures", "conflictingDefinition", "circular", "vacuousCondition", "gap", "staleName"}
SEV = {"high", "medium", "low"}
SHAPES = {"", "two rules", "two figures", "two meanings", "self-reference", "never applies", "past when written",
          "always true", "value covered by no branch", "case covered by no branch", "abolished name", "renamed body"}


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def is_const(label):
    return label.split(":")[0] in ("CF", "ADCT") or re.match(r"ECR?\d", label) is not None


def check_fault(f, words, batch_arts, where, probs):
    if not isinstance(f, dict):
        probs.append(f"{where}: not an object")
        return
    for k in ("kind", "site", "quote", "target", "explanation", "severity"):
        if k not in f:
            probs.append(f"{where}: missing '{k}'")
    if f.get("kind") not in KINDS:
        probs.append(f"{where}: kind {f.get('kind')!r} is not one of {sorted(KINDS)}")
    if f.get("severity") not in SEV:
        probs.append(f"{where}: severity {f.get('severity')!r}")
    if f.get("shape", "") not in SHAPES:
        probs.append(f"{where}: shape {f.get('shape')!r} is not one of {sorted(SHAPES)}")
    s = f.get("site") or {}
    key = (s.get("art", ""), s.get("path", ""))
    if is_const(key[0]):
        probs.append(f"{where}: the site must be the code's unit; the constitutional unit goes in 'target'")
    elif key not in words:
        probs.append(f"{where}: site {key} is not a unit of the codes")
    else:
        w, st, _ = words[key]
        if st != "inForce":
            probs.append(f"{where}: site {key} is not in force")
        if batch_arts is not None and key[0] not in batch_arts:
            probs.append(f"{where}: site {key[0]} is not an article of this batch")
        if squash(f.get("quote", "")) not in squash(w) or not f.get("quote", "").strip():
            probs.append(f"{where}: quote {f.get('quote')!r} is not in the words of {key}")
    tg = f.get("target")
    if not isinstance(tg, list) or not tg:
        probs.append(f"{where}: 'target' must list at least one unit of the Constitution (or of the code, for circular)")
        return
    for t in tg:
        tk = (t.get("art", ""), t.get("path", ""))
        if tk not in words:
            probs.append(f"{where}: target {tk} is not a unit of the corpora")
            continue
        w, st, _ = words[tk]
        if st != "inForce":
            probs.append(f"{where}: target {tk} is not in force")
        if not is_const(tk[0]) and f.get("kind") != "circular":
            probs.append(f"{where}: target {tk} is not a unit of the Constitution, the ADCT or an amendment")
        if not t.get("quote", "").strip() or squash(t.get("quote", "")) not in squash(w):
            probs.append(f"{where}: target quote {t.get('quote')!r} is not in the words of {tk}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    words = X.load_words()
    batches = {b["batch"]: b for b in json.loads((ROOT / "review/cross/batches.json").read_text(encoding="utf-8"))}
    probs = []
    if "--third" in sys.argv:
        f = ROOT / "review/cross/third.json"
        items = json.loads((ROOT / "review/cross/third-input.json").read_text(encoding="utf-8"))
        d = json.loads(f.read_text(encoding="utf-8"))
        if not isinstance(d, list) or len(d) != len(items):
            probs.append(f"third.json must be a list of {len(items)} verdicts, in the order of third-input.json")
        else:
            for k, (v, it) in enumerate(zip(d, items)):
                if v.get("verdict") not in ("confirmed", "rejected") or not v.get("reason"):
                    probs.append(f"entry {k}: verdict confirmed|rejected and a reason are required")
                if v.get("site") != it["site"] or v.get("kind") != it["kind"]:
                    probs.append(f"entry {k}: site and kind must be copied from third-input.json entry {k}")
    else:
        b = args[0] if args else sys.exit(__doc__)
        if b not in batches:
            sys.exit(f"no batch {b}")
        arts = set(batches[b]["articles"])
        if "--review" in sys.argv:
            first = json.loads((ROOT / f"review/cross/out/{b}.json").read_text(encoding="utf-8"))["faults"]
            d = json.loads((ROOT / f"review/cross/review/{b}.json").read_text(encoding="utf-8"))
            vs = d.get("verdicts", [])
            if len(vs) != len(first):
                probs.append(f"'verdicts' must have one entry per first-reading fault ({len(first)}), in order")
            for k, v in enumerate(vs):
                if v.get("verdict") not in ("confirmed", "rejected") or not v.get("reason"):
                    probs.append(f"verdict {k}: verdict confirmed|rejected and a reason are required")
                if v.get("verdict") == "confirmed":
                    merged = dict(first[k]) if k < len(first) else {}
                    merged.update({x: v[x] for x in ("kind", "site", "quote", "target", "explanation", "severity", "shape") if x in v})
                    check_fault(merged, words, arts, f"verdict {k}", probs)
            for k, f in enumerate(d.get("added", [])):
                check_fault(f, words, arts, f"added {k}", probs)
        else:
            d = json.loads((ROOT / f"review/cross/out/{b}.json").read_text(encoding="utf-8"))
            missing = sorted(arts - set(d.get("read", [])))
            if missing:
                probs.append(f"'read' lacks {len(missing)} articles of the batch, e.g. {missing[:5]}")
            for k, f in enumerate(d.get("faults", [])):
                check_fault(f, words, arts, f"fault {k}", probs)
            for k, h in enumerate(d.get("holdings", [])):
                if not isinstance(h, dict) or not h.get("art") or not h.get("case"):
                    probs.append(f"holding {k}: {{'art', 'path', 'case', 'note'}} required")
    print("OK" if not probs else "\n".join(probs))


if __name__ == "__main__":
    main()
