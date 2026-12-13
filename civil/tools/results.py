#!/usr/bin/env python3
"""Compile results/counts.json from the generated data and the review logs. Numbers in the README come from here."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(p, default=None):
    f = ROOT / p
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else default


def main():
    cc = load("data/cc.json")
    refs = load("data/refs.json")
    st = load("results/structure.json")
    faults = load("results/faults.json", [])
    figs = load("results/figures.json", [])
    arts = cc["articles"]
    units = [u for a in arts for u in a["units"]]
    rules = []
    rf = ROOT / "results/rules.jsonl"
    if rf.exists():
        rules = [json.loads(l) for l in rf.read_text(encoding="utf-8").splitlines() if l.strip()]
    reviews = []
    for f in sorted((ROOT / "review/rules/review").glob("batch-*.json")):
        reviews.append(json.loads(f.read_text(encoding="utf-8")))
    rv_units = [u for r in reviews for u in r.get("units", [])]
    rv_faults = [x for r in reviews for x in r.get("faults", [])]
    fixed_fields = Counter(f for u in rv_units if u.get("verdict") == "fixed" for f in u.get("fields", []))
    census = load("review/refs-census-verdicts.json", {})
    counts = {
        "source": cc["source"],
        "articles": {
            "total": len(arts),
            "numbered": sum(1 for a in arts if not a["suffix"]),
            "lettered": sum(1 for a in arts if a["suffix"]),
            "byStatus": Counter(a["status"] for a in arts),
        },
        "units": {"total": len(units), "byKind": Counter(u["kind"] for u in units), "byStatus": Counter(u["status"] for u in units)},
        "amendmentNotes": {
            "unitsWithNotes": sum(1 for u in units if u["notes"]),
            "redacaoDada": sum(1 for u in units for n in u["notes"] if n.startswith("Redação dada")),
            "incluido": sum(1 for u in units for n in u["notes"] if n.startswith("Incluíd")),
            "revogado": sum(1 for u in units for n in u["notes"] if n.lower().startswith("revogad")),
        },
        "references": {
            "citations": len(refs),
            "internalCitations": sum(1 for r in refs if r["form"] != "external"),
            "externalCitations": sum(1 for r in refs if r["form"] == "external"),
            "internalTargets": st["refs"],
            "byForm": Counter(r["form"] for r in refs),
            "failing": len(st["refsBad"]),
            "censusSecondReading": census.get("summary", {}),
        },
        "structure": {k: len(v) for k, v in st.items() if isinstance(v, list) and k != "refsBad"},
        "figures": {"pairs": len(figs), "disagree": 0},
        "faults": {
            "total": len(faults),
            "byKind": Counter(f["kind"] for f in faults),
            "byOrigin": Counter(f.get("origin", "") for f in faults),
            "lawByKind": Counter(f["kind"] for f in faults if f.get("origin") == "law"),
            "proved": sum(1 for f in faults if f["evidence"]["type"] in ("inactive", "missing", "drafting", "pastDate", "figure", "duplicate", "gap")),
            "recorded": sum(1 for f in faults if f["evidence"]["type"] in ("held", "amendment", "reading", "misaimed")),
        },
        "rules": {
            "total": len(rules), "byKind": Counter(r["kind"] for r in rules),
            "unitsEncoded": len({(r["art"], r["path"]) for r in rules}),
        },
        "originAudit": (lambda o: {"unitsChecked": o["units"]["unitsChecked"],
                                   "unitsNotInCompilationPage": len(o["units"]["notInCompilation"]),
                                   "unannotatedUnitsNotInEnactedText": len(o["units"]["unannotatedNotInEnacted"])}
                        )(load("results/fault-origin.json")),
        "bill": (lambda b, l: {"instructions": l.get("instructions"), "rewritten": l.get("rewritten"), "added": l.get("added"),
                               "unnumbered": l.get("unnumbered"), "revocations": l.get("revocations"),
                               "findings": len(b.get("findings", [])),
                               "byEvidence": Counter(f["evidence"] for f in b.get("findings", [])),
                               "byKind": Counter(f["kind"] for f in b.get("findings", [])),
                               "correctedInAvulso": sum(1 for f in b.get("findings", []) if f["avulso"] != "still there"),
                               "readingRejected": b.get("readingRejected")})(load("results/bill-lint.json", {}), load("data/bill/lint.json", {})),
        "secondReading": {
            "batchesReviewed": len(reviews),
            "units": len(rv_units),
            "ok": sum(1 for u in rv_units if u.get("verdict") == "ok"),
            "fixed": sum(1 for u in rv_units if u.get("verdict") == "fixed"),
            "fixedFields": fixed_fields,
            "faultsConfirmed": sum(1 for x in rv_faults if x.get("verdict") == "confirmed"),
            "faultsRejected": sum(1 for x in rv_faults if x.get("verdict") == "rejected"),
            "faultsAdded": sum(1 for x in rv_faults if x.get("verdict") == "added"),
        },
    }
    (ROOT / "results/counts.json").write_text(json.dumps(counts, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(counts, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
