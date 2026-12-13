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
    pen = load("results/penalties.json")
    audit = load("results/unit-audit.json")
    law = [r for r in rows if r["origin"] == "law"]
    v = {
        "articles": c["articles"]["total"], "units": c["units"]["total"], "instruments": len(c["instruments"]),
        "faults": s["total"], "faultsLaw": s["byOrigin"].get("law", 0), "faultsComp": s["byOrigin"].get("compilation", 0),
        "proved": s["byBasis"].get("proved", 0), "mechanical": s["byBasis"].get("mechanical", 0), "reading": s["byBasis"].get("reading", 0),
        "refsChecked": c["references"]["checked"], "refsTargets": c["references"]["targets"], "refsFailing": c["references"]["failing"],
        "refsAcross": c["references"]["acrossLaws"], "refsCorrected": c["references"]["correctedByReading"],
        "figures": c["figures"]["agree"], "penalties": pen["counts"]["penalties"], "custodial": pen["counts"]["custodial"],
        "menorPotencial": pen["counts"]["menorPotencial"], "suspensao": pen["counts"]["suspensaoProcesso"],
        "anpp": pen["counts"]["anpp"], "preventiva": pen["counts"]["preventiva"], "whiteCollar": len(pen["whiteCollar"]),
        "qualifiedChecked": len(pen["qualifiedChecked"]), "negligentChecked": len(pen["negligentChecked"]),
        "rules": c["rules"]["total"], "reviewUnits": c["review"]["units"], "reviewOk": c["review"]["ok"],
        "reviewFixed": c["review"]["fixed"], "reviewConfirmed": c["review"]["faultVerdicts"].get("confirmed", 0),
        "reviewRejected": c["review"]["faultVerdicts"].get("rejected", 0), "reviewAdded": c["review"]["faultVerdicts"].get("added", 0),
        "thirdConfirmed": c["review"]["thirdReading"].get("confirmed", 0), "thirdRejected": c["review"]["thirdReading"].get("rejected", 0),
        "wrongCitations": c["review"]["wrongCitations"],
        "pageUnits": audit["page"]["units"], "pageFound": audit["page"]["found"],
        "douUnits": sum(audit["units"].values()), "douFound": sum(audit["found"].values()),
    }
    for y in (20, 16, 12, 8, 4, 3):
        v[f"presc{y}"] = pen["prescription"].get(str(y), 0)
    for fam in ("reference", "numbering", "wording", "logic", "outdated"):
        v[f"law_{fam}"] = sum(r["family"] == fam for r in law)
        v[f"all_{fam}"] = sum(r["family"] == fam for r in rows)
    k = Counter(r["kind"] for r in rows)
    for kind in ("conflictingDefinition", "conflictingFigures", "contradiction", "circular", "vacuousCondition", "gap",
                 "staleName", "expired", "heldUnconstitutional", "danglingRef", "refToInactive", "wrongReference",
                 "wrongWord", "punctuation", "extraWord", "missingWord", "draftingRule", "designationGap", "duplicateDesignation"):
        v["k_" + kind] = k.get(kind, 0)
    v["k_logicProved"] = sum(r["family"] == "logic" and r["basis"] == "proved" for r in rows)
    wc = {"L7492", "L9613", "L8137", "L6385", "L12850", "L8176", "L1521", "L4729", "L12846"}
    v["wcFaults"] = sum(r["label"].split(":")[0] in wc for r in rows)
    v["wcFaultsLaw"] = sum(r["label"].split(":")[0] in wc for r in law)
    return v


def render(tmpl, out, pt):
    v = values()
    t = (ROOT / tmpl).read_text(encoding="utf-8")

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
