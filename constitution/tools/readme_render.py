#!/usr/bin/env python3
"""Render README.md and README.pt-BR.md from their templates, with every number taken from results/.

Templates: docs/README.tmpl.md, docs/README.pt-BR.tmpl.md. A token {{name}} is replaced by the value below; a token
left unknown stops the run, so no number in the READMEs is typed by hand.

    python3 tools/readme_render.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def fmt(n):
    return f"{n:,}" if isinstance(n, int) else str(n)


def ptfmt(n):
    return f"{n:,}".replace(",", ".") if isinstance(n, int) else str(n)


def values():
    c = load("results/counts.json")
    s = load("results/summary.json")
    rows = [json.loads(l) for l in (ROOT / "results/faults.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    audit = load("results/unit-audit.json")
    law = [r for r in rows if r["origin"] == "law"]
    ins = {i["id"]: i for i in c["instruments"]}
    ecs = [i for i in c["instruments"] if i["id"].startswith("EC")]
    v = {
        "articles": c["articles"]["total"], "units": c["units"]["total"], "instruments": len(c["instruments"]),
        "cfArticles": ins["CF"]["articles"], "cfUnits": ins["CF"]["units"], "adctArticles": ins["ADCT"]["articles"],
        "adctUnits": ins["ADCT"]["units"], "amendments": len(ecs), "ecOwn": c["amendments"]["ownArticles"],
        "ecUnits": sum(i["units"] for i in ecs), "ecAmending": c["amendments"]["amendingArticles"],
        "faults": s["total"], "faultsLaw": s["byOrigin"].get("law", 0), "faultsComp": s["byOrigin"].get("compilation", 0),
        "proved": s["byBasis"].get("proved", 0), "mechanical": s["byBasis"].get("mechanical", 0), "reading": s["byBasis"].get("reading", 0),
        "refsChecked": c["references"]["checked"], "refsTargets": c["references"]["targets"], "refsFailing": c["references"]["failing"],
        "refsAcross": c["references"]["acrossLaws"], "refsCorrected": c["references"]["correctedByReading"],
        "figures": c["figures"]["agree"], "brackets": c["quantities"]["brackets"], "bracketFaults": c["quantities"]["bracketFaults"],
        "quantityFigures": c["quantities"]["figures"], "quantityGroups": c["quantities"]["groups"],
        "rules": c["rules"]["total"], "reviewUnits": c["review"]["units"], "reviewOk": c["review"]["ok"],
        "reviewFixed": c["review"]["fixed"], "reviewConfirmed": c["review"]["faultVerdicts"].get("confirmed", 0),
        "reviewRejected": c["review"]["faultVerdicts"].get("rejected", 0), "reviewAdded": c["review"]["faultVerdicts"].get("added", 0),
        "thirdConfirmed": c["review"]["thirdReading"].get("confirmed", 0), "thirdRejected": c["review"]["thirdReading"].get("rejected", 0),
        "wrongCitations": c["review"]["wrongCitations"],
        "pageUnits": audit["page"]["units"], "pageFound": audit["page"]["found"],
        "douUnits": sum(audit["units"].values()), "douFound": sum(audit["found"].values()),
    }
    for fam in ("reference", "numbering", "wording", "logic", "outdated"):
        v[f"law_{fam}"] = sum(r["family"] == fam for r in law)
        v[f"all_{fam}"] = sum(r["family"] == fam for r in rows)
    k = Counter(r["kind"] for r in rows)
    for kind in ("conflictingDefinition", "conflictingFigures", "contradiction", "circular", "vacuousCondition", "gap",
                 "staleName", "expired", "heldUnconstitutional", "danglingRef", "refToInactive", "wrongReference",
                 "wrongWord", "punctuation", "extraWord", "missingWord", "draftingRule", "designationGap", "duplicateDesignation"):
        v["k_" + kind] = k.get(kind, 0)
    n = v["law_numbering"]
    v["law_numbering_en"] = "no numbering faults" if n == 0 else f"{n} numbering faults"
    v["law_numbering_pt"] = "nenhum defeito de numeração" if n == 0 else f"{n} defeitos de numeração"
    v["addedProved"] = c["review"]["candidates"].get("addedProvedByProgram", 0)
    v["k_logicProved"] = sum(r["family"] == "logic" and r["basis"] == "proved" for r in rows)
    # the cross-check of the Civil Code and the criminal laws against the Constitution (CROSSCHECK.md)
    xf = ROOT / "results/cross/faults.jsonl"
    if xf.exists():
        x = [json.loads(l) for l in xf.read_text(encoding="utf-8").splitlines() if l.strip()]
        st = load("review/cross/stats.json")
        xk = Counter(r["kind"] for r in x)
        v.update({"x_total": len(x), "x_cc": sum(r["code"] == "cc" for r in x), "x_penal": sum(r["code"] == "penal" for r in x),
                  "x_articles": st["articlesRead"], "x_batches": st["batchesRead"]})
        for kind in ("contradiction", "conflictingFigures", "conflictingDefinition", "circular", "vacuousCondition", "gap",
                     "staleName", "heldUnconstitutional"):
            v["x_" + kind] = xk.get(kind, 0)
    return v


def render(tmpl, out, pt):
    v = values()
    t = (ROOT / tmpl).read_text(encoding="utf-8")

    hl = ROOT / ("docs/highlights.pt-BR.md" if pt else "docs/highlights.md")
    t = t.replace("{{HIGHLIGHTS_PT}}" if pt else "{{HIGHLIGHTS_EN}}", hl.read_text(encoding="utf-8").strip() if hl.exists() else "")

    def sub(m):
        key = m.group(1)
        if key not in v:
            sys.exit(f"{tmpl}: unknown token {{{{{key}}}}}")
        return (ptfmt if pt else fmt)(v[key])

    (ROOT / out).write_text(re.sub(r"\{\{(\w+)\}\}", sub, t), encoding="utf-8")


def main():
    render("docs/README.tmpl.md", "README.md", False)
    render("docs/README.pt-BR.tmpl.md", "README.pt-BR.md", True)
    print("README.md, README.pt-BR.md rendered")


if __name__ == "__main__":
    main()
