#!/usr/bin/env python3
"""Split the corpus into reading batches and write each batch's input for the readers.

Output: review/rules/batches.json, review/rules/input/batch-NN.md, review/rules/input/figures-table.md

Batches follow the corpus in order, by Título of the Constitution, then the ADCT, then the amendments' own articles.
The tax system and public finances (Título VI), the economic order (Título VII), social security (arts. 194 to 204),
the ADCT and the amendments are read in batches of their own, marked `focus`, whose readers also compare every figure
with the same figure stated elsewhere (review/rules/FOCUS.md), from the table of figures written here.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402

ROOT = G.ROOT
IN = ROOT / "review/rules/input"


def live(u):
    return u["status"] == "inForce" and not all(c in " .;:," for c in u["words"]) and not u.get("amending")


def titulo(a):
    t = [c for c in a["ctx"] if c["level"] == "titulo"]
    return t[0]["head"] if t else ""


def cf(t):
    return lambda a: a["ins"] == "CF" and titulo(a) == t


def seguridade(a):
    return a["ins"] == "CF" and 194 <= a["num"] <= 204


# (name, predicate over articles, target units per batch, focus)
PLAN = [
    ("CF, Títulos I e II: princípios fundamentais, direitos e garantias fundamentais", lambda a: a["ins"] == "CF" and titulo(a) in ("TÍTULO I", "TÍTULO II"), 200, False),
    ("CF, Título III: organização do Estado", cf("TÍTULO III"), 200, False),
    ("CF, Título IV: organização dos Poderes", cf("TÍTULO IV"), 205, False),
    ("CF, Título V: defesa do Estado e das instituições democráticas", cf("TÍTULO V"), 200, False),
    ("CF, Título VI: tributação e orçamento", cf("TÍTULO VI"), 180, True),
    ("CF, Título VII: ordem econômica e financeira", cf("TÍTULO VII"), 180, True),
    ("CF, Título VIII: seguridade social (arts. 194 a 204)", seguridade, 180, True),
    ("CF, Títulos VIII e IX: ordem social; disposições gerais", lambda a: a["ins"] == "CF" and titulo(a) in ("TÍTULO VIII", "TÍTULO IX"), 215, False),
    ("ADCT", lambda a: a["ins"] == "ADCT", 180, True),
    ("Emendas Constitucionais: artigos próprios", lambda a: a["ins"].startswith("EC"), 200, True),
]


def batches():
    out, done = [], set()
    for name, pred, target, focus in PLAN:
        arts = [a for a in G.ARTS if pred(a) and a["label"] not in done]
        cur, n = [], 0
        for a in arts:
            k = sum(live(u) for u in a["units"])
            done.add(a["label"])
            if k == 0 and not cur:
                continue
            if cur and n + k > target and n >= target * 0.4:
                out.append((name, cur, focus))
                cur, n = [], 0
            cur.append(a)
            n += k
        if cur:
            # a small remainder joins the batch before it
            if out and out[-1][0] == name and n < target * 0.35:
                out[-1] = (name, out[-1][1] + cur, focus)
            else:
                out.append((name, cur, focus))
    return out


def article_md(a, refs_by_site):
    ins = next(i for i in G.INS if i["id"] == a["ins"])
    lines = [f"## {a['label']}", f"Instrument: {ins['title']}",
             "Context: " + (" › ".join((c["head"] + " " + c["title"]).strip() for c in a["ctx"]) or "-"), ""]
    for u in a["units"]:
        tag = "AMENDING (writes text into the Constitution; do not encode)" if u.get("amending") else ""
        head = f"- path `{u['path']}` [{u['status']}] {u['printed']}"
        if u.get("rubric"):
            head += f" (heading: {u['rubric']})"
        lines.append(head + (" " + tag if tag else ""))
        lines.append(f"  words: {u['words']}")
        if u["notes"]:
            lines.append(f"  notes: {' | '.join(u['notes'])}")
        for r in refs_by_site.get((a["label"], u["path"]), []):
            if r["form"] in ("external", "revocation"):
                lines.append(f"  citation `{r['words']}`: {r['form']} ({r.get('external') or r.get('note') or ''})")
            else:
                tg = ", ".join(f"{t['art']} {t['path'] or 'caput'}" for t in r["targets"] if t.get("art"))
                st = []
                for t in r["targets"]:
                    v = G.unit_at(t.get("art"), t.get("path")) if t.get("art") else None
                    if v is None:
                        st.append("MISSING")
                    elif v["status"] != "inForce":
                        st.append(v["status"].upper())
                lines.append(f"  citation `{r['words']}` → {tg} ({r['form']}{', historical wording' if r.get('historical') else ''})"
                             + (" [target " + ", ".join(sorted(set(st))) + ": found by the program]" if st else ""))
    return "\n".join(lines) + "\n"


FIG = re.compile(r"\d+(?:[.,]\d+)*\s*(?:%|\(|por cento)|por cento|pontos? percentua|\b(?:19|20)\d\d\b|anos? de idade|\bidade\b|"
                 r"\b(?:dias|meses|anos)\b|três quintos|dois terços|maioria absoluta|um terço|um quinto|metade|R\$", re.I)
SUBJECTS = [
    ("previdência e aposentadoria", r"aposentad|previd|pens[ãa]o|segurad|proventos|tempo de contribui"),
    ("precatórios e dívida judicial", r"precat[óo]ri|requisi[çc][õo]es de pequeno valor|pequeno valor"),
    ("tributos: IBS, CBS, ICMS, ISS, IPI, impostos e contribuições", r"imposto|tribut|contribui[çc][ãa]o|al[íi]quota|ICMS|\bIBS\b|\bCBS\b|\bIPI\b"),
    ("repartição de receitas e fundos de participação", r"Fundo de Participa|pertencem|entregar[áa]|reparti[çc]|produto da arrecada"),
    ("educação e saúde: mínimos e fundos", r"ensino|educa[çc]|sa[úu]de|FUNDEB|Fundo de Manuten"),
    ("limites de despesa, regime fiscal, dívida", r"despesa|limite|teto|Regime Fiscal|d[íi]vida|endividamento|opera[çc][õo]es de cr[ée]dito|receita corrente"),
    ("mandatos, idades e prazos de cargos", r"mandato|idade|anos de|elei[çc]|posse|Ministros"),
]


def figures_table():
    rows = ["# Figures in the focus parts, by subject", "",
            "Every unit of Título VI, Título VII, arts. 194 to 204, the ADCT and the amendments' own articles whose words state "
            "a figure. A unit can appear under more than one subject.", ""]
    focus = [a for a in G.ARTS if (a["ins"] != "CF") or titulo(a) in ("TÍTULO VI", "TÍTULO VII") or seguridade(a)]
    for subj, pat in SUBJECTS:
        rows += [f"## {subj}", "", "| unit | words (with the figures) |", "|---|---|"]
        for a in focus:
            for u in a["units"]:
                if not live(u) or not FIG.search(u["words"]) or not re.search(pat, u["words"], re.I):
                    continue
                w = u["words"].replace("|", "/")
                rows.append(f"| {a['label']} {u['path'] or 'caput'} | {w[:420]}{'…' if len(w) > 420 else ''} |")
        rows.append("")
    return "\n".join(rows)


def main():
    IN.mkdir(parents=True, exist_ok=True)
    (ROOT / "review/rules/out").mkdir(parents=True, exist_ok=True)
    refs_by_site = {}
    for r in G.REFS:
        refs_by_site.setdefault((r["site"]["art"], r["site"]["path"]), []).append(r)
    bs = batches()
    frozen = ROOT / "review/rules/batches-frozen.json"
    if frozen.exists():
        # the batches the readers were given: their membership stays fixed when a parser fix adds or removes units
        by = {a["label"]: a for a in G.ARTS}
        fz = json.loads(frozen.read_text(encoding="utf-8"))
        bs = [(b["name"], [by[l] for l in b["articles"] if l in by], b["focus"]) for b in fz]
    meta = []
    only = {int(x) for x in sys.argv[1:]}  # rewrite only these batches' inputs (the others may be in a reader's hands)
    for k, (name, arts, focus) in enumerate(bs, 1):
        nn = "%02d" % k
        units = sum(live(u) for a in arts for u in a["units"])
        meta.append({"batch": nn, "name": name, "focus": focus, "first": arts[0]["label"], "last": arts[-1]["label"],
                     "articles": [a["label"] for a in arts], "units": units})
        body = [f"# Batch {nn}: {name}", f"Articles {arts[0]['label']} to {arts[-1]['label']}: {len(arts)} articles, "
                f"{units} units to encode." + (" Focus batch: read review/rules/FOCUS.md too, and use "
                                               "review/rules/input/figures-table.md." if focus else ""), ""]
        body += [article_md(a, refs_by_site) for a in arts]
        if not only or k in only:
            (IN / f"batch-{nn}.md").write_text("\n".join(body), encoding="utf-8")
    (ROOT / "review/rules/batches.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (IN / "figures-table.md").write_text(figures_table() + "\n", encoding="utf-8")
    for m in meta:
        print(m["batch"], m["name"][:60], len(m["articles"]), "articles", m["units"], "units", "FOCUS" if m["focus"] else "")
    print("total units", sum(m["units"] for m in meta))


if __name__ == "__main__":
    main()
