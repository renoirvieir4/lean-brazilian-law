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
    corpus = load("data/corpus.json")
    refs = load("data/refs.json")
    st = load("results/structure.json")
    faults = load("results/faults.json", [])
    figs = load("results/figures.json", {"agree": [], "spills": []})
    qty = load("results/quantities.json", [])
    brk = load("results/brackets.json", [])
    audit = load("results/unit-audit.json", {})
    cands = load("results/fault-candidates.json", [])
    rules = []
    rf = ROOT / "results/rules.jsonl"
    if rf.exists():
        rules = [json.loads(l) for l in rf.read_text(encoding="utf-8").splitlines() if l.strip()]
    reviews = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "review/rules/review").glob("batch-*.json"))]
    rv_units = [u for r in reviews for u in r.get("units", [])]
    rv_faults = [x for r in reviews for x in r.get("faults", [])]
    rv_cites = [x for r in reviews for x in r.get("citations", [])]
    third = [c for f in sorted(ROOT.glob("data/faults-confirmations*.json")) for c in json.loads(f.read_text(encoding="utf-8"))]
    arts = [a for i in corpus["instruments"] for a in i["articles"]]
    units = [u for a in arts for u in a["units"]]
    counts = {
        "instruments": [{"id": i["id"], "title": i["title"], "excerpt": i["excerpt"], "articles": len(i["articles"]),
                         "units": sum(len(a["units"]) for a in i["articles"]), "sha256": i["source"]["sha256"], "url": i["source"]["url"]}
                        for i in corpus["instruments"]],
        "articles": {"total": len(arts), "byStatus": Counter(a["status"] for a in arts)},
        "units": {"total": len(units), "byKind": Counter(u["kind"] for u in units), "byStatus": Counter(u["status"] for u in units),
                  "read": sum(1 for u in units if u["status"] == "inForce" and not u.get("amending") and not all(ch in " .;:," for ch in u["words"]))},
        "references": {"citations": len(refs), "checked": sum(1 for r in refs if r["form"] not in ("external", "revocation")),
                       "external": sum(1 for r in refs if r["form"] == "external"),
                       "revocation": sum(1 for r in refs if r["form"] == "revocation"),
                       "acrossLaws": sum(1 for r in refs if r.get("crossInstrument")),
                       "targets": st["refs"], "byForm": Counter(r["form"] for r in refs), "failing": len(st["refsBad"]),
                       "correctedByReading": len(load("data/refs-overrides.json", []))},
        "structure": {k: (len(v) if isinstance(v, list) else {kk: len(vv) for kk, vv in v.items()})
                      for k, v in st.items() if isinstance(v, (list, dict)) and k != "refsBad"},
        "figures": {"agree": len(figs["agree"]), "spills": len(figs["spills"])},
        "quantities": {"groups": len(qty), "figures": sum(len(fs) for g in qty for fs in g["figures"].values()),
                       "brackets": len(brk), "bracketFaults": sum(len(b["faults"]) for b in brk)},
        "amendments": {"total": sum(1 for i in corpus["instruments"] if i["id"].startswith("EC")),
                       "ownArticles": sum(1 for i in corpus["instruments"] if i["id"].startswith("EC") for a in i["articles"] if not a.get("amending")),
                       "amendingArticles": sum(1 for i in corpus["instruments"] if i["id"].startswith("EC") for a in i["articles"] if a.get("amending"))},
        "audit": {"pageUnits": audit.get("page", {}).get("units"), "pageFound": audit.get("page", {}).get("found"),
                  "douUnits": sum(audit.get("units", {}).values()), "douFound": sum(audit.get("found", {}).values()),
                  "renderingUnits": audit.get("rendering", {}).get("units"), "renderingFound": audit.get("rendering", {}).get("found")},
        "faults": {"total": len(faults), "byOrigin": Counter(f["origin"] for f in faults), "byFamily": Counter(f["family"] for f in faults),
                   "byKind": Counter(f["kind"] for f in faults), "byInstrument": Counter(f["instrument"] for f in faults),
                   "byEvidence": Counter(f["evidence"]["type"] for f in faults),
                   "lawByFamily": Counter(f["family"] for f in faults if f["origin"] == "law")},
        "rules": {"total": len(rules), "byKind": Counter(r["kind"] for r in rules),
                  "byInstrument": Counter(r["art"].split(":")[0] for r in rules)},
        "review": {"batches": len(reviews), "units": len(rv_units), "ok": sum(u.get("verdict") == "ok" for u in rv_units),
                   "fixed": sum(u.get("verdict") == "fixed" for u in rv_units),
                   "fixedFields": Counter(f for u in rv_units if u.get("verdict") == "fixed" for f in u.get("fields", [])),
                   "faultVerdicts": Counter(x.get("verdict") for x in rv_faults),
                   "wrongCitations": sum(1 for c in rv_cites if c.get("verdict") == "wrong"),
                   "thirdReading": Counter(t.get("verdict") for t in third),
                   "candidates": Counter(c["status"] for c in cands)},
    }
    (ROOT / "results/counts.json").write_text(json.dumps(counts, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: counts[k] for k in ("articles", "faults", "rules", "review")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
