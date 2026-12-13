#!/usr/bin/env python3
"""Print a unit of the Constitution, the ADCT or an amendment's own articles, with its status and notes, or every unit of
an article. Labels as in the corpus: CF:5, ADCT:107-A, EC103:20; paths "" (caput), I, p2, pu, p8-A/II/d. A code's
article (CC:1.580, CP:97, L7492:4) is printed from the pinned code packages.

    python3 tools/cf_show.py CF:5 XLVII/b
    python3 tools/cf_show.py CF:226
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    label, path = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    if path in ("caput", '""', "''"):
        path = ""
    c = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    for i in c["instruments"]:
        for a in i["articles"]:
            if i["id"] + ":" + a["label"] != label:
                continue
            for u in a["units"]:
                if path is None or u["path"] == path:
                    print(f"{label} `{u['path'] or 'caput'}` [{u['status']}]: {u['words']}" +
                          (f"  ({'; '.join(u['notes'])})" if u.get("notes") else ""))
            return
    sys.path.insert(0, str(ROOT / "tools"))
    import cross_sweep as X
    w = X.load_words()
    hit = [(k, v) for k, v in w.items() if k[0] == label and (path is None or k[1] == path)]
    for (lab, p), (words, st, _) in hit:
        print(f"{lab} `{p or 'caput'}` [{st}]: {words}")
    if not hit:
        sys.exit(f"{label}: no such article")


if __name__ == "__main__":
    main()
