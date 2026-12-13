#!/usr/bin/env python3
"""Mine the typed rules for logic faults, for a reader to judge: conflicting definitions, conflicting figures,
conflicting rules, circular definitions, vacuous conditions.

The rules layer (results/rules.jsonl) states every unit's rules with their kind, who, what, conditions, exceptions,
periods and amounts. This program does not decide anything; it gathers the places where one of the five faults could
be, so that a reader goes through all of them instead of sampling:

  definitions.md     every definition, grouped by the term it defines (two definitions of one term side by side), and
                     marked when the term recurs in its own definiens (a circular candidate)
  figures.md         pairs of rules about the same thing (shared rare words) that set different periods or amounts
  rules.md           pairs of rules about the same thing with opposite force: may / must not, must / need not,
                     must / must not, a right / a prohibition, valid / null
  vacuous.md         conditions on numeric bounds checked mechanically ("menor de 18 ou maior de 14" holds for every
                     age; "maior de 18 e menor de 16" for none), and every rule whose condition or exception sets a
                     bound, an age, a period or a status, for the reader to check it can be met and can fail

    python3 tools/logic_sweep.py <project root>       # writes <root>/review/logic/input/*.md and candidates.json

Works on both projects: the Civil Code (data/cc.json) and the Criminal Code corpus (data/corpus.json).
"""
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
OUT = ROOT / "review/logic/input"

STOP = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pelo pela pelos pelas para com sem sob
sobre entre ate que se ou e nao mais menos como quando onde qual quais cujo cuja seu sua seus suas lhe lhes ele ela
eles elas este esta isto esse essa aquele aquela ao aos à às pode podera deve devera sera serao ser sao foi ha tem
caso casos forma termos qualquer outro outra outros outras mesmo mesma artigo art codigo lei inciso paragrafo
caput salvo exceto ainda tambem bem assim desde todo toda todos todas cada""".split())


def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def toks(s):
    return [w for w in re.findall(r"[a-z]{4,}", fold(s)) if w not in STOP]


def load():
    rules = [json.loads(l) for l in (ROOT / "results/rules.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    words = {}
    if (ROOT / "data/corpus.json").exists():
        c = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
        for i in c["instruments"]:
            for a in i["articles"]:
                for u in a["units"]:
                    words[(i["id"] + ":" + a["label"], u["path"])] = (u["words"], u["status"], u.get("rubric", ""))
    else:
        c = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
        for a in c["articles"]:
            for u in a["units"]:
                words[(a["label"], u["path"])] = (u["words"], u["status"], "")
    return rules, words


def tfidf(docs):
    df = Counter(t for d in docs for t in set(d))
    n = len(docs)
    vecs = []
    for d in docs:
        tf = Counter(d)
        v = {t: (1 + math.log(c)) * math.log(n / df[t]) for t, c in tf.items() if df[t] < n * 0.05}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        vecs.append({t: x / norm for t, x in v.items()})
    return vecs


def pairs_by_similarity(idx, vecs, ok, threshold, limit):
    """Pairs (i, j) from `idx` with cosine >= threshold and ok(i, j), best first."""
    inv = defaultdict(list)
    for i in idx:
        for t in vecs[i]:
            inv[t].append(i)
    scores = defaultdict(float)
    for t, lst in inv.items():
        if len(lst) > 200:
            continue
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                i, j = lst[a], lst[b]
                scores[(i, j)] += vecs[i][t] * vecs[j][t]
    out = [(s, i, j) for (i, j), s in scores.items() if s >= threshold and ok(i, j)]
    out.sort(reverse=True)
    return out[:limit]


def rule_line(r, words):
    w, st, rub = words.get((r["art"], r["path"]), ("", "", ""))
    bits = [f"**{r['art']}** `{r['path'] or 'caput'}` ({r['kind']})" + (f" [{rub}]" if rub else ""),
            f"  - words: {w}", f"  - rule: {r['what']}"]
    if r.get("cond"):
        bits.append("  - conditions: " + " | ".join(r["cond"]))
    if r.get("exc"):
        bits.append("  - exceptions: " + " | ".join(r["exc"]))
    if r.get("when") or r.get("amt"):
        bits.append(f"  - period/amount: {r.get('when', '')} {r.get('amt', '')}".rstrip())
    if r.get("scope"):
        bits.append(f"  - scope: {r['scope']}")
    return "\n".join(bits)


TERM_PATS = [r"considera-se ([^,.;:]{3,80}?)(?: o | a | os | as | quem | aquele| aquela|,|:)",
             r"consideram-se ([^,.;:]{3,80}?)(?: os | as |,|:)",
             r"entende-se (?:por|como) ([^,.;:]{3,80})", r"equipara-se a ([^,.;:]{3,80})", r"equiparam-se a ([^,.;:]{3,80})",
             r"reputa-se ([^,.;:]{3,60})", r"diz-se ([^,.;:]{3,60})", r"^(?:são|é) ([^,.;:]{3,60}?)(?: os | as | o | a |:)",
             r"^([A-ZÁÉÍÓÚ][^,.;:]{3,60}?) (?:é|são) "]


def term_of(r, w):
    for src in (r.get("quote", ""), w):
        for p in TERM_PATS:
            m = re.search(p, src, re.I)
            if m:
                t = " ".join(toks(m.group(1))[:4])
                if t:
                    return t
    return " ".join(toks(r["what"])[:2])


BOUND = re.compile(r"(menor|maior|inferior|superior|mais|menos)\s+(?:de|a|que)\s+(\d+|[a-zç]+)\s*(?:\([^)]*\))?\s*(anos|meses|dias|anos de idade)?", re.I)
PT = {"um": 1, "dois": 2, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7, "oito": 8, "nove": 9, "dez": 10, "onze": 11,
      "doze": 12, "treze": 13, "quatorze": 14, "catorze": 14, "quinze": 15, "dezesseis": 16, "dezessete": 17, "dezoito": 18,
      "vinte": 20, "trinta": 30, "sessenta": 60, "setenta": 70, "noventa": 90}


def bound_val(s):
    return int(s) if s.isdigit() else PT.get(s.lower())


def numeric_checks(words):
    """Two bounds on one quantity joined by "ou" or "e" in one phrase: always true, or never."""
    out = []
    for (art, path), (w, st, _) in words.items():
        if st != "inForce":
            continue
        ms = list(BOUND.finditer(w))
        for a, b in zip(ms, ms[1:]):
            between = w[a.end():b.start()]
            if len(between) > 12 or not re.fullmatch(r"\s*(ou|e)\s*", between):
                continue
            ua, ub = a.group(3) or b.group(3), b.group(3) or a.group(3)
            if ua != ub:
                continue
            va, vb = bound_val(a.group(2)), bound_val(b.group(2))
            if va is None or vb is None:
                continue
            lower = {"menor", "inferior", "menos"}
            ka = "lt" if a.group(1).lower() in lower else "gt"
            kb = "lt" if b.group(1).lower() in lower else "gt"
            if ka == kb:
                continue
            conj = between.strip()
            lt, gt = (va, vb) if ka == "lt" else (vb, va)  # x < lt, x > gt
            verdict = None
            if conj == "ou" and gt < lt:
                verdict = f"always true: every value is below {lt} or above {gt}"
            if conj == "e" and gt >= lt - 1:
                verdict = f"never true: no whole value is above {gt} and below {lt}"
            if verdict:
                out.append({"art": art, "path": path, "phrase": w[a.start():b.end()], "verdict": verdict, "words": w})
    return out


def main():
    rules, words = load()
    OUT.mkdir(parents=True, exist_ok=True)
    live = [r for r in rules]
    docs = [toks(" ".join([r["what"], r.get("who", ""), r.get("quote", "")])) for r in live]
    vecs = tfidf(docs)
    cands = {}

    # 1. definitions, grouped by term; circular candidates
    defs = [(i, r) for i, r in enumerate(live) if r["kind"] == "definition"]
    groups = defaultdict(list)
    for i, r in defs:
        groups[term_of(r, words.get((r["art"], r["path"]), ("",))[0])].append(i)
    # also pair definitions that are textually close but keyed differently
    close = pairs_by_similarity([i for i, _ in defs], vecs, lambda i, j: live[i]["art"] != live[j]["art"], 0.35, 80)
    circ = []
    for i, r in defs:
        t = term_of(r, words.get((r["art"], r["path"]), ("",))[0])
        head = set(t.split())
        rest = toks(r.get("quote", ""))
        if head and len(head) <= 3 and sum(rest.count(h) for h in head) >= 2:
            circ.append(i)
    lines = ["# Definitions", "", f"{len(defs)} definitions in the rules layer. First, terms defined more than once; then "
             "definitions close in wording but keyed apart; then every definition whose defined word recurs in its own "
             "words (a circular candidate); then every other definition.", "", "## Terms defined more than once", ""]
    multi = {t: ix for t, ix in groups.items() if len(ix) > 1}
    for t, ix in sorted(multi.items()):
        lines.append(f"### {t}")
        lines += [rule_line(live[i], words) for i in ix]
        lines.append("")
    lines += ["## Definitions close in wording", ""]
    for s, i, j in close:
        lines += [f"### pair (similarity {s:.2f})", rule_line(live[i], words), rule_line(live[j], words), ""]
    lines += ["## Circular candidates (the defined word recurs in the definition)", ""]
    lines += [rule_line(live[i], words) for i in circ]
    lines += ["", "## Every other definition", ""]
    seen = {i for ix in multi.values() for i in ix} | {i for _, i, _ in close} | {j for _, _, j in close} | set(circ)
    lines += [rule_line(r, words) for i, r in defs if i not in seen]
    (OUT / "definitions.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    cands["definitions"] = {"total": len(defs), "multi": len(multi), "close": len(close), "circular": len(circ)}

    # 2. figures: close rules with different periods or amounts
    fig = [i for i, r in enumerate(live) if (r.get("when") or r.get("amt")) and re.search(r"\d|[a-z]", (r.get("when", "") + r.get("amt", "")))]

    def diff_fig(i, j):
        a = fold(live[i].get("when", "") + " " + live[i].get("amt", "")).strip()
        b = fold(live[j].get("when", "") + " " + live[j].get("amt", "")).strip()
        return a != b and (live[i]["art"], live[i]["path"]) != (live[j]["art"], live[j]["path"])

    fp = pairs_by_similarity(fig, vecs, diff_fig, 0.40, 160)
    # crimes: two descriptions of the same conduct with different penalties (the penalty lines, read by the kernel)
    pen = {}
    pf = ROOT / "results/penalties.json"
    if pf.exists():
        for e in json.loads(pf.read_text(encoding="utf-8"))["entries"]:
            crime = "/".join(e["path"].split("/")[:-1]) if e["path"].split("/")[-1].startswith("pena") else e["path"]
            pen.setdefault((e["art"], crime), e["words"])
    crimes = [i for i, r in enumerate(live) if r["kind"] == "crime"]

    def pen_of(i):
        r = live[i]
        p = r["path"]
        while True:
            if (r["art"], p) in pen:
                return pen[(r["art"], p)]
            if not p:
                return None
            p = "/".join(p.split("/")[:-1])

    cp = pairs_by_similarity(crimes, vecs, lambda i, j: live[i]["art"] != live[j]["art"] and pen_of(i) and pen_of(j)
                             and fold(pen_of(i)) != fold(pen_of(j)), 0.35, 160) if pen else []
    lines = ["# Figures", "", f"{len(fig)} rules set a period or an amount. These {len(fp)} pairs are about the same thing "
             "(shared rare words, cosine similarity shown) and set different figures. Most differ for a reason (a "
             "different case, a different act); a fault is two figures for the same thing.", ""]
    for s, i, j in fp:
        lines += [f"### pair (similarity {s:.2f})", rule_line(live[i], words), rule_line(live[j], words), ""]
    (OUT / "figures.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if cp:
        lines = ["# Crimes with different penalties", "", f"These {len(cp)} pairs of crimes in different articles are described in "
                  "close words and carry different penalties. A fault is the same conduct punished twice, differently, with "
                  "nothing deciding which applies; a crime with an element the other lacks (an agent, an object, a purpose, a "
                  "setting) is a special crime, not a conflict.", ""]
        for s, i, j in cp:
            lines += [f"### crimes (similarity {s:.2f})", rule_line(live[i], words) + f"\n  - penalty: {pen_of(i)}",
                      rule_line(live[j], words) + f"\n  - penalty: {pen_of(j)}", ""]
        (OUT / "crimes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    cands["figures"] = {"rulesWithFigures": len(fig), "pairs": len(fp), "crimePairs": len(cp)}

    # 3. rules with opposite force
    OPP = {frozenset(p) for p in [("permission", "prohibition"), ("duty", "exemption"), ("duty", "prohibition"),
                                  ("right", "prohibition"), ("permission", "invalidity"), ("right", "exemption"),
                                  ("power", "prohibition"), ("crime", "permission"), ("crime", "exemption")]}

    def opposite(i, j):
        ki, kj = live[i]["kind"], live[j]["kind"]
        if (live[i]["art"], live[i]["path"]) == (live[j]["art"], live[j]["path"]):
            return False
        if frozenset((ki, kj)) in OPP:
            return True
        if ki == kj and ki in ("effect", "procedure"):
            ni = bool(re.search(r"\bnão\b|\bnem\b|\bvedad|\bproibid", live[i]["what"]))
            nj = bool(re.search(r"\bnão\b|\bnem\b|\bvedad|\bproibid", live[j]["what"]))
            return ni != nj
        return False

    rp = pairs_by_similarity(list(range(len(live))), vecs, opposite, 0.40, 200)
    lines = ["# Rules with opposite force", "", f"These {len(rp)} pairs of rules are about the same thing (shared rare words) "
             "and have opposite force. Most are a rule and its exception, or rules for different cases; a fault is two rules "
             "that cannot both be followed in some case the law does not settle.", ""]
    for s, i, j in rp:
        lines += [f"### pair (similarity {s:.2f})", rule_line(live[i], words), rule_line(live[j], words), ""]
    (OUT / "rules.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    cands["rules"] = {"pairs": len(rp)}

    # 4. vacuous conditions
    num = numeric_checks(words)
    condl = [i for i, r in enumerate(live) if any(re.search(r"\d|menor|maior|inferior|superior|idade|prazo|anos|dias|meses|"
                                                           r"revogad|extint|desquit|concubin|anterior a|posterior a", c, re.I)
                                                for c in (r.get("cond", []) + r.get("exc", [])))]
    lines = ["# Vacuous conditions", "", "## Bounds checked mechanically", "",
             "Two bounds on one quantity joined by \"ou\" (holds for every value when they overlap) or \"e\" (holds for none "
             "when they do not):", ""]
    for x in num:
        lines += [f"- **{x['art']}** `{x['path'] or 'caput'}`: \"{x['phrase']}\": {x['verdict']}", f"  - words: {x['words']}"]
    lines += ["", f"## Conditions and exceptions to check ({len(condl)} rules)", "",
              "Each rule's conditions or exceptions set a bound, an age, a period or a status. A condition is vacuous when it "
              "can never be met (or can never fail, when it is meant to restrict), so the rule or its exception never applies.", ""]
    lines += [rule_line(live[i], words) for i in condl]
    (OUT / "vacuous.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    cands["vacuous"] = {"mechanical": num, "rulesToCheck": len(condl)}
    (OUT / "candidates.json").write_text(json.dumps(cands, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: (v if k != "vacuous" else {"mechanical": len(v["mechanical"]), "rulesToCheck": v["rulesToCheck"]})
                      for k, v in cands.items()}))
    for x in num:
        print("  mechanical:", x["art"], x["path"], x["phrase"], "->", x["verdict"])


if __name__ == "__main__":
    main()
