#!/usr/bin/env python3
"""Split the corpus into reading batches and write each batch's input for the readers.

Output: review/rules/batches.json, review/rules/input/batch-NN.md, review/rules/input/white-collar-table.md

Batches follow the corpus in order. The white-collar laws, and the Criminal Code's crimes against the public
administration and the public faith, are read in batches of their own, marked `whiteCollar`, whose readers also
compare each crime with the related crimes in the other laws (review/rules/WHITECOLLAR.md), from the table of every
white-collar penalty written here.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402

ROOT = G.ROOT
IN = ROOT / "review/rules/input"
PEN = json.loads((ROOT / "results/penalties.json").read_text(encoding="utf-8"))
PEN_BY = {(e["art"], e["path"]): e for e in PEN["entries"]}


def live(u):
    return u["status"] == "inForce" and not all(c in " .;:," for c in u["words"]) and not re.fullmatch(r"pena\d*", u["path"].split("/")[-1])


def cp_num(a):
    return a["num"]


# (name, predicate over articles, target units per batch, whiteCollar)
PLAN = [
    ("CP, Parte Geral", lambda a: a["ins"] == "CP" and a["num"] <= 120, 230, False),
    ("CP, crimes contra a pessoa e o patrimônio", lambda a: a["ins"] == "CP" and 121 <= a["num"] <= 183, 230, False),
    ("CP, crimes contra a propriedade imaterial até a paz pública", lambda a: a["ins"] == "CP" and 184 <= a["num"] <= 288, 240, False),
    ("CP, fé pública, administração pública, finanças públicas, Estado democrático",
     lambda a: a["ins"] == "CP" and a["num"] >= 289, 170, True),
    ("Lei 7.492/1986, Lei 6.385/1976 (arts. 27-C a 27-F), Lei 8.176/1991", lambda a: a["ins"] in ("L7492", "L6385", "L8176"), 400, True),
    ("Lei 9.613/1998", lambda a: a["ins"] == "L9613", 400, True),
    ("Lei 8.137/1990, Lei 4.729/1965, Lei 1.521/1951", lambda a: a["ins"] in ("L8137", "L4729", "L1521"), 400, True),
    ("Lei 12.850/2013", lambda a: a["ins"] == "L12850", 400, True),
    ("Lei 12.846/2013, Lei 9.099/1995 (arts. 61, 89), CPP (arts. 28-A, 313)",
     lambda a: a["ins"] in ("L12846", "L9099", "CPP"), 400, True),
]


def batches():
    out, done = [], set()
    for name, pred, target, wc in PLAN:
        arts = [a for a in G.ARTS if pred(a) and a["label"] not in done]
        cur, n = [], 0
        for a in arts:
            k = sum(live(u) for u in a["units"])
            if cur and n + k > target:
                out.append((name, cur, wc))
                cur, n = [], 0
            cur.append(a)
            n += k
            done.add(a["label"])
        if cur:
            out.append((name, cur, wc))
    return out


def dur(d):
    if d % 360 == 0:
        return f"{d // 360} ano(s)"
    if d % 30 == 0:
        return f"{d // 30} mes(es)"
    return f"{d} dia(s)"


def pen_text(e):
    s = e["sanction"]
    if not s["ranges"]:
        return {"only": "multa apenas", "none": "por remissão (sem faixa própria)"}.get(s["fine"], s["fine"])
    rs = "; ".join(f"{r['custody']} de {dur(r['lo'])} a {dur(r['hi'])}" for r in s["ranges"])
    return rs + {"cumulative": ", e multa", "alternative": ", ou multa", "none": "", "only": ""}[s["fine"]]


def article_md(a, refs_by_site):
    ins = next(i for i in G.INS if i["id"] == a["ins"])
    lines = [f"## {a['label']}", f"Instrument: {ins['title']}" + (" (excerpt)" if ins["excerpt"] else ""),
             "Context: " + " › ".join((c["head"] + " " + c["title"]).strip() for c in a["ctx"]), ""]
    for u in a["units"]:
        tag = "PENALTY (penalty layer; do not encode)" if re.fullmatch(r"pena\d*", u["path"].split("/")[-1]) else ""
        head = f"- path `{u['path']}` [{u['status']}] {u['printed']}"
        if u.get("rubric"):
            head += f" (marginal heading: {u['rubric']})"
        lines.append(head + (" " + tag if tag else ""))
        lines.append(f"  words: {u['words']}")
        if u["notes"]:
            lines.append(f"  notes: {' | '.join(u['notes'])}")
        e = PEN_BY.get((a["label"], u["path"]))
        if e:
            lines.append(f"  penalty read by the kernel: {pen_text(e)}")
        for r in refs_by_site.get((a["label"], u["path"]), []):
            if r["form"] in ("external", "revocation"):
                lines.append(f"  citation `{r['words']}`: {r['form']} ({r.get('external') or r.get('note') or ''})")
            else:
                tg = ", ".join(f"{t['art']} {t['path'] or 'caput'}" for t in r["targets"] if t.get("art"))
                lines.append(f"  citation `{r['words']}` → {tg} ({r['form']})")
    return "\n".join(lines) + "\n"


def main():
    IN.mkdir(parents=True, exist_ok=True)
    (ROOT / "review/rules/out").mkdir(parents=True, exist_ok=True)
    refs_by_site = {}
    for r in G.REFS:
        refs_by_site.setdefault((r["site"]["art"], r["site"]["path"]), []).append(r)
    bs = batches()
    meta = []
    for k, (name, arts, wc) in enumerate(bs, 1):
        nn = "%02d" % k
        units = sum(live(u) for a in arts for u in a["units"])
        meta.append({"batch": nn, "name": name, "whiteCollar": wc, "first": arts[0]["label"], "last": arts[-1]["label"],
                     "articles": [a["label"] for a in arts], "units": units})
        body = [f"# Batch {nn}: {name}", f"Articles {arts[0]['label']} to {arts[-1]['label']}: {len(arts)} articles, "
                f"{units} units to encode." + (" White-collar batch: read review/rules/WHITECOLLAR.md too." if wc else ""), ""]
        body += [article_md(a, refs_by_site) for a in arts]
        (IN / f"batch-{nn}.md").write_text("\n".join(body), encoding="utf-8")
    (ROOT / "review/rules/batches.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    # the table of white-collar penalties, for cross-law comparison
    rows = ["# White-collar, financial and money-laundering crimes: every penalty in the corpus", "",
            "| article | unit | heading | penalty (read by the kernel) | words of the crime (start) |", "|---|---|---|---|---|"]
    for w in PEN["whiteCollar"]:
        a = G.ARTS[G.POS[w["art"]]]
        crime = "/".join(w["path"].split("/")[:-1]) if w["path"].split("/")[-1].startswith("pena") else w["path"]
        cw = next((u["words"] for u in a["units"] if u["path"] == crime), "")
        e = PEN_BY[(w["art"], w["path"])]
        rows.append(f"| {w['art']} | {w['path']} | {w['heading']} | {pen_text(e)} | {cw[:160].replace('|', '/')} |")
    (IN / "white-collar-table.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    for m in meta:
        print(m["batch"], m["name"][:50], len(m["articles"]), "articles", m["units"], "units", "WC" if m["whiteCollar"] else "")


if __name__ == "__main__":
    main()
