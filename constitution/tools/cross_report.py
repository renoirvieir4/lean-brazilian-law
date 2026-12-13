#!/usr/bin/env python3
"""CROSSCHECK.md: the Civil Code and the criminal laws checked against the Constitution, in the form of Lexifina's
reports: how it was done, the numbers, every fault described, what was considered and rejected, what the kernel proves
agrees, and the court decisions not counted.

    python3 tools/cross_report.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cross_gen as G  # noqa: E402

ROOT = G.ROOT
KINDS = [("contradiction", "Conflicting rules", "two rules that cannot both be followed, nothing in either text deciding which wins"),
         ("conflictingFigures", "Conflicting figures", "the code and the Constitution set different figures for the same thing"),
         ("conflictingDefinition", "Conflicting definitions", "one term given two meanings in overlapping scopes, with no rule of priority"),
         ("circular", "Circular definitions", "a definition that depends on itself, so its meaning cannot be settled"),
         ("vacuousCondition", "Vacuous conditions", "a condition or exception the Constitution makes impossible to meet, or always true"),
         ("gap", "Gaps", "a case the code rule plainly means to cover that none of its branches reaches, read with the Constitution"),
         ("staleName", "Stale names (outdated)", "the code names a body or institution the Constitution abolished or renamed"),
         ("heldUnconstitutional", "Held unconstitutional or not received (outdated)", "the Supreme Court struck the words, or held them not received by the Constitution, and the compilation still prints them in force")]
CODES = {"cc": "Civil Code", "penal": "criminal laws"}


def load(p, default):
    p = ROOT / p
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def finding(r, n):
    md = [f"### {n}. {r['citation']}" + (f" ⟷ {r['target_citation']}" if r["target_citation"] else ""), "",
          f"> {r['words']}", ""]
    for t in r.get("targets", []):
        md += [f"> {G.cite(t[0], t[1])}: {t[2]}", ""]
    md += [r["explanation"], "",
           f"- **kind:** `{r['kind']}`" + (f", shape `{r['shape']}`" if r["shape"] else "") + f"; **severity:** {r['severity']}",
           f"- **evidence:** {r['basis']}" + (f" (proved by {r['theorem']})" if r.get("theorem") else "") +
           f"; {r['source']}; Lean value `{r['id']}` in `BrReview/Data.lean`",
           f"- **origin:** {r['origin']}: {r['origin_reason']}", ""]
    return "\n".join(md)


def main():
    rows = [json.loads(l) for l in (ROOT / "results/cross/faults.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    st = load("review/cross/stats.json", {})
    batches = load("review/cross/batches.json", [])
    holdings = load("data/cross-holdings.json", [])
    rejected = load("review/cross/rejected.json", [])
    cands = load("review/cross/input/candidates.json", {})
    packages = load("audit/lake-manifest.json", {})["packages"]
    pins = {p["url"].removesuffix(".git").split("/")[-1]: p["url"].removesuffix(".git") + "/blob/" + p["rev"]
            for p in packages if p["type"] == "git"}
    civil = pins["lean-brazilian-civil-code"] + "/BrLaw/Compatibility.lean"
    penal = pins["lean-brazilian-criminal-code"] + "/BrPenal/Compatibility.lean"
    md = ["# The Civil Code and the criminal laws, checked against the Constitution", "",
          "Every unit in force of the Civil Code (Lei 10.406/2002) and of the criminal laws of "
          "[lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code) (the Criminal "
          "Code and ten laws on white-collar, financial and organized crime) read against the Federal Constitution of 1988, "
          "the ADCT and the amendments' own articles, for the faults Lexifina reported in US law "
          "([blog](https://lexifina.com/blog/logical-errors-in-us-law), [lean-us-law](https://github.com/lexifina/lean-us-law)), "
          "with the same criteria and the same evidence standards. Vague wording is reported only where it is one of "
          "Lexifina's kinds (a circular or conflicting definition, a gap, a vacuous condition); a vague term alone is "
          "not a fault here.", "",
          "## Constitutional priority in Lean", "",
          "The Constitution builds independently. Each code checks the [constitutional requirements](BrConst/Guarantees.lean) "
          "during its own build. The separate [audit](audit/lake-manifest.json) checks both against this Constitution. "
          "To reproduce it run `sh tools/build-cross.sh`.", "",
          f"- The [civil proofs]({civil}) cover the public property bar and the urban and rural possession routes.",
          f"- The [criminal proofs]({penal}) cover selected limits on punishment, the age bar and ordinary prescription.",
          "- The [priority proof](BrConst/Compatibility.lean) keeps only constitutional forces when resolved rules "
          "on the same issue conflict. [Examples and limits](CASES.md) explain how to select a comparison.", "",
          f"[Lean checks](BrCross/Review.lean) that every one of the {len(rows)} entries below reaches its code's "
          "`review` and `compatibility` queries. A matching finding prevents automatic approval. The findings preserve "
          "the distinction between a reading and a recorded court decision. Confirming that the words are printed "
          "does not settle their interpretation.", "",
          "## How it was done", "",
          f"1. **Every unit read.** {sum(len(b['articles']) for b in batches):,} code articles with a unit in force, in "
          f"{len(batches)} batches, each read against the whole Constitution by a first reader (Claude Haiku 5.5), with the "
          "constitutional units that share the most words with each article printed beside it as hints and tools to "
          "read and search any other; a second reader (Claude Opus 5.5) judged every finding and read the batch again; "
          "a third, blind reading settled every finding the two did not share. A program checks every quote is copied "
          "from the unit it names.",
          "2. **The criteria.** A conflict is two rules that cannot both be followed, nothing in either text deciding which "
          "wins. The Constitution prevails over the codes, and a provision of a law older than 5 October 1988 that "
          "conflicts with it was not received: that is doctrine's answer, not something either text says, so a conflict "
          "printed in force is a fault, as Lexifina counts a conflict that doctrine resolves by implicit repeal. A rule "
          "that carries out what the Constitution leaves to the law, a restriction the Constitution allows, and a "
          "question of the weight of principles (a balancing for a court) are not conflicts.",
          "3. **Court decisions** on the codes were researched with sources: words the Supreme Court struck, or held not "
          "received, that the compilation still prints in force are faults (family outdated); decisions that impose a "
          "reading (interpretação conforme) or uphold the words are listed below and not counted.",
          "4. **What the kernel settles.** Every citation of the Constitution in the codes lands on a unit in force, and "
          "every figure the codes share with the Constitution is the same number, read by the kernel from both texts "
          "(below). For each fault the kernel proves its words are printed in force where it says (`crossFaults_ok`).",
          "5. **Origin.** Each fault's code words were looked up in the text as enacted, with each code's own check "
          "(law or compilation).", ""]
    md += ["## Summary", "", "| kind | Civil Code | criminal laws | proved | mechanical | reading | the law's | the compilation's |",
           "|---|---|---|---|---|---|---|---|"]
    for k, title, _ in KINDS:
        rs = [r for r in rows if r["kind"] == k]
        md.append(f"| {title} (`{k}`) | {sum(r['code'] == 'cc' for r in rs)} | {sum(r['code'] == 'penal' for r in rs)} | "
                  f"{sum(r['basis'] == 'proved' for r in rs)} | {sum(r['basis'] == 'mechanical' for r in rs)} | "
                  f"{sum(r['basis'] == 'reading' for r in rs)} | {sum(r['origin'] == 'law' for r in rs)} | "
                  f"{sum(r['origin'] == 'compilation' for r in rs)} |")
    md += ["", f"**{len(rows)}** faults: {sum(r['code'] == 'cc' for r in rows)} in the Civil Code, "
           f"{sum(r['code'] == 'penal' for r in rows)} in the criminal laws.", "",
           "The readings: " + f"{st.get('articlesRead', 0):,} articles read; the first reading reported "
           f"{st.get('firstFindings', 0)} findings, of which the second confirmed {st.get('confirmed', 0)} and rejected "
           f"{st.get('rejectedBySecond', 0)}; the second added {st.get('addedBySecond', 0)}; the third reading, of every "
           f"finding the two did not share, confirmed {st.get('thirdConfirmed', 0)} and rejected {st.get('thirdRejected', 0)}.", ""]
    n = 0
    rej = {}
    for x in rejected:
        rej.setdefault(x["kind"], []).append(x)
    for k, title, crit in KINDS:
        rs = sorted([r for r in rows if r["kind"] == k],
                    key=lambda r: ({"high": 0, "medium": 1, "low": 2}.get(r["severity"], 3), r["code"], r["citation"]))
        md += [f"## {title}", "", f"*{crit[0].upper() + crit[1:]}.*", ""]
        if not rs:
            md += ["None: no candidate meets the criteria once read against the words.", ""]
        for r in rs:
            n += 1
            md.append(finding(r, n))
        if rej.get(k):
            md += ["**Considered and rejected** (one reading reported it; the reading that settled it rejected it):", ""]
            for x in rej[k]:
                tg = ", ".join(G.cite(t["art"], t["path"]) for t in x.get("target", []))
                md.append(f"- {G.cite(x['site']['art'], x['site']['path'])}" + (f" ⟷ {tg}" if tg else "") + f": {x['reason']}")
            md.append("")
    md += ["## What the kernel proves agrees", "",
           "Figures the codes share with the Constitution, each read by the kernel from both texts (`BrCross/Figures.lean`):", "",
           "| theorem | the code | the Constitution | figure |", "|---|---|---|---|",
           "| `usucapiao_urbana_area`, `usucapiao_urbana_prazo` | CC, art. 1.240 | CF, art. 183 | 250 m², 5 years |",
           "| `usucapiao_rural_area`, `usucapiao_rural_prazo` | CC, art. 1.239 | CF, art. 191 | 50 hectares, 5 years |",
           "| `inimputabilidade_idade` | CP, art. 27 | CF, art. 228 | 18 years |",
           "| `emancipacao_emprego_idade` | CC, art. 5º, parágrafo único, V | CF, art. 7º, XXXIII | 16 years |", "",
           "The codes cite the Constitution five times, all in the criminal laws (the Civil Code cites it nowhere): CP, "
           "art. 121, § 2º, VII, a and b, and art. 129, § 12, I, a and b (arts. 142, 144, 131 and 132), and Lei 8.137/1990, "
           "art. 12, IV (art. 150, VI). Every unit cited exists and is in force (`constCitations_ok`, `BrCross/Refs.lean`).", ""]
    # A confirmed ruling can concern words already removed from the compilation.
    counted = {(r["label"], r["path"], r["target_citation"]) for r in rows if r["basis"] == "mechanical"}
    other = [h for h in holdings if (h["art"], h["path"], h["case"]) not in counted]
    if other:
        md += ["## Court decisions on the codes, not counted", "",
               "These decisions concern superseded wording, require a specific reading (interpretação conforme), "
               "uphold a provision or remain pending or unconfirmed. Each row records why it is outside the findings "
               "on the current text.", "",
               "| provision | case | effect | note |", "|---|---|---|---|"]
        for h in other:
            md.append(f"| {G.cite(h['art'], h['path'])} | {h['case']} | {h['effect']}{'' if h.get('confirmed') else ' (unconfirmed)'} | "
                      f"{h.get('note', '').replace('|', '/')} |")
        md.append("")
    md += ["## Files", "",
           "- `results/cross/faults.csv`, `faults.jsonl`, `logical.csv`: the faults in Lexifina's columns (`results/SCHEMA.md`), "
           "with `code` (cc or penal); `target_citation` is the constitutional unit in conflict, or the court decision.",
           "- `BrReview/Data.lean`: every fault as a Lean value. `BrCross/Faults.lean` checks the sources. `BrCross/Figures.lean`, `BrCross/Refs.lean`: the "
           "agreements proved.",
           "- `review/cross/`: the specification (`SPEC.md`, `REVIEW.md`), the batches (`input/`), the first reading (`out/`), "
           "the second (`review/`), the third (`third.json`), the findings rejected (`rejected.json`).",
           "- `data/cross-holdings.json`: the court decisions researched, with sources.", ""]
    (ROOT / "CROSSCHECK.md").write_text("\n".join(md), encoding="utf-8")
    print("CROSSCHECK.md:", len(rows), "faults")


if __name__ == "__main__":
    main()
