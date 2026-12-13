#!/usr/bin/env python3
"""Batches for the unit-by-unit cross reading of the Civil Code and the criminal laws against the Constitution.

Every article of a code with a unit in force goes into one batch (about 250 units each, articles kept whole, the codes'
own order). Beside each article the batch prints the units of the Constitution, the ADCT and the amendments' own articles
in force that share the most rare words with it (at most three, cosine similarity at least 0.12): hints, not limits;
the reader looks up any other unit with tools/cf_show.py and tools/search.py.

Output: review/cross/batches.json (frozen once written: membership does not move when the hints change),
        review/cross/input/<batch>.md

    python3 tools/cross_batches.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cross_sweep as X  # noqa: E402

ROOT = X.ROOT
OUT = ROOT / "review/cross/input"
SIZE = 250


def code_articles():
    """[(code, label, [(path, words, status)])] in the codes' order; labels qualified (CC:1.790, CP:121, L7492:4)."""
    out = []
    cc = json.loads((X.CIVIL / "data/cc.json").read_text(encoding="utf-8"))
    for a in cc["articles"]:
        out.append(("cc", "CC:" + a["label"], [(u["path"], u["words"], u["status"]) for u in a["units"]],
                    " > ".join(x.get("title") or x.get("head", "") for x in a.get("ctx", [])[-2:])))
    pen = json.loads((X.PENAL / "data/corpus.json").read_text(encoding="utf-8"))
    for i in pen["instruments"]:
        for a in i["articles"]:
            rub = next((u.get("rubric", "") for u in a["units"] if u.get("rubric")), "")
            out.append(("penal", i["id"] + ":" + a["label"], [(u["path"], u["words"], u["status"]) for u in a["units"]], rub))
    return [x for x in out if any(st == "inForce" for _, _, st in x[2])]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    arts = code_articles()
    words = X.load_words()
    # constitutional units in force, as documents
    cunits = [(k, w) for k, (w, st, _) in words.items() if st == "inForce" and
              (k[0].split(":")[0] in ("CF", "ADCT") or k[0].split(":")[0].startswith("EC")) and w.strip()]
    docs = [X.toks(w) for _, w in cunits] + [X.toks(" ".join(w for _, w, st in units if st == "inForce"))
                                              for _, _, units, _ in arts]
    vecs = X.tfidf(docs)
    nc = len(cunits)
    inv = defaultdict(list)
    for j in range(nc):
        for t in vecs[j]:
            inv[t].append(j)

    def hints(k):
        v = vecs[nc + k]
        sc = defaultdict(float)
        for t, x in v.items():
            lst = inv.get(t, [])
            if len(lst) > 150:
                continue
            for j in lst:
                sc[j] += x * vecs[j][t]
        best = sorted(((s, j) for j, s in sc.items() if s >= 0.12), reverse=True)[:3]
        return [(s, cunits[j][0], cunits[j][1]) for s, j in best]

    bf = ROOT / "review/cross/batches.json"
    if bf.exists():
        batches = json.loads(bf.read_text(encoding="utf-8"))
    else:
        batches, cur, n, code = [], [], 0, None
        for c, lab, units, _ in arts:
            live = sum(st == "inForce" for _, _, st in units)
            if cur and (n + live > SIZE or c != code):
                batches.append({"batch": f"{code}-{sum(b['code'] == code for b in batches) + 1:02d}", "code": code, "articles": cur})
                cur, n = [], 0
            cur.append(lab)
            n += live
            code = c
        batches.append({"batch": f"{code}-{sum(b['code'] == code for b in batches) + 1:02d}", "code": code, "articles": cur})
        bf.write_text(json.dumps(batches, ensure_ascii=False, indent=1), encoding="utf-8")
    index = {lab: k for k, (_, lab, _, _) in enumerate(arts)}
    for b in batches:
        lines = [f"# Cross reading, batch {b['batch']}", "",
                 f"{len(b['articles'])} articles of the {'Civil Code' if b['code'] == 'cc' else 'criminal laws'}, every unit "
                 "in force, with the constitutional units that share the most rare words with each (hints only: look up "
                 "any other unit with `python3 -I tools/cf_show.py CF:5 XLVII` or search with "
                 "`python3 -I tools/search.py <words>`).", ""]
        for lab in b["articles"]:
            k = index[lab]
            _, _, units, rub = arts[k]
            lines.append(f"## {lab}" + (f" [{rub}]" if rub else ""))
            for p, w, st in units:
                if st == "inForce":
                    lines.append(f"- `{p or 'caput'}`: {w}")
            hs = hints(k)
            if hs:
                lines.append("- *beside it in the Constitution:*")
                for s, (cl, cp), cw in hs:
                    lines.append(f"  - {cl} `{cp or 'caput'}` ({s:.2f}): {cw}")
            lines.append("")
        (OUT / f"{b['batch']}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(batches), "batches:", ", ".join(f"{b['batch']} ({len(b['articles'])})" for b in batches))


if __name__ == "__main__":
    main()
