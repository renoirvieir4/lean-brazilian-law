#!/usr/bin/env python3
"""Candidates for the cross-check of the Civil Code and the criminal laws against the Constitution.

Every typed rule of a code (the codes' own rules layers, read by two readers in their projects) is set beside the rules
of the Constitution, the ADCT and the amendments' own articles that are about the same thing (shared rare words, cosine
similarity), and kept as a candidate when the pair could hold one of Lexifina's logical kinds:

  definitions  a code definition beside a constitutional rule that uses or defines the same term, and a constitutional
               definition beside a code rule that uses its term (conflictingDefinition, circular)
  figures      a code rule and a constitutional rule about the same thing that both set a figure (an age, a period, an
               amount, an area, a share), the figures differing (conflictingFigures)
  rules        a code rule of opposite force to a constitutional one (a code prohibition beside a constitutional right,
               a code crime beside a constitutional freedom, a code penalty beside a constitutional ban), or a code rule
               that puts conditions on a constitutional right or permission (contradiction, vacuousCondition, gap)

The codes are read from the pinned Lake packages (audit/.lake/packages), so the candidates are reproducible from the revisions
in audit/lake-manifest.json. Only units in force on both sides are paired.

Output: review/cross/input/<code>-<kind>[-n].md (for the readers), review/cross/input/candidates.json

    python3 tools/cross_sweep.py
"""
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "audit/.lake/packages"
OUT = ROOT / "review/cross/input"
CIVIL = PKG / "lean-brazilian-civil-code"
PENAL = PKG / "lean-brazilian-criminal-code"

STOP = set("""a o as os um uma uns umas de do da dos das em no na nos nas por pelo pela pelos pelas para com sem sob
sobre entre ate que se ou e nao mais menos como quando onde qual quais cujo cuja seu sua seus suas lhe lhes ele ela
eles elas este esta isto esse essa aquele aquela ao aos à às pode podera deve devera sera serao ser sao foi ha tem
caso casos forma termos qualquer outro outra outros outras mesmo mesma artigo art codigo lei inciso paragrafo
caput salvo exceto ainda tambem bem assim desde todo toda todos todas cada nos termos disposto previsto prevista
constituicao federal""".split())


def fold(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def toks(s):
    return [w for w in re.findall(r"[a-z]{4,}", fold(s)) if w not in STOP]


def load_rules(path, prefix=""):
    out = []
    for l in path.read_text(encoding="utf-8").splitlines():
        if l.strip():
            r = json.loads(l)
            r["art"] = prefix + r["art"]
            out.append(r)
    return out


def load_words():
    """(label, path) -> (words, status, rubric) for the three corpora; the Civil Code's labels get the prefix CC:."""
    words = {}
    c = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    for i in c["instruments"]:
        for a in i["articles"]:
            for u in a["units"]:
                words[(i["id"] + ":" + a["label"], u["path"])] = (u["words"], u["status"], "")
    c = json.loads((CIVIL / "data/cc.json").read_text(encoding="utf-8"))
    for a in c["articles"]:
        for u in a["units"]:
            words[("CC:" + a["label"], u["path"])] = (u["words"], u["status"], " > ".join(x.get("title") or x.get("head", "") for x in a.get("ctx", [])[-2:]))
    c = json.loads((PENAL / "data/corpus.json").read_text(encoding="utf-8"))
    for i in c["instruments"]:
        for a in i["articles"]:
            for u in a["units"]:
                words[(i["id"] + ":" + a["label"], u["path"])] = (u["words"], u["status"], u.get("rubric", ""))
    return words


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


def cross_pairs(code_ix, const_ix, vecs, ok, threshold, per_rule, limit):
    """(score, i, j): code rule i beside constitutional rule j, cosine >= threshold and ok(i, j); at most per_rule
    constitutional rules for each code rule, best first, at most limit in all."""
    inv = defaultdict(list)
    for j in const_ix:
        for t in vecs[j]:
            inv[t].append(j)
    out = []
    for i in code_ix:
        sc = defaultdict(float)
        for t, x in vecs[i].items():
            lst = inv.get(t, [])
            if len(lst) > 150:
                continue
            for j in lst:
                sc[j] += x * vecs[j][t]
        best = sorted(((s, j) for j, s in sc.items() if s >= threshold and ok(i, j)), reverse=True)[:per_rule]
        out += [(s, i, j) for s, j in best]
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


# the constitutional side of a possible conflict with each kind of code rule
OPPOSED = {
    "prohibition": {"right", "permission", "power", "immunity", "principle"},
    "crime": {"right", "permission", "immunity", "principle", "prohibition"},
    "penaltyChange": {"prohibition", "right", "principle"},
    "duty": {"immunity", "prohibition", "right"},
    "power": {"prohibition", "immunity", "right"},
    "permission": {"prohibition", "duty"},
    "right": {"prohibition", "duty", "power"},
    "exemption": {"duty", "principle", "prohibition", "right"},
    "invalidity": {"right", "permission", "effect"},
    "effect": {"prohibition", "right", "effect"},
    "procedure": {"right", "prohibition", "procedure"},
    "extinction": {"prohibition", "right"},
    "presumption": {"right", "principle"},
}
FIG = re.compile(r"\d|\b(um|uma|dois|duas|tres|quatro|cinco|seis|sete|oito|nove|dez|doze|quinze|dezesseis|dezoito|vinte|"
                 r"trinta|quarenta|cinquenta|sessenta|setenta|cem|metade|terco|dobro)\b")


def has_fig(r):
    s = fold(r.get("when", "") + " " + r.get("amt", ""))
    return bool(s.strip()) and bool(FIG.search(s))


def write(name, title, intro, pairs, live, words, size):
    """Write the pairs in files of `size` pairs; returns the file names."""
    names = []
    parts = [pairs[k:k + size] for k in range(0, len(pairs), size)] or [[]]
    for n, part in enumerate(parts, 1):
        fn = f"{name}.md" if len(parts) == 1 else f"{name}-{n}.md"
        lines = [f"# {title}" + ("" if len(parts) == 1 else f" (part {n} of {len(parts)})"), "", intro, ""]
        for s, i, j in part:
            lines += [f"### pair (similarity {s:.2f})", rule_line(live[i], words), rule_line(live[j], words), ""]
        (OUT / fn).write_text("\n".join(lines) + "\n", encoding="utf-8")
        names.append(fn)
    return names


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.md"):
        f.unlink()
    words = load_words()
    const = load_rules(ROOT / "results/rules.jsonl")
    civil = load_rules(CIVIL / "results/rules.jsonl", "CC:")
    penal = load_rules(PENAL / "results/rules.jsonl")
    live = [r for r in const + civil + penal if words.get((r["art"], r["path"]), ("", "inForce"))[1] == "inForce"]
    docs = [toks(" ".join([r["what"], r.get("who", ""), r.get("quote", ""), " ".join(r.get("cond", []))])) for r in live]
    vecs = tfidf(docs)
    is_const = [r["art"].split(":")[0] in ("CF", "ADCT") or re.match(r"ECR?\d", r["art"]) is not None for r in live]
    cix = [k for k, c in enumerate(is_const) if c]
    stats = {}
    for code, pred in (("cc", lambda r: r["art"].startswith("CC:")), ("penal", lambda r: not r["art"].startswith("CC:"))):
        kix = [k for k, r in enumerate(live) if not is_const[k] and pred(r)]
        st = {"codeRules": len(kix), "constRules": len(cix)}

        # definitions: both directions
        d1 = cross_pairs([k for k in kix if live[k]["kind"] == "definition"], cix, vecs, lambda i, j: True, 0.30, 2, 400)
        d2 = cross_pairs([j for j in cix if live[j]["kind"] == "definition"], kix, vecs, lambda i, j: True, 0.30, 2, 400)
        dp = sorted({(s, i, j) for s, i, j in d1} | {(s, j, i) for s, i, j in d2}, reverse=True)
        st["definitionPairs"] = len(dp)
        st["files"] = write(f"{code}-definitions", "Definitions",
                            "Each pair sets a code rule beside a constitutional rule about the same term; one of them "
                            "defines it. A conflictingDefinition is one term given two meanings in overlapping scopes, "
                            "with nothing in either text deciding which governs; a circular definition depends on "
                            "itself. A narrower definition that sits inside the wider one, or a term the code defines "
                            "for its own purposes ('para os efeitos deste Código') where the Constitution does not use it "
                            "in the same field, is not a fault.", dp, live, words, 110)

        # figures
        fp = cross_pairs([k for k in kix if has_fig(live[k])], [j for j in cix if has_fig(live[j])], vecs,
                         lambda i, j: fold(live[i].get("when", "") + live[i].get("amt", "")) !=
                         fold(live[j].get("when", "") + live[j].get("amt", "")), 0.25, 2, 300)
        st["figurePairs"] = len(fp)
        st["files"] += write(f"{code}-figures", "Figures",
                             "Each pair sets a code rule beside a constitutional rule about the same thing; both set a "
                             "figure (an age, a period, an amount, an area, a share) and the figures differ. Most differ "
                             "for a reason (a different case); a conflictingFigures fault is two figures for the same "
                             "case, nothing deciding which applies.", fp, live, words, 110)

        # rules of opposite force, or a code condition on a constitutional right
        def opp(i, j):
            ki, kj = live[i]["kind"], live[j]["kind"]
            if kj in OPPOSED.get(ki, set()):
                return True
            return bool(live[i].get("cond") or live[i].get("exc")) and kj in ("right", "permission", "immunity")
        rp = cross_pairs([k for k in kix if live[k]["kind"] not in ("definition", "other")], cix, vecs, opp, 0.32, 2, 900)
        st["rulePairs"] = len(rp)
        st["files"] += write(f"{code}-rules", "Rules",
                             "Each pair sets a code rule beside a constitutional rule about the same thing, of opposite "
                             "force, or the code rule puts conditions on what the constitutional rule grants. A "
                             "contradiction is two rules that cannot both be followed in some case, nothing in either "
                             "text deciding which wins; a vacuousCondition is a code condition or exception the "
                             "Constitution makes impossible to meet; a gap is a case the code rule plainly means to cover "
                             "that none of its branches reaches once read with the Constitution. A code rule that "
                             "carries out, repeats or narrows within what the Constitution allows is not a fault.",
                             rp, live, words, 110)
        stats[code] = st
    (OUT / "candidates.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == "__main__":
    main()
