#!/usr/bin/env python3
"""Print the README's fault table and counts block from results/ (the README's numbers come from here)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
F = json.loads((ROOT / "results/faults.json").read_text(encoding="utf-8"))
FAM = {"danglingRef": "reference", "refToInactive": "reference", "wrongReference": "reference",
       "punctuation": "wording", "wrongWord": "wording", "missingWord": "wording", "extraWord": "wording",
       "figureSlip": "wording", "contradiction": "logic", "conflictingFigures": "logic", "gap": "logic",
       "vacuousCondition": "logic", "circular": "logic", "conflictingDefinition": "logic",
       "expired": "outdated", "staleName": "outdated", "heldUnconstitutional": "outdated",
       "supersededByAmendment": "outdated"}
EV = {"inactive": "proved", "missing": "proved", "drafting": "proved", "pastDate": "proved",
      "misaimed": "words proved, intent read", "held": "in force proved, holding recorded",
      "amendment": "in force proved, holding recorded", "reading": "quote proved, two readings agree",
      "model": "proved over a model of the words"}
ORDER = ["reference", "wording", "logic", "outdated"]


def cite(f):
    a, p = f["site"]
    if not p:
        return f"art. {a}"
    p = p.replace("pu", "p.u.").replace("p1", "§ 1º").replace("p2", "§ 2º").replace("p3", "§ 3º").replace("p4", "§ 4º")
    return f"art. {a}, {p.replace('/', ', ')}"


def key(f):
    a = f["site"][0]
    n = int(a.split("-")[0].replace(".", ""))
    return (ORDER.index(FAM[f["kind"]]), f["kind"], n, a)


PT = "--pt" in sys.argv
FAM_PT = {"reference": "remissão", "wording": "redação", "logic": "lógica", "outdated": "desatualização"}
EV_PT = {"inactive": "provado", "missing": "provado", "drafting": "provado", "pastDate": "provado",
         "misaimed": "palavras provadas, intenção lida", "held": "vigência provada, decisão registrada",
         "amendment": "vigência provada, decisão registrada", "reading": "citação provada, duas leituras concordam",
         "model": "provado sobre um modelo das palavras"}


def intro_pt(t):
    return (t.replace("(original text)", "(texto original)")
             .replace(" (the words; the institution they name was abolished later)", " (as palavras; o instituto que nomeiam foi extinto depois)")
             .replace(" (broke later: the citing words were left as they were)", " (quebrou depois: as palavras que remetem ficaram como estavam)")
             .replace("vetoed at sanction; the citing words came in with the same law", "vetado na sanção; as palavras que remetem vieram com a mesma lei")
             .replace("(broke later)", "(quebrou depois)").replace("(redação)", "(redação)")
             .replace("the Planalto compilation (not the law)", "a compilação do Planalto (não a lei)"))


if PT:
    print("| família | tipo | onde | palavras | evidência | introduzido por |")
else:
    print("| family | kind | where | words | evidence | introduced by |")
print("|---|---|---|---|---|---|")
ONLY = "compilation" if "--compilation" in sys.argv else "law"
for f in sorted((f for f in F if f.get("origin", "law") == ONLY), key=key):
    w = f["words"].replace("|", "\\|")
    w = w if len(w) <= 70 else w[:67] + "..."
    fam, ev, ib = FAM[f["kind"]], EV[f["evidence"]["type"]], f.get("introducedBy", "")
    if PT:
        fam, ev, ib = FAM_PT[fam], EV_PT[f["evidence"]["type"]], intro_pt(ib)
    print(f"| {fam} | {f['kind']} | {cite(f)} | {w} | {ev} | {ib} |")
