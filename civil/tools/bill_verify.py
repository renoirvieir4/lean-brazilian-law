#!/usr/bin/env python3
"""Check the bill lint against the bill itself, independently of tools/bill_parse.py.

Two renderings of PL nº 4/2025 as introduced, both published by the Senate: the bill (data/bill/pl4-2025-inicial.pdf)
and its "avulso" (data/bill/pl4-2025-avulso.pdf: the same text with a cover and page footers). Each is extracted with
`pdftotext -layout`, page furniture removed, and flattened to one string; nothing of the parser's paragraph or unit
logic is used.

1. Every instruction's designations, read afresh. For each article the parser read, its segment of the flattened text
   (from its printed designation to the next quoted article) is scanned for unit designations that open a unit: a
   "Parágrafo único", "§ n", "I -", "a)" right after the caput's opening or after a sentence ends (". ", "; ", ": ").
   The sequence must equal the parser's, in both renderings.
2. Every finding's words are in both renderings.

A mismatch in 1 means the parser misread the bill there (an implementation fault, to fix); a finding whose words are
missing from either rendering in 2 is not reported as the bill's.
Output: data/bill/verify.json
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_faults import norm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FURNITURE = re.compile(r"^\s*(SF/\d+\.\d+-\d+|Avulso do PL 4/2025 \[\d+ de \d+\]|Página da matéria)\s*$")


def flat(pdf):
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    lines = [l.strip() for l in out.replace("\f", "\n").split("\n") if not FURNITURE.match(l)]
    t = ""
    lines = [l.replace("\ufffd", " ") for l in lines]
    for l in lines:
        if not l:
            continue
        t = t + l if t.endswith("-") else (t + " " + l if t else l)
    return norm(t)


# a designation opens a unit after a sentence ends, or (the bill sometimes omits that punctuation) where a "§ n" is
# followed by a capital, or a Roman numeral by " - "
DESIG = re.compile(r'(?:(?<=^)|(?<=[.;:"…,] )|(?<=\.\.\. )|(?<= )(?=§ ?\d+º?(?:-[A-Z])? [A-ZÀ-Ý])|(?<= )(?=[IVXLC]+(?:-[A-Z])? - ))'
                   r'((?i:Parágrafo único)|§ ?(\d+)º?(?:-([A-Z]))?|([IVXLC]+(?:-[A-Z])?) ?[-–]|([a-z])\))(?=[ .:])')


def designations(seg):
    """The unit designations that open units in an article's segment, as path segments."""
    seq, container, inc = [], "", None
    body = re.sub(r'^"?Art?\.\s*[\d.]*º?\s*(?:[-–]\s*[A-Z]{1,2})?\.?\s*', "", seg)
    for m in DESIG.finditer(body):
        if m.group(1).lower() == "parágrafo único":
            container, inc = "pu", None
            seq.append("pu")
        elif m.group(2):
            container, inc = "p" + m.group(2) + ("-" + m.group(3) if m.group(3) else ""), None
            seq.append(container)
        elif m.group(4):
            inc = (container + "/" if container else "") + m.group(4)
            seq.append(inc)
        elif m.group(5) and inc:
            seq.append(inc + "/" + m.group(5))
    return seq


def segment(t, printed, start=0):
    i = t.find(norm(printed), start)
    if i < 0:
        return None, -1
    j = t.find('"Art', i + 3)   # norm() makes curly quotes straight; a quoted article ends where the next opens
    k = t.find('" "', i + 3)
    m = re.compile(r'" Art\. \d').search(t, i + 3)   # or where an article printed with no opening quote begins
    end = min(x for x in (j, k + 1 if k >= 0 else -1, m.start() + 1 if m else -1, len(t)) if x > 0)
    return t[i:end], i


def main():
    bill = json.loads((ROOT / "data/bill/pl4.json").read_text(encoding="utf-8"))
    lint = json.loads((ROOT / "data/bill/lint.json").read_text(encoding="utf-8"))
    texts = {"bill": flat(ROOT / "data/bill/pl4-2025-inicial.pdf"), "avulso": flat(ROOT / "data/bill/pl4-2025-avulso.pdf")}
    # 1. designations of every instruction, in both renderings
    mism, cursor = [], {k: 0 for k in texts}
    livro_vi = {k: re.search(r'LIVRO VI\s+Do Direito Civil Digital', t).start() for k, t in texts.items()}
    for ins in bill["instructions"] + bill["unnumbered"]:
        if ins["label"] == "LVI.1":
            cursor = dict(livro_vi)   # the bill prints Livro VI between arts. 2.027 and 2.028
        mine = [u["path"] for u in ins["units"] if u["path"] not in ("", "…")]
        for k, t in texts.items():
            seg, at = segment(t, ins["printed"] + " ", cursor[k])
            if seg is None:
                seg, at = segment(t, ins["printed"], cursor[k])
            if seg is None:
                mism.append({"art": ins["label"], "rendering": k, "problem": "designation not found", "printed": ins["printed"]})
                continue
            cursor[k] = at + 1
            theirs = designations(seg)
            if theirs != mine:
                mism.append({"art": ins["label"], "rendering": k, "parser": mine, "fresh": theirs})
    # 2. every finding's words, in both renderings
    words = []
    for b in lint["refsFailing"]:
        if b["class"] == "billText":   # a citation in the Code's unchanged words is checked against the Code, not the bill
            words.append(("citation", b["site"], b["words"]))
    by = {i["label"]: i for i in bill["instructions"] + bill["unnumbered"]}
    for x in lint["instrIssues"]:
        if x["kind"] in ("reusesRevoked", "keepMissing"):
            ins = by[x["art"]]
            u = next((u for u in ins["units"] if u["path"] == x["path"]), ins["units"][0])
            words.append((x["kind"], [x["art"], x["path"]], (u["words"] or ins["printed"])[:80]))
    for d in lint["designations"]:
        words.append(("designation", [d["label"], ""], d["printed"]))
    missing = [{"what": w[0], "where": w[1], "words": w[2], "in": [k for k, t in texts.items() if norm(w[2]) in t]}
               for w in words if not all(norm(w[2]) in t for t in texts.values())]
    counts = {k: {"NR": t.count("(NR)"), "unnumberedArt": t.count(norm('Art. . ')),
                  "ArTypo": t.count('"Ar. 609-D')} for k, t in texts.items()}
    out = {"designationMismatches": mism, "findingWordsMissing": missing, "counts": counts,
           "instructionsChecked": len(bill["instructions"]) + len(bill["unnumbered"]), "findingsChecked": len(words)}
    (ROOT / "data/bill/verify.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"instructions {out['instructionsChecked']}: designation mismatches {len(mism)} "
          f"({sum(1 for m in mism if m['rendering'] == 'bill')} bill, {sum(1 for m in mism if m['rendering'] == 'avulso')} avulso); "
          f"finding words checked {len(words)}, missing {len(missing)}; counts {counts}")
    for m in mism[:25]:
        print("  ", m)
    for m in missing[:10]:
        print("  ", m)


if __name__ == "__main__":
    main()
