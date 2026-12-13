#!/usr/bin/env python3
"""Find the bracket tables of the corpus: sibling units that split one quantity into ranges ("até 100.000 (cem mil)
habitantes", "entre 100.000 (cem mil) e 300.000 (trezentos mil)", "de mais de 1.200.000 ... e de até 1.350.000",
"acima de 8.000.001"), and the boundary points where the ranges overlap (a value in two brackets) or leave a gap (a
value in none). Used by tools/quantities_gen.py, which states each table in Lean; the kernel reads every bound from the
words and finds the same points.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figures_py as FP  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG = r"(\d[\d.]*)\s*\(([^()]{1,80})\)"
# connector, inclusive?, side
CONN = [(r"de mais de", False, "lo"), (r"mais de", False, "lo"), (r"acima de", False, "lo"), (r"superior a", False, "lo"),
        (r"de até", True, "hi"), (r"até", True, "hi"), (r"inferior a", False, "hi"), (r"de", True, "lo")]


def bounds(words):
    """The bounds a unit states: [(side, inclusive, value, phrase)]; "entre A e B" gives both, inclusive."""
    out = []
    for m in re.finditer(r"\bentre\s+" + FIG + r"\s+e\s+" + FIG, words):
        a, b = m.group(1), m.group(3)
        if FP.agrees(a, m.group(2)) and FP.agrees(b, m.group(4)):
            out.append(("lo", True, int(a.replace(".", "")), "entre", m.group(1) + " (" + m.group(2) + ")"))
            out.append(("hi", True, int(b.replace(".", "")), "e", m.group(3) + " (" + m.group(4) + ")"))
    if out:
        return out
    for m in re.finditer(r"\b(de mais de|mais de|acima de|superior a|de até|até|inferior a|de)\s+" + FIG, words):
        conn = m.group(1)
        side, inc = next((s, i) for c, i, s in CONN if c == conn)
        if FP.agrees(m.group(2), m.group(3)):
            out.append((side, inc, int(m.group(2).replace(".", "")), conn, m.group(2) + " (" + m.group(3) + ")"))
    return out


def tables(corpus):
    """Sibling units (the incisos or alíneas of one container) each stating one or two bounds on the same unit word."""
    out = []
    for ins in corpus["instruments"]:
        for a in ins["articles"]:
            groups = defaultdict(list)
            for u in a["units"]:
                if u["status"] != "inForce" or not u["path"]:
                    continue
                parent = "/".join(u["path"].split("/")[:-1])
                bs = bounds(u["words"])
                unitw = re.search(r"\)\s*(?:de\s+)?(habitantes|reais|salários)", u["words"])
                if bs and unitw and len([b for b in bs if b[0] == "lo"]) <= 1 and len([b for b in bs if b[0] == "hi"]) <= 1:
                    groups[(parent, unitw.group(1))].append((u["path"], bs))
            for (parent, uw), rows in groups.items():
                if len(rows) >= 3:
                    out.append({"art": ins["id"] + ":" + a["label"], "parent": parent, "unit": uw, "rows": rows})
    return out


def has(bs, n):
    for side, inc, v, _, _ in bs:
        if side == "lo" and not (n >= v if inc else n > v):
            return False
        if side == "hi" and not (n <= v if inc else n < v):
            return False
    return True


def faults(t):
    pts = sorted({v + d for _, bs in t["rows"] for _, _, v, _, _ in bs for d in (-1, 0, 1) if v + d >= 1})
    out = []
    for n in pts:
        k = [p for p, bs in t["rows"] if has(bs, n)]
        if len(k) != 1:
            out.append((n, k))
    return out


if __name__ == "__main__":
    c = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    for t in tables(c):
        print(t["art"], t["parent"] or "caput", t["unit"], len(t["rows"]), "rows; boundary faults:", faults(t))
