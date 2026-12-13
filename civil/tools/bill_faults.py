#!/usr/bin/env python3
"""Assemble the lint of PL nº 4/2025: every finding, its evidence, and where it stands in the two published texts.

Input:  data/bill/lint.json and lint-avulso.json (mechanical lint of the filed bill and of the avulso),
        review/bill/out/*.json (first reading), review/bill/second/verdicts-*.json (second reading),
        data/bill/third.json (if present: verdicts on findings added after the second reading)
Output: results/bill-lint.json   every finding: kind, place, the bill's words, evidence (proved / read), and whether the
                                 avulso (the text the Senate published a week later) still has it
        results/bill-lint.csv
        results/bill-faults.json the reading findings both readings confirm (used by tools/index.py)

A reading finding is kept only when the second reading confirms it and its quoted words occur in the filed bill as
read afresh from the PDF (tools/bill_verify.py); words that occur in neither rendering would be the implementation's.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bill_verify import flat  # noqa: E402
from verify_faults import norm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def lvi_label(label):
    """The avulso numbers the n-th unnumbered article of Livro VI 2.027-A, -B, ..., -Z, -AA, ...: map LVI.n to that."""
    if not label.startswith("LVI."):
        return label
    n = int(label.split(".")[1]) - 1
    suf = chr(65 + n) if n < 26 else chr(65 + n // 26 - 1) + chr(65 + n % 26)
    return "2.027-" + suf


def main():
    lf = json.loads((ROOT / "data/bill/lint.json").read_text(encoding="utf-8"))
    la = json.loads((ROOT / "data/bill/lint-avulso.json").read_text(encoding="utf-8"))
    filed = flat(ROOT / "data/bill/pl4-2025-inicial.pdf")
    avulso = flat(ROOT / "data/bill/pl4-2025-avulso.pdf")
    out = []

    def add(kind, art, path, words, evidence, inAvulso, note):
        out.append({"kind": kind, "art": art, "path": path, "words": words, "evidence": evidence,
                    "avulso": "still there" if inAvulso else "corrected in the avulso", "note": note})

    # mechanical findings, proved in BrLaw/Bill/Lint
    av_ii = {(x["art"], x["path"], x["kind"]) for x in la["instrIssues"]}
    for x in lf["instrIssues"]:
        if x["kind"] == "unmentioned":
            continue
        add(x["kind"], x["art"], x["path"], "", "proved", (x["art"], x["path"], x["kind"]) in av_ii,
            {"reusesRevoked": "new words for an article or unit the Code has revoked or vetoed (LC 95/1998, art. 12, III, c)",
             "keepMissing": "a dotted line keeps a unit the article does not have",
             "rewriteMissing": "rewrites an article the Code does not have"}[x["kind"]])
    for k, kind in (("gaps", "designationGap"), ("dups", "duplicateDesignation")):
        av = {tuple(p) for p in la["numbering"][k]}
        for a, p in lf["numbering"][k]:
            # Livro VI's articles are labelled LVI.n in the filed text and 2.027-A... in the avulso
            add(kind, a, p, "", "proved", (lvi_label(a), p) in av, "in the Code as the bill would leave it")
    av_pu = set(la["numbering"]["uniqueBesideNumbered"])
    for a in lf["numbering"]["uniqueBesideNumbered"]:
        add("uniqueBesideNumbered", a, "pu", "", "proved", lvi_label(a) in av_pu,
            "a parágrafo único beside numbered paragraphs once the bill is applied (LC 95/1998, art. 10, III): the bill "
            "adds numbered paragraphs and neither keeps, revokes nor renumbers the parágrafo único")
    for a in lf["numbering"]["loneParagraphs"]:
        add("loneParagraph", a, "p1", "", "proved", lvi_label(a) in la["numbering"]["loneParagraphs"], "a lone § 1º (LC 95/1998, art. 10, III)")
    av_d = {d["printed"] for d in la["designations"]}
    for d in lf["designations"]:
        add("designation", d["label"], "", d["printed"], "proved", d["printed"] in av_d, "designation printed in none of the Code's forms")
    av_r = {(tuple(b["site"]), tuple(b["target"])) for b in la["refsFailing"]}
    for b in lf["refsFailing"]:
        add("danglingRef" if b["targetState"] == "absent" else "refToInactive", b["site"][0], b["site"][1], b["words"], "proved",
            (tuple(b["site"]), tuple(b["target"])) in av_r,
            ("the bill's own words cite " if b["class"] == "billText" else "words the bill leaves as they are cite ")
            + f"art. {b['target'][0]}{', ' + b['target'][1] if b['target'][1] else ''}, which "
            + ("would not exist" if b["targetState"] == "absent" else "would not be in force") + " once the bill is applied")
    add("unnumbered", "Livro VI", "", "Art. .", "proved", False,
        f"{lf['unnumbered']} articles of the new Livro VI printed with no number (the avulso numbers them 2.027-A to 2.027-CH)")
    add("noNR", "Art. 2", "", "(NR)", "counted", avulso.count("(NR)") == 0,
        f"none of the {lf['rewritten']} rewritten articles ends with \"(NR)\", which LC 95/1998, art. 12, III, d requires "
        f"(occurrences of \"(NR)\": filed bill {filed.count('(NR)')}, avulso {avulso.count('(NR)')})")

    # reading findings: first reading flagged, second confirmed
    verdicts = {}
    for f in sorted((ROOT / "review/bill/second").glob("verdicts-*.json")):
        for v in json.loads(f.read_text(encoding="utf-8")):
            verdicts[v["id"]] = v
    third_f = ROOT / "data/bill/third.json"
    third = json.loads(third_f.read_text(encoding="utf-8")) if third_f.exists() else []
    confirmed, rejected, dropped = [], 0, []
    for f in sorted((ROOT / "review/bill/out").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, flt in enumerate(d.get("faults", [])):
            v = verdicts.get(f"{d['art']}#{k}")
            if not v or v["verdict"] != "confirmed":
                rejected += 1
                continue
            q = norm(flt["quote"])
            if q not in filed:
                dropped.append({"art": d["art"], "path": flt["path"], "quote": flt["quote"]})
                continue
            rec = {"art": d["art"], "path": flt["path"], "kind": v.get("kind") or flt["kind"], "quote": flt["quote"],
                   "reason": v["reason"], "claim": flt["why"]}
            confirmed.append(rec)
            add(rec["kind"], rec["art"], rec["path"], rec["quote"], "read (two readings agree)", q in avulso, rec["reason"])
    for t in third:
        if t["verdict"] != "confirmed":
            continue
        q = norm(t["quote"])
        if q not in filed:
            dropped.append(t)
            continue
        confirmed.append({"art": t["art"], "path": t["path"], "kind": t["kind"], "quote": t["quote"], "reason": t["reason"], "claim": t.get("claim", "")})
        add(t["kind"], t["art"], t["path"], t["quote"], "read (two readings agree)", q in avulso, t["reason"])

    (ROOT / "results/bill-faults.json").write_text(json.dumps(confirmed, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/bill-lint.json").write_text(json.dumps({"findings": out, "readingRejected": rejected, "readingDropped": dropped},
                                                            ensure_ascii=False, indent=1), encoding="utf-8")
    with open(ROOT / "results/bill-lint.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["kind", "article", "path", "words", "evidence", "avulso", "note"])
        for r in out:
            w.writerow([r["kind"], r["art"], r["path"], r["words"], r["evidence"], r["avulso"], r["note"]])
    print(len(out), "findings;", Counter(r["evidence"] for r in out), Counter(r["avulso"] for r in out))
    print("reading: confirmed", len(confirmed), "rejected", rejected, "dropped (words not in the filed bill)", len(dropped))


if __name__ == "__main__":
    main()
