#!/usr/bin/env python3
"""Write LOGIC.md: the conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous
conditions found in the law, each described in full, and how they were found.

Input:  results/faults.jsonl (tools/report.py), review/logic/input/candidates.json and the sweep's readings
        (review/logic/out, review/logic/review, third readings)
Output: LOGIC.md

    python3 tools/logic_report.py [project root]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
PENAL = (ROOT / "data/corpus.json").exists()
NAME = "the Federal Constitution of 1988, the ADCT and the amendments' own articles"
LIB = "BrConst" if PENAL else "BrLaw"

CATS = [
    ("conflictingDefinition", "Conflicting definitions", "one term given two meanings in overlapping scopes, with no rule of priority"),
    ("conflictingFigures", "Conflicting figures", "two figures for one thing that disagree (two periods, amounts, shares, ages or brackets for the same case), nothing deciding which wins"),
    ("contradiction", "Conflicting rules", "two rules that cannot both be followed, nothing deciding which wins"),
    ("circular", "Circular definitions", "a definition that depends on itself, so its meaning cannot be settled"),
    ("vacuousCondition", "Vacuous conditions", "a rule, condition or exception that can never apply or never be met, or a restriction that every case meets"),
]
EXTRA = [("gap", "Gaps", "a case the rule plainly means to cover that none of its branches reaches")]
BASIS = {"proved": "proved in Lean (the kernel checks every quoted phrase in the official words and proves the conflict over a model of them)",
         "reading": "a reading, confirmed by a second reading (or added by the second and confirmed by a third); not proved",
         "mechanical": "found by a program check; the kernel proves the textual half"}


def load_jsonl(p):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []


def sweep_stats():
    c = ROOT / "review/logic/input/candidates.json"
    cands = json.loads(c.read_text(encoding="utf-8")) if c.exists() else {}
    first, verdicts, added = Counter(), Counter(), Counter()
    for f in sorted((ROOT / "review/logic/out").glob("*.json")):
        first[f.stem] = len(json.loads(f.read_text(encoding="utf-8")))
    for f in sorted((ROOT / "review/logic/review").glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        for v in r.get("verdicts", []):
            verdicts[v.get("verdict")] += 1
        added[f.stem] = len(r.get("added", []))
    t = ROOT / "review/logic/third.json"
    # one verdict per finding: a finding reported in two candidate files is judged once
    uniq = {(x["site"]["art"], x["site"]["path"], x["kind"]): x.get("verdict")
            for x in (json.loads(t.read_text(encoding="utf-8")) if t.exists() else [])}
    third = Counter(uniq.values())
    return cands, first, verdicts, added, third


def rejected_by_kind():
    """The findings rejected, once each, with the deciding reason: (kind) -> [(site, other, reason)].
    A finding the first reading reported and the second rejected, or the second added, was settled by a third."""
    t = ROOT / "review/logic/third.json"
    third = {(x["site"]["art"], x["site"]["path"], x["kind"]): x
             for x in (json.loads(t.read_text(encoding="utf-8")) if t.exists() else [])}
    out, seen = {}, set()

    def put(fd, reason):
        reason = re.sub(r"(readings?\.|third\.) (?:Rejected|Reject)[:.]\s*", r"\1 ", reason)
        k = (fd["site"]["art"], fd["site"]["path"], fd["kind"])
        if k in seen:
            return
        seen.add(k)
        others = {(o["art"], o["path"]): o for o in fd.get("other", [])}
        out.setdefault(fd["kind"], []).append((fd["site"], list(others.values()), reason))

    for f in sorted((ROOT / "review/logic/out").glob("*.json")):
        first = json.loads(f.read_text(encoding="utf-8"))
        rf = ROOT / "review/logic/review" / f.name
        rev = json.loads(rf.read_text(encoding="utf-8")) if rf.exists() else {"verdicts": [], "added": []}
        for k, fd in enumerate(first):
            v = rev["verdicts"][k] if k < len(rev["verdicts"]) else None
            if v and v.get("verdict") == "rejected":
                x = third.get((fd["site"]["art"], fd["site"]["path"], fd["kind"]))
                if x is None:
                    put(fd, "second reading: " + v.get("reason", ""))
                elif x.get("verdict") == "rejected":
                    put(fd, "rejected by the second and the third readings. " + x.get("reason", ""))
        for a in rev.get("added", []):
            x = third.get((a["site"]["art"], a["site"]["path"], a["kind"]))
            if x and x.get("verdict") == "rejected":
                put(a, "added by the second reading, rejected by the third. " + x.get("reason", ""))
    return out


def cite(site):
    return site["art"] + (" " + site["path"] if site.get("path") else "")


def finding_md(r, k):
    lines = [f"### {k}. {r['citation']}" + (f" ⟷ {r['target_citation']}" if r["target_citation"] else ""), "",
             f"> {r['words']}", "", r["explanation"], "",
             f"- **kind:** `{r['kind']}`" + (f", shape `{r['shape']}`" if r["shape"] else "") + f"; **severity:** {r['severity']}",
             f"- **evidence:** {r['basis']}" + (f" ({r['screen_note']})" if r["screen_note"] else "") + f"; Lean value `{r['id']}` in `{LIB}/Faults.lean`",
             f"- **origin:** {r['origin']}: {r['origin_reason']}"]
    if r.get("introduced_by"):
        lines.append(f"- **words written by:** {r['introduced_by']}")
    return "\n".join(lines) + "\n"


def main():
    rows = load_jsonl(ROOT / "results/faults.jsonl")
    cands, first, verdicts, added, third = sweep_stats()
    md = [f"# Logical faults in {NAME}", "",
          "Conflicting definitions, conflicting figures, conflicting rules, circular definitions and vacuous conditions: the "
          "five kinds of logical error Lexifina reported in US law ([blog](https://lexifina.com/blog/logical-errors-in-us-law), "
          "[lean-us-law](https://github.com/lexifina/lean-us-law)), looked for here with the same criteria and the same "
          "evidence standards. Every finding below quotes the official words, names the provisions in conflict, and says "
          "how it is known.", "",
          "## How they were found", "",
          "1. **Every unit read.** Each unit of the text was read by a first reader (Claude Haiku 5.5) into typed rules, "
          "flagging faults, and re-read by a second (Claude Opus 5.5) who confirmed or rejected each flag; a fault the second "
          "reader added went to a third, blind reading.",
          "2. **A sweep for the five kinds.** A program (`tools/logic_sweep.py`) gathered every place one of them could be, "
          "from the typed rules: every definition grouped by the term it defines (and the ones whose term recurs in their "
          "own words), pairs of rules on the same subject that set different figures, pairs with opposite force, and every "
          "condition that sets a bound, an age, a period or a status; two bounds on one quantity joined by \"ou\" or \"e\" "
          "were checked mechanically, and so was every bracket table (sibling units that split one quantity into ranges). A first reader went through every "
          "candidate, a second reader confirmed or rejected each finding and read the candidates afresh, and a third "
          "reading settled every finding the two did not share.",
          "3. **Proved where the words allow.** Where the conflict is arithmetic in the words themselves (bounds, brackets, "
          "shares, limits), a Lean model proves it, and the kernel reads every figure from the official words itself "
          f"(`{LIB}/Logic.lean`, `{LIB}/Quantities.lean`).", "",
          "As Lexifina put it, *a pattern is not an error*: most candidates were a rule and its exception, a special rule "
          "beside a general one, or rules for different cases, and were rejected. Not a conflict: one definition whose scope "
          "lies inside another's (the narrower governs); a rule and its stated exception; a transitional rule whose period has "
          "ended (spent by design). A conflict: two provisions printed in force that apply to the same case, with nothing in either deciding "
          "which wins, even where doctrine reads in an implicit revocation.", ""]
    if cands:
        md += ["## The sweep in numbers", "", "| candidates | count |", "|---|---|"]
        d = cands.get("definitions", {})
        md.append(f"| definitions read (terms defined more than once / circular candidates) | {d.get('total', 0)} ({d.get('multi', 0)} / {d.get('circular', 0)}) |")
        fg = cands.get("figures", {})
        md.append(f"| pairs of rules setting different figures for close subjects | {fg.get('pairs', 0)} |")
        if fg.get("crimePairs"):
            md.append(f"| pairs of crimes described alike with different penalties | {fg['crimePairs']} |")
        md.append(f"| pairs of rules with opposite force | {cands.get('rules', {}).get('pairs', 0)} |")
        vc = cands.get("vacuous", {})
        md.append(f"| rules whose conditions set a bound, an age, a period or a status, read | {vc.get('rulesToCheck', 0)} |")
        if "boundPairs" in vc:
            md.append(f"| two bounds on one quantity in one phrase, checked mechanically (found vacuous) | "
                      f"{vc['boundPairs']} ({len(vc.get('mechanical', []))}) |")
        md += ["", f"First reading of the sweep: {sum(first.values())} findings; second reading: "
               f"{verdicts.get('confirmed', 0)} confirmed, {verdicts.get('rejected', 0)} rejected, {sum(added.values())} added; "
               f"third reading (of findings the first two did not share): {third.get('confirmed', 0)} confirmed, "
               f"{third.get('rejected', 0)} rejected. "
               "Findings already found by the unit-by-unit reading are listed once.", ""]
    md += ["## Summary", "", "| kind | findings | proved | reading | the law's | the compilation's |", "|---|---|---|---|---|---|"]
    for k, title, _ in CATS + EXTRA:
        rs = [r for r in rows if r["kind"] == k]
        md.append(f"| {title} (`{k}`) | {len(rs)} | {sum(r['basis'] == 'proved' for r in rs)} | {sum(r['basis'] == 'reading' for r in rs)} | "
                  f"{sum(r['origin'] == 'law' for r in rs)} | {sum(r['origin'] == 'compilation' for r in rs)} |")
    md += ["", "Evidence: " + "; ".join(f"**{k}**, {v}" for k, v in BASIS.items()) + ".", ""]
    n = 0
    rej = rejected_by_kind()
    for k, title, crit in CATS + EXTRA:
        rs = [r for r in rows if r["kind"] == k]
        rs.sort(key=lambda r: ({"high": 0, "medium": 1, "low": 2}.get(r["severity"], 3), r["basis"] != "proved", r["citation"]))
        md += [f"## {title}", "", f"*{crit[0].upper() + crit[1:]}.*", ""]
        if not rs:
            md += ["None: no candidate meets the criteria once read against the words.", ""]
        for r in rs:
            n += 1
            md.append(finding_md(r, n))
        if rej.get(k):
            md += ["**Considered and rejected** (one reading reported it; the reading that settled it rejected it):", ""]
            for site, other, reason in rej[k]:
                md.append(f"- {cite(site)}" + (" ⟷ " + ", ".join(cite(o) for o in other) if other else "") + f": {reason}")
            md.append("")
    md += ["## Files", "", "- `results/logical.csv`: the logic family, one row per fault (columns: `results/SCHEMA.md`).",
           "- `results/faults.csv`, `results/faults.jsonl`: every fault of every family.",
           "- `review/logic/`: the sweep: its specification (`SPEC.md`, `REVIEW.md`), the candidates (`input/`), the first "
           "reading (`out/`), the second (`review/`), the third (`third.json`).",
           f"- `{LIB}/Faults.lean`: every fault as a Lean value; `faults_ok` proves each sits on the words it quotes and its "
           "evidence checks."]
    (ROOT / "LOGIC.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("LOGIC.md:", n, "findings")


if __name__ == "__main__":
    main()
