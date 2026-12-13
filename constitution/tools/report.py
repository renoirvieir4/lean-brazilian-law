#!/usr/bin/env python3
"""Write the fault reports in the form Lexifina's lean-us-law publishes them.

Input:  results/faults.json (tools/faults_gen.py), data/corpus.json or data/cc.json, results/counts.json
Output: results/faults.csv, results/faults.jsonl   every fault, one row each (columns: results/SCHEMA.md)
        results/by-family/<family>.csv              the same rows, one file per family
        results/logical.csv                          the logic family
        results/summary.json, results/summary.csv    counts by family, kind and basis
        results/SCHEMA.md                            the columns and the values they take

Columns follow lean-us-law (results/SCHEMA.md there): family, kind, basis, citation, words, target_citation,
explanation, severity, source, shape, screen_note, featured; and this project adds origin (the law, or the
compilation read here) and introduced_by.

basis: `proved` when Lean's kernel proves the fault from the official structure or words (a reference whose target is
missing or revoked, a gap or repeat in the numbering, a figure whose digits and words disagree, two units printing the
same words, a condition that holds for every value); `mechanical` when a program check finds it and the kernel proves
only the textual half (the unit, in force, names an abolished currency; a court held the unit unconstitutional and the
compilation still prints it); `reading` when two independent readings agree (a reading-only fault is never marked
proved).

    python3 tools/report.py [project root]
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
RES = ROOT / "results"
PENAL = (ROOT / "data/corpus.json").exists()

FAMILY = {"danglingRef": "reference", "refToInactive": "reference", "wrongReference": "reference",
          "duplicateDesignation": "numbering", "designationGap": "numbering", "draftingRule": "numbering",
          "wrongWord": "wording", "missingWord": "wording", "extraWord": "wording", "punctuation": "wording",
          "figureSlip": "wording",
          "contradiction": "logic", "conflictingFigures": "logic", "gap": "logic", "vacuousCondition": "logic",
          "circular": "logic", "conflictingDefinition": "logic", "invertedRule": "logic",
          "expired": "outdated", "staleName": "outdated", "heldUnconstitutional": "outdated", "supersededByAmendment": "outdated"}
PROVED_EVIDENCE = {"missing", "inactive", "duplicate", "gap", "drafting", "figure", "sequence", "sameWords", "pastDate", "bounds", "model", "listStop", "bracket", "selfRef"}
MECHANICAL_EVIDENCE = {"currency", "held", "amendment", "witnesses"}
SEVERITY = {"contradiction": "high", "conflictingFigures": "high", "vacuousCondition": "high", "gap": "high",
            "conflictingDefinition": "high", "circular": "medium", "invertedRule": "high", "heldUnconstitutional": "high",
            "danglingRef": "medium", "refToInactive": "medium", "wrongReference": "medium", "supersededByAmendment": "medium",
            "staleName": "medium", "expired": "low", "wrongWord": "low", "missingWord": "low", "extraWord": "low",
            "punctuation": "low", "figureSlip": "low", "duplicateDesignation": "low", "designationGap": "low", "draftingRule": "low"}
SHAPE = {"conflictingFigures": "two figures", "figureSlip": "words", "vacuousCondition": "never applies",
         "danglingRef": "target absent", "refToInactive": "target revoked or vetoed", "expired": "past when written"}

def ins_name(ins):
    if ins == "CF":
        return "CF"
    if ins == "ADCT":
        return "ADCT"
    if ins.startswith("ECR"):
        return f"ECR {ins[3:]}/1994"
    import json as _j
    for i in _j.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))["instruments"]:
        if i["id"] == ins:
            m = re.search(r"nº (\d+), de .* de (\d{4})", i["title"])
            return f"EC {m.group(1)}/{m.group(2)}" if m else ins
    return ins


def unit_cite(path):
    if not path:
        return ""
    out = []
    for s in path.split("/"):
        if s == "pu":
            out.append("parágrafo único")
        elif re.fullmatch(r"p\d+(-[A-Z])?", s):
            n = s[1:]
            out.append("§ " + (n if not n.split("-")[0].isdigit() or int(n.split("-")[0]) >= 10 else n.replace("-", "º-", 1) if "-" in n else n + "º"))
        elif re.fullmatch(r"[a-z]", s):
            out.append(s + ")")
        else:
            out.append(s)
    return ", " + ", ".join(out)


def citation(label, path):
    if PENAL:
        ins, n = label.split(":")
        num = n if not n.split("-")[0].isdigit() or int(n.split("-")[0]) >= 10 else n.replace("-", "º-", 1) if "-" in n else n + "º"
        if n == "único":
            return f"{ins_name(ins)}, artigo único{unit_cite(path)}"
        return f"{ins_name(ins)}, art. {num}{unit_cite(path)}"
    num = label if not label.split("-")[0].replace(".", "").isdigit() or int(label.split("-")[0].replace(".", "")) >= 10 \
        else (label.replace("-", "º-", 1) if "-" in label else label + "º")
    return f"CC art. {num}{unit_cite(path)}"


def target_of(f):
    e = f["evidence"]
    if e["type"] in ("missing", "inactive"):
        return citation(*e["dst"])
    if e["type"] == "sameWords":
        return citation(*e["other"])
    if e["type"] == "reading" and e.get("others"):
        return "; ".join(citation(*o) for o in e["others"])
    if e["type"] == "misaimed":
        return citation(*e["cited"])
    if f.get("others"):
        return "; ".join(citation(*o) for o in f["others"])
    return ""


def basis_of(f):
    t = f["evidence"]["type"]
    return "proved" if t in PROVED_EVIDENCE else "mechanical" if t in MECHANICAL_EVIDENCE else "reading"


def source_of(f):
    t = f["evidence"]["type"]
    return {"missing": "reference layer (Refs.lean)", "inactive": "reference layer (Refs.lean)", "gap": "numbering checks (Checks.lean)",
            "duplicate": "numbering checks (Checks.lean)", "drafting": "numbering checks (Checks.lean)", "figure": "figures (Figures.lean)",
            "sequence": "numbering checks (Checks.lean)", "sameWords": "structure", "currency": "currency check, sources in originReason",
            "held": "court holding (the Court's records as the Senate and the Chamber publish them)", "amendment": "constitutional amendment, as the court held",
            "listStop": "numbering checks (Checks.lean, check_listStop)", "selfRef": "self-references to an amendment in the Constitution's text (program; the kernel checks the words and the instrument)", "bracket": "bracket tables (Quantities.lean)",
            "witnesses": "comparison with independent printings of the same text (the DOU as the Chamber transcribes it, the Presidency's two pages)",
            "pastDate": "dates", "model": "a Lean model of the words; the theorem is named in screen_note", "bounds": "logic sweep (bounds checked by the kernel)", "misaimed": "reference layer and reading",
            "reading": "reading: first reading flagged, second confirmed (or second added, third confirmed)"}.get(t, t)


def rows():
    faults = json.loads((RES / "faults.json").read_text(encoding="utf-8"))
    out = []
    for f in faults:
        kind = f["kind"]
        e = f["evidence"]
        expl = f.get("note") or e.get("why", "")
        if e["type"] == "reading" and e.get("why") and e["why"] not in expl:
            expl = (expl + " " + e["why"]).strip() if expl and not expl.startswith("flagged") and not expl.startswith("added") else e["why"]
        out.append({
            "id": f["id"], "family": FAMILY.get(kind, f.get("family", "")), "kind": kind, "basis": basis_of(f),
            "citation": citation(*f["site"]), "words": f["words"], "target_citation": target_of(f), "explanation": expl,
            "severity": f.get("severity") or SEVERITY.get(kind, "low"), "source": source_of(f),
            "shape": f.get("shape") or SHAPE.get(kind, ""),
            "screen_note": f.get("screenNote", "") or (("proved by " + e["theorem"]) if e["type"] == "model" else ""), "featured": bool(f.get("featured")),
            "origin": f.get("origin", ""), "origin_reason": f.get("originReason", ""), "introduced_by": f.get("introducedBy", ""),
            "label": f["site"][0], "path": f["site"][1]})
    return out


COLS = ["id", "family", "kind", "basis", "citation", "words", "target_citation", "explanation", "severity", "source", "shape",
        "screen_note", "featured", "origin", "origin_reason", "introduced_by", "label", "path"]

SCHEMA = """# results/: the columns

The fault files (`faults.csv`, `faults.jsonl`, `by-family/*.csv`, `logical.csv`) share these columns, after the schema
of Lexifina's [lean-us-law](https://github.com/lexifina/lean-us-law) (`results/SCHEMA.md` there), with three added:
`origin`, `origin_reason` and `introduced_by`.

| column | meaning |
|---|---|
| `id` | the fault's identifier; the Lean value carries the same `id` in `{lib}/Faults.lean` |
| `family` | `reference`, `numbering`, `wording`, `logic` or `outdated` |
| `kind` | the fault's kind (below) |
| `basis` | `proved` (Lean's kernel proves it from the official structure or words), `mechanical` (a program check finds it; the kernel proves the textual half), `reading` (two independent readings agree; never marked proved) |
| `citation` | where the faulty words are |
| `words` | the words, quoted from the official text |
| `target_citation` | the other provision involved: the one cited, the one in conflict, the one repeated |
| `explanation` | what is wrong, in one or two sentences |
| `severity` | `high` (the law, read as written, does something it plainly does not mean, or cannot be followed), `medium` (a citation or name that misleads), `low` (a slip whose meaning is clear) |
| `source` | which check or reading found it |
| `shape` | for figures and conditions: `two figures`, `words`, `never applies`, `always true`, `past when written`, `target absent`, `target revoked or vetoed` |
| `screen_note` | a caution for the reader, where one applies |
| `featured` | `true` for the faults described at length in `LOGIC.md` and the README |
| `origin` | `law` (the words are the law's: the Constitution as promulgated in 1988, or the amendment that wrote them) or `compilation` (the words are in the Presidency's compiled text but not in the text as promulgated); see `results/fault-origin.json` |
| `origin_reason` | the source checked, and what it says |
| `introduced_by` | the law that wrote the faulty words, or that broke them later |

Kinds, by family (Lexifina's current name in brackets where it differs):

* reference: `danglingRef` (the cited unit does not exist), `refToInactive` (it is revoked or vetoed), `wrongReference` (it exists but cannot be the one meant)
* numbering: `duplicateDesignation`, `designationGap`, `draftingRule` (against LC 95/1998, which art. 1º, parágrafo único, extends to the amendments, or the text's own convention)
* wording: `wrongWord`, `missingWord`, `extraWord`, `punctuation`, `figureSlip` (a figure that disagrees with its own words)
* logic: `contradiction` (conflicting rules: two rules that cannot both be followed, nothing deciding which wins),
  `conflictingFigures` (two figures for one thing that disagree), `conflictingDefinition` (one term given two meanings in
  overlapping scopes, with no rule of priority), `circular` (a definition that depends on itself, so its meaning cannot be
  settled), `vacuousCondition` [`impossibleRule`] (a rule, condition or exception that can never apply or never be met,
  or a restriction that every case meets), `gap` (a case the rule plainly means to cover that none of its branches reaches)
* outdated: `expired`, `staleName`, `heldUnconstitutional` (the Supreme Federal Court held the words unconstitutional and the compilation prints them in force), `supersededByAmendment`
"""


def main():
    rs = rows()
    (RES / "by-family").mkdir(parents=True, exist_ok=True)

    def write_csv(p, rows_):
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS)
            w.writeheader()
            for r in rows_:
                w.writerow(r)

    write_csv(RES / "faults.csv", rs)
    with open(RES / "faults.jsonl", "w", encoding="utf-8") as fh:
        for r in rs:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    for fam in sorted({r["family"] for r in rs}):
        write_csv(RES / "by-family" / f"{fam}.csv", [r for r in rs if r["family"] == fam])
    write_csv(RES / "logical.csv", [r for r in rs if r["family"] == "logic"])
    summ = {"total": len(rs), "byFamily": Counter(r["family"] for r in rs), "byKind": Counter(r["kind"] for r in rs),
            "byBasis": Counter(r["basis"] for r in rs), "bySeverity": Counter(r["severity"] for r in rs),
            "byOrigin": Counter(r["origin"] for r in rs),
            "familyBasis": Counter(f"{r['family']}/{r['basis']}" for r in rs)}
    (RES / "summary.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(RES / "summary.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["family", "kind", "basis", "origin", "count"])
        for (fam, k, b, o), n in sorted(Counter((r["family"], r["kind"], r["basis"], r["origin"]) for r in rs).items()):
            w.writerow([fam, k, b, o, n])
    lib = "BrConst" if PENAL else "BrLaw"
    (RES / "SCHEMA.md").write_text(SCHEMA.replace("{lib}", lib), encoding="utf-8")
    print(json.dumps({k: summ[k] for k in ("total", "byFamily", "byBasis", "byOrigin")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
