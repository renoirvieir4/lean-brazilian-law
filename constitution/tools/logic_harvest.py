#!/usr/bin/env python3
"""Collect the logic sweep's findings that two readings agree on, as reading faults.

Input:  review/logic/out/<file>.json (first reading), review/logic/review/<file>.json (second reading: a verdict per
        finding, and findings added), review/logic/third.json (third reading of the added ones, and of any finding the
        first two readings did not share)
Output: data/faults-logic.json (fed to tools/faults_gen.py), review/logic/third-input.json (added findings awaiting a
        third reading)

A finding enters the fault list when the first reading reported it and the second confirmed it, or the second added it
and a third reading confirmed it. A finding that repeats a fault already listed (same unit, same kind) is listed once.

    python3 tools/logic_harvest.py [project root]
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
L = ROOT / "review/logic"


def key(f):
    return (f["site"]["art"], f["site"]["path"], f["kind"])


def main():
    third = {}
    tf = L / "third.json"
    if tf.exists():
        for t in json.loads(tf.read_text(encoding="utf-8")):
            third[(t["site"]["art"], t["site"]["path"], t["kind"])] = t
    out, pending = [], []
    for f in sorted((L / "out").glob("*.json")):
        first = json.loads(f.read_text(encoding="utf-8"))
        rf = L / "review" / f.name
        rev = json.loads(rf.read_text(encoding="utf-8")) if rf.exists() else {"verdicts": [], "added": []}
        for k, fd in enumerate(first):
            v = rev["verdicts"][k] if k < len(rev["verdicts"]) else None
            if v and v.get("verdict") == "confirmed":
                g = dict(fd)
                g.update({x: v[x] for x in ("kind", "quote", "other", "explanation", "severity", "shape", "site") if x in v})
                out.append((g, "found by the logic sweep's first reading, confirmed by the second"))
            elif v and v.get("verdict") == "rejected":
                # the first two readings disagree: a third settles it
                t = third.get(key(fd))
                if t is None:
                    pending.append(dict(fd, secondReading=v.get("reason", ""), disagreement=True))
                elif t.get("verdict") == "confirmed":
                    g = dict(fd)
                    g.update({x: t[x] for x in ("explanation", "severity", "quote") if t.get(x)})
                    out.append((g, "found by the first reading, rejected by the second, confirmed by a third"))
        for a in rev.get("added", []):
            t = third.get(key(a))
            if t is None:
                pending.append(a)
            elif t.get("verdict") == "confirmed":
                g = dict(a)
                g.update({x: t[x] for x in ("explanation", "severity", "quote") if t.get(x)})
                out.append((g, "added by the logic sweep's second reading, confirmed by a third"))
    seen, faults = set(), []
    for g, how in out:
        if key(g) in seen:
            continue
        seen.add(key(g))
        others = [[o["art"], o["path"]] for o in g.get("other", [])]
        faults.append({"id": g["site"]["art"].split(":")[0].replace(".", "") + "-G-" +
                       hashlib.sha1("|".join(map(str, key(g))).encode()).hexdigest()[:8],
                       "kind": g["kind"], "site": [g["site"]["art"], g["site"]["path"]], "words": g["quote"],
                       "evidence": {"type": "reading", "quote": g["quote"], "others": others, "why": g["explanation"]},
                       "note": g["explanation"], "severity": g.get("severity", ""), "shape": g.get("shape", ""),
                       "introducedBy": "", "how": how})
    (ROOT / "data/faults-logic.json").write_text(json.dumps(faults, ensure_ascii=False, indent=1), encoding="utf-8")
    (L / "third-input.json").write_text(json.dumps(pending, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(faults), "sweep findings two readings agree on;", len(pending), "added findings awaiting a third reading")


if __name__ == "__main__":
    main()
