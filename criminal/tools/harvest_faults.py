#!/usr/bin/env python3
"""Collect the faults the rules-layer reading found, as confirmed by the second reading.

Input:  review/rules/out/<INS>_<number>.json (reviewed), data/faults-curated.json, data/faults-confirmations.json (if present:
        the verdicts of a third reading on faults the second reader added)
Output: data/faults-reading.json (fed to tools/faults_gen.py), results/fault-candidates.json (everything flagged, with
        its status: confirmed by two readings, added and confirmed by a third, added and pending, rejected)

A fault enters the proved-or-recorded list only when two independent readings agree on it: the first reader flagged it
and the second confirmed it, or the second reader added it and a third reading confirmed it.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "review/rules/out"
CUR = json.loads((ROOT / "data/faults-curated.json").read_text(encoding="utf-8"))
CONF_F = ROOT / "data/faults-confirmations.json"
CONF = json.loads(CONF_F.read_text(encoding="utf-8")) if CONF_F.exists() else []
KINDS = {"contradiction", "conflictingFigures", "circular", "conflictingDefinition", "vacuousCondition", "gap",
         "wrongReference", "wrongWord", "missingWord", "extraWord", "punctuation", "staleName", "expired"}


def main():
    curated_sites = {(tuple(f["site"]), f["kind"]) for f in CUR["faults"]}
    # a reading that repeats a fault the curated list already proves (a stale currency, a figure) is not listed twice
    curated_units = {tuple(f["site"]) for f in CUR["faults"]}
    # readings of a fault the curated list proves from another unit (data/faults-curated.json, suppressReading)
    suppressed = {(tuple(x["site"]), x["kind"]) for x in CUR.get("suppressReading", [])}
    conf = {(c["art"], c["path"], c["kind"], c["quote"]): c for c in CONF}
    out, cands = [], []
    for f in sorted(OUT.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for u in d.get("units", []):
            for flt in u.get("faults", []) or []:
                key = (d["art"], u["path"], flt.get("kind"), flt.get("quote"))
                sr = flt.get("secondReading", "")
                status = "pending"
                if sr == "confirmed":
                    status = "confirmed"
                elif sr == "added":
                    c = conf.get(key)
                    status = ("addedConfirmed" if c and c["verdict"] == "confirmed" else
                              "addedRejected" if c and c["verdict"] == "rejected" else "addedPending")
                cands.append({"art": d["art"], "path": u["path"], "kind": flt.get("kind"), "quote": flt.get("quote"),
                              "why": flt.get("why"), "other": flt.get("other", []), "status": status})
                if status not in ("confirmed", "addedConfirmed") or flt.get("kind") not in KINDS:
                    continue
                if ((d["art"], u["path"]), flt["kind"]) in suppressed:
                    continue
                if ((d["art"], u["path"]), flt["kind"]) in curated_sites or \
                        ((d["art"], u["path"]) in curated_units and flt["kind"] in ("staleName", "expired")):
                    continue
                fid = d["art"].split(":")[0] + "-X-" + hashlib.sha1("|".join(map(str, key)).encode()).hexdigest()[:8]
                out.append({
                    "id": fid, "kind": flt["kind"], "site": [d["art"], u["path"]], "words": flt["quote"],
                    "evidence": {"type": "reading", "quote": flt["quote"],
                                 "others": [[o["art"], o["path"]] for o in flt.get("other", [])],
                                 "why": flt["why"]},
                    "note": ("flagged by the first reading, confirmed by the second" if status == "confirmed"
                             else "added by the second reading, confirmed by a third"),
                    "introducedBy": "",
                })
    (ROOT / "data/faults-reading.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/fault-candidates.json").write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(out), "reading faults;", Counter(c["status"] for c in cands))


if __name__ == "__main__":
    main()
