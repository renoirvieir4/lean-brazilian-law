#!/usr/bin/env python3
"""Check the rules-layer encoding mechanically.

  python3 -I tools/rules_check.py --batch 03     # one batch
  python3 -I tools/rules_check.py --all          # every batch

Checks, per article file review/rules/out/<INS>_<number>.json (label "CP:121" -> CP_121.json):
  - every in-force unit with words, other than a penalty line, appears exactly once, in order, and no other path appears
  - every rule has a known kind, non-empty who/what, and a quote that occurs word for word in the unit's words
  - every fault has a known kind, a why, and a quote that occurs word for word in the unit's words
  - every reference ({art, path}) names a unit of the Code that exists
  - a unit with no rules carries a note
Prints the problems, or OK.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
BATCHES = json.loads((ROOT / "review/rules/batches.json").read_text(encoding="utf-8"))
OUT = ROOT / "review/rules/out"

RULE_KINDS = {"crime", "penaltyChange", "extinction", "duty", "prohibition", "permission", "power", "right", "exemption", "definition",
              "presumption", "invalidity", "effect", "procedure", "other"}
FAULT_KINDS = {"contradiction", "conflictingFigures", "circular", "conflictingDefinition", "vacuousCondition",
               "gap", "wrongReference", "wrongWord", "missingWord", "extraWord", "punctuation", "staleName", "expired", "other"}
ART = {ins["id"] + ":" + a["label"]: a for ins in CORPUS["instruments"] for a in ins["articles"]}


def fname(label):
    return label.replace(":", "_") + ".json"


def is_pena(path):
    return re.fullmatch(r"pena\d*", path.split("/")[-1]) is not None


def unit_exists(art, path):
    a = ART.get(art)
    return a is not None and any(u["path"] == path for u in a["units"])


def check_article(label):
    probs = []
    a = ART[label]
    live = [u for u in a["units"] if u["status"] == "inForce" and not all(c in " .;:," for c in u["words"]) and not is_pena(u["path"])]
    f = OUT / fname(label)
    if not live:
        return probs
    if not f.exists():
        return [f"{label}: file missing ({f.relative_to(ROOT)})"]
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{label}: not valid JSON: {e}"]
    if d.get("art") != label:
        probs.append(f"{label}: \"art\" is {d.get('art')!r}, expected {label!r}")
    units = d.get("units")
    if not isinstance(units, list):
        return probs + [f"{label}: \"units\" missing or not a list"]
    got = [u.get("path") for u in units]
    want = [u["path"] for u in live]
    for p in want:
        if got.count(p) == 0:
            probs.append(f"{label}: unit {p!r} missing")
        elif got.count(p) > 1:
            probs.append(f"{label}: unit {p!r} appears {got.count(p)} times")
    for p in got:
        if p not in want:
            probs.append(f"{label}: unit {p!r} is not an in-force unit with words of this article")
    if [p for p in got if p in want] != [p for p in want if p in got]:
        probs.append(f"{label}: units not in the input's order")
    words = {u["path"]: u["words"] for u in a["units"]}
    for u in units:
        p = u.get("path")
        if p not in words:
            continue
        w = words[p]
        rules = u.get("rules")
        faults = u.get("faults", [])
        if not isinstance(rules, list):
            probs.append(f"{label} {p!r}: \"rules\" missing or not a list")
            continue
        if not rules and not str(u.get("note", "")).strip():
            probs.append(f"{label} {p!r}: no rules and no note saying why")
        for i, r in enumerate(rules):
            where = f"{label} {p!r} rule {i}"
            if r.get("kind") not in RULE_KINDS:
                probs.append(f"{where}: unknown kind {r.get('kind')!r}")
            for k in ("who", "what", "quote"):
                if not str(r.get(k, "")).strip():
                    probs.append(f"{where}: empty {k}")
            for k in ("cond", "exc", "refs"):
                if not isinstance(r.get(k, []), list):
                    probs.append(f"{where}: {k} must be a list")
            for k in ("when", "amt", "scope"):
                if not isinstance(r.get(k, ""), str):
                    probs.append(f"{where}: {k} must be a string")
            q = r.get("quote", "")
            if q and q not in w:
                probs.append(f"{where}: quote not found word for word in the unit's words: {q[:80]!r}")
            for ref in r.get("refs", []):
                if not isinstance(ref, dict) or not unit_exists(ref.get("art"), ref.get("path")):
                    probs.append(f"{where}: reference to a unit that does not exist: {ref!r}")
        if not isinstance(faults, list):
            probs.append(f"{label} {p!r}: \"faults\" must be a list")
            continue
        for i, flt in enumerate(faults):
            where = f"{label} {p!r} fault {i}"
            if flt.get("kind") not in FAULT_KINDS:
                probs.append(f"{where}: unknown kind {flt.get('kind')!r}")
            if not str(flt.get("why", "")).strip():
                probs.append(f"{where}: empty why")
            q = flt.get("quote", "")
            if not q or q not in w:
                probs.append(f"{where}: quote not found word for word in the unit's words: {q[:80]!r}")
            for ref in flt.get("other", []):
                if not isinstance(ref, dict) or not unit_exists(ref.get("art"), ref.get("path")):
                    probs.append(f"{where}: other unit does not exist: {ref!r}")
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    sel = BATCHES if args.all else [b for b in BATCHES if b["batch"] == f"{int(args.batch):02d}"]
    if not sel:
        sys.exit("no such batch")
    probs = []
    for b in sel:
        for lab in b["articles"]:
            probs += check_article(lab)
    for p in probs:
        print(p)
    n_rules = 0
    for b in sel:
        for lab in b["articles"]:
            f = OUT / fname(lab)
            if f.exists():
                try:
                    n_rules += sum(len(u.get("rules") or []) for u in json.loads(f.read_text(encoding="utf-8"))["units"])
                except Exception:  # noqa: BLE001
                    pass
    print(f"{len(probs)} problem(s); {n_rules} rules so far" if probs else f"OK ({n_rules} rules)")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
