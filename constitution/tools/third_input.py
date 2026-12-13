#!/usr/bin/env python3
"""Gather the faults the second reader added, for a third, independent reading.

A fault enters the fault list only when two readings agree. The first reader's faults are judged by the second; a
fault the second reader added has had one reading, so a third reader judges it, from the words alone.

Output: review/rules/third-input.md (each added fault: its unit's words, the other units' words, the claim)
        review/rules/third-input.json (the same, for tools/harvest_faults.py to match verdicts back)
The third reader writes data/faults-confirmations.json: [{"art", "path", "kind", "quote", "verdict", "reason"}].
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUFFIX = sys.argv[1] if len(sys.argv) > 1 else ""  # a round of the third reading: "-a", "-b"


def main():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    W = {(i["id"] + ":" + a["label"], u["path"]): u for i in corpus["instruments"] for a in i["articles"] for u in a["units"]}
    items = []
    done = set()
    for cf in sorted(ROOT.glob("data/faults-confirmations*.json")):
        for c in json.loads(cf.read_text(encoding="utf-8")):
            done.add((c["art"], c["path"], c["kind"], c["quote"]))
    for f in sorted((ROOT / "review/rules/out").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for u in d.get("units", []):
            for flt in u.get("faults", []) or []:
                if flt.get("secondReading") == "added" and (d["art"], u["path"], flt["kind"], flt["quote"]) not in done:
                    items.append({"art": d["art"], "path": u["path"], "kind": flt["kind"], "quote": flt["quote"],
                                  "why": flt.get("why", ""), "other": flt.get("other", [])})
    # faults a program or the kernel already finds at the same unit need no third reading: they are reported with that
    # evidence (tools/faults_gen.py), and the reading is set aside
    ff = ROOT / "results/faults.json"
    mech = {tuple(f["site"]) for f in (json.loads(ff.read_text(encoding="utf-8")) if ff.exists() else [])
            if f["evidence"]["type"] in ("listStop", "witnesses", "selfRef", "model", "missing", "inactive", "drafting", "figure")}
    items = [it for it in items if (it["art"], it["path"]) not in mech]
    md = ["# Third reading: faults the second reader added", "",
          "Judge each fault from the words alone. Confirm it only if the words themselves show it as described; reject "
          "it if it is a misreading, normal drafting (a rule and its exception, a special rule beside a general one), a "
          "policy question, or a citation of a revoked unit (found by the program). Write "
          "data/faults-confirmations" + SUFFIX + ".json as a list of {\"art\", \"path\", \"kind\", \"quote\", \"verdict\": "
          "\"confirmed\" | \"rejected\", \"reason\"}, one entry per fault below, copying art, path, kind and quote exactly.", ""]
    for k, it in enumerate(items, 1):
        u = W.get((it["art"], it["path"]))
        md += [f"## {k}. {it['art']} `{it['path'] or 'caput'}`: {it['kind']}", "",
               f"- words: {u['words'] if u else '(unit not found)'}", f"- quote: \"{it['quote']}\"", f"- claim: {it['why']}"]
        for o in it["other"]:
            ou = W.get((o["art"], o["path"]))
            md.append(f"- other unit {o['art']} `{o['path'] or 'caput'}`: {ou['words'] if ou else '(not found)'}")
        md.append("")
    (ROOT / f"review/rules/third-input{SUFFIX}.md").write_text("\n".join(md), encoding="utf-8")
    (ROOT / f"review/rules/third-input{SUFFIX}.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(items), "added faults for the third reading")


if __name__ == "__main__":
    main()
