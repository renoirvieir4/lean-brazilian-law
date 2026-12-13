#!/usr/bin/env python3
"""Check the reading lint of the bill mechanically: every article of the batch has a file, every fault has a known
kind, a reason, and a quote that occurs word for word in the bill's words of its unit, and every other unit named
exists in the Code as the bill would amend it.

  python3 -I tools/bill_check.py --batch 03
  python3 -I tools/bill_check.py --all
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BILL = json.loads((ROOT / "data/bill/pl4.json").read_text(encoding="utf-8"))
AM = json.loads((ROOT / "data/bill/amended.json").read_text(encoding="utf-8"))
BATCHES = json.loads((ROOT / "review/bill/batches.json").read_text(encoding="utf-8"))
OUT = ROOT / "review/bill/out"
KINDS = {"contradiction", "conflictingFigures", "conflictingDefinition", "circular", "vacuousCondition", "gap",
         "wrongReference", "wrongWord", "missingWord", "extraWord", "punctuation", "staleName", "other"}
INS = {i["label"]: i for i in BILL["instructions"] + BILL["unnumbered"]}
UNITS = {(a["label"], u["path"]) for a in AM["articles"] + AM["livroVI"] for u in a["units"]}


def check(label):
    f = OUT / f"{label}.json"
    if not f.exists():
        return [f"{label}: file missing"]
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{label}: not valid JSON: {e}"]
    probs = []
    if d.get("art") != label:
        probs.append(f"{label}: \"art\" is {d.get('art')!r}")
    words = {u["path"]: u["words"] for u in INS[label]["units"]}
    for k, flt in enumerate(d.get("faults", [])):
        w = f"{label} fault {k}"
        if flt.get("kind") not in KINDS:
            probs.append(f"{w}: unknown kind {flt.get('kind')!r}")
        if flt.get("path") not in words:
            probs.append(f"{w}: path {flt.get('path')!r} is not a unit the bill writes in this article")
        elif not flt.get("quote") or flt["quote"] not in words[flt["path"]]:
            probs.append(f"{w}: quote not found word for word in the bill's words of {flt.get('path')!r}")
        if not str(flt.get("why", "")).strip():
            probs.append(f"{w}: empty why")
        for o in flt.get("other", []):
            if (o.get("art"), o.get("path")) not in UNITS:
                probs.append(f"{w}: other unit {o} does not exist in the amended Code")
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    sel = BATCHES if a.all else [b for b in BATCHES if b["batch"] == f"{int(a.batch):02d}"]
    probs = [p for b in sel for lab in b["articles"] for p in check(lab)]
    for p in probs:
        print(p)
    n = sum(len(json.loads((OUT / f"{lab}.json").read_text(encoding="utf-8")).get("faults", []))
            for b in sel for lab in b["articles"] if (OUT / f"{lab}.json").exists())
    print(f"{len(probs)} problem(s); {n} faults so far" if probs else f"OK ({n} faults)")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
