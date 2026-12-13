#!/usr/bin/env python3
"""Write REPORT.md: coverage, counts and the dated log of changes, in the form of Lexifina's lean-us-law REPORT.md.

Input:  results/summary.json (tools/report.py), results/counts.json (tools/results.py), data/changes.json (the log)
Output: REPORT.md

    python3 tools/report_md.py [project root]
"""
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
PENAL = (ROOT / "data/corpus.json").exists()

ORDER = ["reference", "numbering", "wording", "logic", "outdated"]
KINDS = {"reference": ["danglingRef", "refToInactive", "wrongReference"],
         "numbering": ["duplicateDesignation", "designationGap", "draftingRule"],
         "wording": ["wrongWord", "missingWord", "extraWord", "punctuation", "figureSlip"],
         "logic": ["contradiction", "conflictingFigures", "conflictingDefinition", "circular", "vacuousCondition", "gap"],
         "outdated": ["expired", "staleName", "heldUnconstitutional", "supersededByAmendment"]}


def main():
    s = json.loads((ROOT / "results/summary.json").read_text(encoding="utf-8"))
    c = json.loads((ROOT / "results/counts.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (ROOT / "results/faults.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    ch = ROOT / "data/changes.json"
    changes = json.loads(ch.read_text(encoding="utf-8")) if ch.exists() else []
    title = "Brazilian Federal Constitution in Lean: report"
    md = [f"# {title}", "", "Coverage, counts and changes, in the form of Lexifina's "
          "[lean-us-law REPORT.md](https://github.com/lexifina/lean-us-law/blob/main/REPORT.md). Every number here is "
          "computed from the data by `tools/report_md.py`; the faults themselves are in `results/faults.csv` "
          "(columns: `results/SCHEMA.md`), the logical ones described in full in [LOGIC.md](LOGIC.md).", "", "## Coverage", ""]
    cf = [i for i in c["instruments"] if i["id"] in ("CF", "ADCT")]
    ecs = [i for i in c["instruments"] if i["id"].startswith("EC")]
    md += ["| instrument | articles | units |", "|---|---|---|"]
    for i in cf:
        md.append(f"| {i['title']} | {i['articles']} | {i['units']} |")
    md.append(f"| the own articles of {len(ecs)} amendments (EC 1/1992 to EC 142/2026, ECR 1 to 6/1994) | "
              f"{sum(i['articles'] for i in ecs)} ({c['amendments']['amendingArticles']} of them amending clauses, executed) | "
              f"{sum(i['units'] for i in ecs)} |")
    md += ["", f"{c['articles']['total']} articles, {c['units']['total']} units ({c['units']['read']} in force, read); "
           f"{c['references']['checked']} citations inside the corpus checked ({c['references']['targets']} cited units, "
           f"{c['references']['failing']} failing); {c['figures']['agree']} figures in digits and words checked by the kernel; "
           f"{c['quantities']['figures']} shares, ages, years and quorums read by the kernel in {c['quantities']['groups']} groups "
           f"of theorems and {c['quantities']['brackets']} bracket tables; {c['rules']['total']} typed rules; every unit in force "
           "read by two readers.", "",
           "Audit of the reading: every unit's words occur in the page they were read from "
           f"({c['audit']['pageFound']} of {c['audit']['pageUnits']}); every unit without an amendment note was looked for in "
           f"the text of 1988 as published ({c['audit']['douFound']} of {c['audit']['douUnits']} found word for word; the rest "
           "are listed in `results/unit-audit.json`); every unit in force was looked for in the Presidency's second page of the "
           f"text in force, ConstituicaoCompilado.htm ({c['audit']['renderingFound']} of {c['audit']['renderingUnits']}).", ""]
    au = json.loads((ROOT / "results/unit-audit.json").read_text(encoding="utf-8"))
    rmiss = au.get("rendering", {}).get("missing", [])
    tdiff = [m for m in au.get("misses", []) if m["why"] in ("textDiffers", "laterLaw")]
    if rmiss or tdiff:
        md += ["### Differences between printings, not counted as faults", "",
               "The Presidency's two pages of the Constitution disagree in these units (the corpus reads constituicao.htm):", ""]
        for m in rmiss:
            md.append(f"- {m['art']} `{m['path'] or 'caput'}`: " + "; ".join(f"“{a}” / “{b}”" for a, b in m["diff"][:3]) +
                      " (letters only, accents and spaces folded; left: the page read, right: ConstituicaoCompilado.htm)")
        md += ["", "These units without an amendment note differ from the Chamber of Deputies' transcription of the 1988 DOU "
               "(letters only, accents, hyphens and spaces folded; left: the compilation, right: the transcription). Without "
               "the DOU scan, which the Imprensa Nacional serves only behind a captcha, the two transcriptions cannot be "
               "told apart; one becomes a fault only where a reading also finds the compiled words wrong:", ""]
        for m in tdiff:
            md.append(f"- {m['art']} `{m['path'] or 'caput'}`: " + "; ".join(f"“{a[:60]}” / “{b[:60]}”" for a, b in m["diff"][:3])
                      + (" (another unit of the article carries an amendment's note)" if m["why"] == "laterLaw" else ""))
        md.append("")
    md += ["## Faults", "", f"**{s['total']}** faults: " + ", ".join(f"{s['byOrigin'].get(o, 0)} the {o}'s" for o in ("law", "compilation")) + ".", "",
           "| family | kind | proved | mechanical | reading | total |", "|---|---|---|---|---|---|"]
    for fam in ORDER:
        for k in KINDS[fam]:
            rs = [r for r in rows if r["kind"] == k]
            if not rs:
                continue
            md.append(f"| {fam} | `{k}` | {sum(r['basis'] == 'proved' for r in rs)} | {sum(r['basis'] == 'mechanical' for r in rs)} | "
                      f"{sum(r['basis'] == 'reading' for r in rs)} | {len(rs)} |")
    md.append(f"| **all** | | **{s['byBasis'].get('proved', 0)}** | **{s['byBasis'].get('mechanical', 0)}** | **{s['byBasis'].get('reading', 0)}** | **{s['total']}** |")
    md += ["", "Basis: `proved`, the Lean kernel proves the fault from the official structure or words (or over a model of "
           "them whose every phrase it checks); `mechanical`, a program check finds it and the kernel proves the textual half; "
           "`reading`, two independent readings agree (a reading-only fault is never marked proved).", "",
           "Severity: " + ", ".join(f"{k} {s['bySeverity'][k]}" for k in ("high", "medium", "low") if k in s["bySeverity"]) + ".", ""]
    md += ["## Readings", ""]
    rv = c.get("review", {})
    sr = c.get("secondReading")
    if sr and not rv:
        rv = {"units": sr["units"], "ok": sr["ok"], "fixed": sr["fixed"],
              "faultVerdicts": {"confirmed": sr["faultsConfirmed"], "rejected": sr["faultsRejected"], "added": sr["faultsAdded"]}}
    if rv:
        fv = rv.get("faultVerdicts", {})
        md += [f"First reading of every unit in force (Claude Haiku 5.5) and a second (Claude Opus 5.5): {rv.get('units', '')} units, "
               f"{rv.get('ok', '')} encoded right, {rv.get('fixed', '')} corrected; flagged faults {fv.get('confirmed', 0)} confirmed, "
               f"{fv.get('rejected', 0)} rejected, {fv.get('added', 0)} added by the second reader"
               + (f" (third reading: {', '.join(f'{v} {k}' for k, v in rv.get('thirdReading', {}).items())}"
                  + (f"; {rv['candidates']['addedProvedByProgram']} repeat a fault a program proves at the same unit, and are "
                     "reported with that evidence" if rv.get("candidates", {}).get("addedProvedByProgram") else "") + ")"
                  if rv.get("thirdReading") else "") + ".", ""]
    md += ["## Changes", ""]
    for e in changes:
        md.append(f"### {e['date']}: {e['title']}")
        md.append("")
        md += [f"- {x}" for x in e["items"]]
        md.append("")
    (ROOT / "REPORT.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("REPORT.md written")


if __name__ == "__main__":
    main()
