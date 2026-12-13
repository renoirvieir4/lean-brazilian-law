#!/usr/bin/env python3
"""Check the logic sweep's findings mechanically: kinds, sites, quotes, verdicts.

  python3 -I tools/logic_check.py definitions        # review/logic/out/definitions.json
  python3 -I tools/logic_check.py --review figures   # the second reading: review/logic/review/figures.json
  python3 -I tools/logic_check.py --all

Every finding must have a known kind, a site that exists, a quote that occurs word for word in the site's words, and
every other unit named must exist with its quote in its words. A second-reading file must give a verdict
("confirmed" / "rejected") with a reason for every finding of the first reading, in order, and may add findings
("added") with the same fields.
"""
import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"conflictingDefinition", "conflictingFigures", "contradiction", "circular", "vacuousCondition", "figureSlip", "gap"}
FILES = [f for f in ["definitions", "figures", "figures2", "crimes", "rules", "vacuous", "vacuous1", "vacuous2", "vacuous3"]
         if (ROOT / "review/logic/input" / (f + ".md")).exists()]


def words_map():
    W = {}
    if (ROOT / "data/corpus.json").exists():
        c = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
        for i in c["instruments"]:
            for a in i["articles"]:
                for u in a["units"]:
                    W[(i["id"] + ":" + a["label"], u["path"])] = u["words"]
    else:
        c = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
        for a in c["articles"]:
            for u in a["units"]:
                W[(a["label"], u["path"])] = u["words"]
    return W


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def check_finding(f, W, where):
    p = []
    if f.get("kind") not in KINDS:
        p.append(f"{where}: unknown kind {f.get('kind')!r}")
    s = f.get("site") or {}
    key = (s.get("art"), s.get("path"))
    if key not in W:
        p.append(f"{where}: site {key} does not exist")
    elif not f.get("quote") or nfc(f["quote"]) not in nfc(W[key]):
        p.append(f"{where}: quote not found word for word in {key}: {str(f.get('quote'))[:70]!r}")
    for o in f.get("other", []):
        k = (o.get("art"), o.get("path"))
        if k not in W:
            p.append(f"{where}: other unit {k} does not exist")
        elif o.get("quote") and nfc(o["quote"]) not in nfc(W[k]):
            p.append(f"{where}: other quote not found in {k}: {o['quote'][:70]!r}")
    if not str(f.get("explanation", "")).strip():
        p.append(f"{where}: empty explanation")
    if f.get("severity") not in ("high", "medium", "low"):
        p.append(f"{where}: severity must be high, medium or low")
    return p


def check(name, review=False):
    W = words_map()
    first = ROOT / "review/logic/out" / f"{name}.json"
    if not first.exists():
        return [f"{first.relative_to(ROOT)} missing"]
    probs = []
    try:
        fs = json.loads(first.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{name}: not valid JSON: {e}"]
    if not review:
        for k, f in enumerate(fs):
            probs += check_finding(f, W, f"{name}[{k}]")
        return probs
    rf = ROOT / "review/logic/review" / f"{name}.json"
    if not rf.exists():
        return [f"{rf.relative_to(ROOT)} missing"]
    r = json.loads(rf.read_text(encoding="utf-8"))
    vs = r.get("verdicts", [])
    if len(vs) != len(fs):
        probs.append(f"{name}: {len(vs)} verdicts for {len(fs)} findings of the first reading")
    for k, v in enumerate(vs):
        if v.get("verdict") not in ("confirmed", "rejected"):
            probs.append(f"{name} verdict {k}: verdict must be confirmed or rejected")
        if not str(v.get("reason", "")).strip():
            probs.append(f"{name} verdict {k}: empty reason")
        if v.get("verdict") == "confirmed":
            f = dict(fs[k]) if k < len(fs) else {}
            f.update({x: v[x] for x in ("kind", "quote", "other", "explanation", "severity", "shape", "site") if x in v})
            probs += check_finding(f, W, f"{name} verdict {k}")
    for k, f in enumerate(r.get("added", [])):
        probs += check_finding(f, W, f"{name} added {k}")
    return probs


def main():
    args = sys.argv[1:]
    review = "--review" in args
    names = FILES if "--all" in args else [a for a in args if not a.startswith("--")]
    probs = []
    for n in names:
        probs += check(n, review)
    print("\n".join(probs) if probs else "OK")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
