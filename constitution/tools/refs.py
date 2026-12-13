#!/usr/bin/env python3
"""Find the cross-references in the words of the Civil Code and resolve them.

Input:  data/cc.json (tools/parse.py)
Output: data/refs.json

The Code's references are plain text: nothing in the official HTML tags them.
This finder reads them by pattern, the forms the Code uses:

  art. 1.829 / arts. 1.829 a 1.844 / arts. 186 e 187 / arts. 1.314 ao 1.358-A
  inciso II do art. 1.829 / incisos I a IV do art. 1.557
  § 2º do art. 1.331 / §§ 1º e 2º do art. 1.331 / parágrafo único do art. 1.640
  inciso I do § 1º do art. 4º / inciso III do caput do art. 1.368-D
  art. 1.640, parágrafo único / art. 1.584, § 5º / art. 198, inciso I / art. 1.829, I
  art. 618 e seu parágrafo único
  deste artigo / do artigo antecedente / do artigo seguinte / parágrafo antecedente
  § 2º (alone: the same article) / inciso II (alone) / caput (alone)

and sorts out the ones that cite another law ("art. 23 da Lei nº 11.771",
"art. 921 do Código de Processo Civil", "do Código Civil anterior").

Every internal reference becomes (site, target article, target path). Whether
the target exists and is in force is NOT decided here: the generator writes
each reference into Lean with the target's position, and the kernel decides.
This program only reads the words. Its precision is measured on a hand-read
sample (results/refs-precision-*.json) and stated in the README.

Paths: "" article (caput), "I" inciso of the caput, "I/a" alínea, "pu"
parágrafo único, "p2" § 2º, "p2/I" inciso I of § 2º.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CC = ROOT / "data/cc.json"
OUT = ROOT / "data/refs.json"

ROMAN_V = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman_to_int(s):
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMAN_V[ch]
        total = total - v if v < prev else total + v
        prev = max(prev, v)
    return total


def int_to_roman(n):
    out = ""
    for v, s in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


ORD = r"(?:\.?\s?(?:º|°|o(?![a-zà-ÿ])))?"  # "§ 5.º" in the amendments of 1992-1993
NUM = r"(\d\.\d{3}|\d{1,4})" + ORD + r"(?:\s?-\s?([A-Z]{1,2})(?![a-zà-ÿ]))?"
NUM_NC = r"(?:\d\.\d{3}|\d{1,4})" + ORD + r"(?:\s?-\s?[A-Z]{1,2}(?![a-zà-ÿ]))?"
ROM = r"(?-i:[IVXLC]+)"  # never a lower-case alínea letter (c, d, i, l, v, x), whatever the flags
LET = r"[a-z]"

# list of numbers: "1.829", "186 e 187", "1.407, 1.408, 2ª parte, e 1.409", "1.829 a 1.844", "1.314 ao 1.358-A"
NUMLIST = NUM_NC + r"(?:\s*(?:,\s*(?:\d+ª parte,?\s*)?(?:e\s+|ou\s+)?|\s+e\s+|\s+ou\s+|\s+a\s+|\s+ao\s+|\s+até\s+(?:o\s+)?)" + NUM_NC + r")*"
ROMLIST = ROM + r"(?:\s*(?:,\s*(?:e\s+)?|\s+e\s+|\s+a\s+|\s+ao\s+)" + ROM + r")*"
LETLIST = LET + r"(?:\s*(?:,\s*(?:e\s+)?|\s+e\s+|\s+a\s+)" + LET + r")*"
LETTER = r"(?:-[A-Z](?![a-zà-ÿ]))?"  # a lettered paragraph: "§ 3º-A"
# "§§ 9º, 12 e 17": the numbers after "§§" are all paragraphs; after a single "§" a bare number is the next article of a
# list ("arts. 39, § 4º, 57, § 7º, 150, II"), and only "§ 1º e 2º" or "§ 1º, § 2º" continue it
PARLIST = (r"(?:§§\s*" + r"\d+" + ORD + LETTER + r"(?:\s*(?:,\s*(?:e\s+)?|\s+e\s+|\s+a\s+)(?:§\s*)?\d+(?!\d)" + ORD + LETTER + r"(?!\s*,\s*(?:§|(?-i:[IVXLC]+)\b)))*"
           r"|§\s*\d+" + ORD + LETTER + r"(?:\s*,\s*(?:e\s+)?§\s*\d+" + ORD + LETTER + r"|\s+e\s+(?:§\s*)?\d+" + ORD + LETTER + r"(?![\d,]*\s*(?:,|\s)\s*[IVXLC]+\b))*)")

CONN = r"\s+(?:d[oa]s?|n[oa]s?|a[os]?|pel[oa]s?|em)\s+"

# the chain of subdivisions written before an article anchor
PRE = (
    r"(?:(?P<ali>al[íi]neas?\s+[\"“]?" + LETLIST + r"[\"”]?)" + CONN + r")?"
    r"(?:(?P<inc>incisos?\s+" + ROMLIST + r")" + CONN + r")?"
    r"(?:(?P<par>" + PARLIST + r"|par[áa]grafo\s+[úu]nico|par[áa]grafos?\s+\d+" + ORD + r"|caput)" + CONN + r")?"
)

ANCHOR_NUM = re.compile(r"\b(?P<kw>arts?\.|artigos?)\s*(?P<nums>" + NUMLIST + r")", re.I)
ANCHOR_REL = re.compile(
    r"\b(?P<kw>artigos?)\s+(?P<rel>antecedentes?|anteriores?|anterior|seguintes?|subseq[uü]entes?|precedentes?)\b"
    r"|\b(?P<this>deste|neste|desse|nesse|neste mesmo|deste mesmo)\s+artigo\b",
    re.I,
)
PRE_RE = re.compile(PRE + r"$", re.I)

# an alínea letter written after an inciso (", I, a"), not the article "a" that opens a phrase (", I, a União")
ALI_END = (r"(?:(?:(?<=[b-df-z])|(?<=[b-df-z][\"”]))(?=\s*[,;.)]|\s*$|\s+e\s+[\"“]?[a-z][\"”]?(?![a-zà-ÿ])|\s+(?:d[oa]s?|desta|deste|n[oa]s?)\s)"
           r"|(?=\s*[,;.)]|\s*$|\s+e\s+[\"“]?[b-z][\"”]?(?![a-zà-ÿ])))")

# subdivisions written after "art. N": ", § 5º", ", parágrafo único", ", inciso II", ", II", ", caput",
# " e seu parágrafo único", " e seus parágrafos"
POST_RE = re.compile(
    r"^\s*(?:,\s*(?:(?P<par>" + PARLIST + r"|par[áa]grafo\s+[úu]nico|caput)"
    r"(?:\s*,\s*(?:incisos?\s+)?(?P<inc2>" + ROMLIST + r")(?![a-zA-Z])" + r"(?:\s*,\s*(?:al[íi]nea\s+)?[\"“]?(?P<ali2>[a-z](?:[\"”]?\s+e\s+[\"“]?[a-z](?![a-zà-ÿ]))?)[\"”]?" + ALI_END + r")?)?"
    r"|(?:incisos?\s+)?(?P<inc>" + ROMLIST + r")(?![a-zA-Z])" + r"(?:\s*,\s*(?:al[íi]nea\s+)?[\"“]?(?P<ali>[a-z](?:[\"”]?\s+e\s+[\"“]?[a-z](?![a-zà-ÿ]))?)[\"”]?" + ALI_END + r")?)"
    r"|\s+e\s+(?P<seu>seu\s+par[áa]grafo\s+[úu]nico|seus\s+par[áa]grafos))",
    re.I,
)

# what follows a citation and makes it external
_NM = r"(?:[^;.)]|\.(?=\d))"  # a name runs to the end of the clause; a point inside a number does not end it
EXTERNAL_RE = re.compile(
    r"^[\s,]*(?:\(\s*)?(?:d[oa]s?|n[oa]s?|a[os]?|pel[oa]s?|em|daquel[ae])\s+"
    r"(?P<name>(?:mesma|referida|citada|aludida)\s+Lei" + _NM + r"{0,40}|Lei(?!\s+de\s+Introdução)\b" + _NM + r"{0,80}|"
    r"Lei\s+de\s+Introdução" + _NM + r"{0,60}|Decreto" + _NM + r"{0,80}|"
    r"Código\s+(?:de\s+Processo|Penal|Comercial|Tributário|de\s+Defesa|Brasileiro|Civil\s+anterior|Civil\s+de\s+1916)" + _NM + r"{0,60}|"
    r"Constituição" + _NM + r"{0,60}|Consolidação" + _NM + r"{0,60}|Estatuto" + _NM + r"{0,60}|Medida\s+Provisória" + _NM + r"{0,60}|"
    r"Lei\s+Complementar" + _NM + r"{0,60}|Regulamento" + _NM + r"{0,60}|Emenda\s+Constitucional" + _NM + r"{0,60}|"
    r"Ato\s+das\s+Disposi[çc][õo]es" + _NM + r"{0,60}|Regimento" + _NM + r"{0,60}|Tratado" + _NM + r"{0,60}|Conven[çc][ãa]o" + _NM + r"{0,60})",
)
INTERNAL_QUAL_RE = re.compile(r"^[\s,]*(?:d[oa]s?|n[oa]s?)\s+(?:este|deste|desta|nesta|neste|presente)\s+(?:Código|Lei|Constitui|Ato|Emenda)", re.I)


def canon_num(s, suffix=None):
    s = s.strip()
    n = int(s.replace(".", ""))
    lab = f"{n // 1000}.{n % 1000:03d}" if n >= 1000 else str(n)
    printed_without_dot = n >= 1000 and "." not in s
    return lab + ("-" + suffix if suffix else ""), printed_without_dot


NEXT_ART_RE = re.compile(r"^(?:\s*[,;]\s*(?:e\s+)?|\s+e\s+)(?P<n>\d\.\d{3}|\d{1,4})" + ORD + r"(?:\s?-\s?(?P<suf>[A-Z]{1,2})(?![a-zà-ÿ]))?(?![\d.,]\d)")


def post_paths(post):
    """The subdivisions a citation names after its article number (", § 2º, I", ", I, a", ", parágrafo único")."""
    if post.group("par"):
        ps = par_items(post.group("par"))
        if post.group("inc2"):
            lets = re.findall(r"[a-z]", post.group("ali2").replace(" e ", " ")) if post.group("ali2") else [""]
            incs = roman_items(post.group("inc2"))
            lets = lets if len(incs) == 1 else [""]
            # the incisos after a list of paragraphs are the last one's: "§ 3º, § 5º, II a VI" is § 3º and § 5º, II to VI
            ps = ps[:-1] + [(ps[-1] + "/" if ps[-1] else "") + r + ("/" + l if l else "") for r in incs for l in lets]
        return ps
    if post.group("inc"):
        incs = roman_items(post.group("inc"))
        if post.group("ali") and len(incs) == 1:
            incs = [incs[0] + "/" + l for l in re.findall(r"[a-z]", post.group("ali").replace(" e ", " "))]
        return incs
    if post.group("seu"):
        return ["", "pu"] if ("único" in post.group("seu") or "unico" in post.group("seu")) else [""]
    return [""]


def expand_numlist(txt):
    """Split a number list into items and ranges. Returns [(kind, a, b)] with kind 'one' or 'range'."""
    items = []
    toks = re.finditer(r"(?P<sep>\s+a\s+|\s+ao\s+|\s+até\s+(?:o\s+)?|,\s*(?:\d+ª parte,?\s*)?(?:e\s+|ou\s+)?|\s+e\s+|\s+ou\s+)?" + NUM, txt)
    prev = None
    pending_range = False
    for m in toks:
        sep = (m.group("sep") or "").strip()
        lab, nodot = canon_num(m.group(2), m.group(3))
        if sep in ("a", "ao") or sep.startswith("até"):
            items[-1] = ("range", items[-1][1], (lab, nodot))
        else:
            items.append(("one", (lab, nodot), None))
    return items


def roman_items(txt):
    out = []
    for m in re.finditer(r"(?P<sep>\s+a\s+|\s+ao\s+|,\s*(?:e\s+)?|\s+e\s+)?(" + ROM + r")", txt):
        sep = (m.group("sep") or "").strip()
        r = m.group(2)
        if sep in ("a", "ao") and out:
            lo = roman_to_int(out[-1])
            hi = roman_to_int(r)
            out.extend(int_to_roman(k) for k in range(lo + 1, hi + 1))
        else:
            out.append(r)
    return out


def letter_items(txt):
    out = []
    for m in re.finditer(r"(?P<sep>\s+a\s+|,\s*(?:e\s+)?|\s+e\s+)?(?<![a-zà-ÿ])([a-z])(?![a-zà-ÿ])", txt):
        sep = (m.group("sep") or "").strip()
        if sep == "a" and out:
            out.extend(chr(c) for c in range(ord(out[-1]) + 1, ord(m.group(2)) + 1))
        else:
            out.append(m.group(2))
    return out


def par_items(txt):
    """'§ 2º' -> ['p2'], '§§ 1º e 2º' -> ['p1','p2'], 'parágrafo único' -> ['pu'], 'caput' -> ['']."""
    t = txt.strip()
    if re.match(r"(?i)par[áa]grafo\s+[úu]nico", t):
        return ["pu"]
    if re.match(r"(?i)caput", t):
        return [""]
    nums = re.findall(r"(\d+)(?:\s?(?:º|°|o))?(-[A-Z])?", t)
    if re.search(r"\sa\s", t) and len(nums) == 2 and not nums[0][1] and not nums[1][1]:
        return ["p" + str(k) for k in range(int(nums[0][0]), int(nums[1][0]) + 1)]
    return ["p" + n + l for n, l in nums]


def resolve_path(art, path, implicit):
    """The path the citation names in `art`, or None. An inciso cited with no container ("incisos I e II deste
    artigo") is looked for in the caput first, then in the paragraphs, in order."""
    have = [u["path"] for u in art["units"]]
    if path in have:
        return path
    if implicit:
        segs = path.split("/")
        tail = "/".join(segs[1:]) if re.fullmatch(r"p\d+(?:-[A-Z])?|pu", segs[0]) and len(segs) > 1 else path
        last = segs[-1]
        paras = [p for p in have if re.fullmatch(r"p\d+(?:-[A-Z])?|pu", p)]
        for cand in [tail] + [p + "/" + tail for p in paras] + [last] + [p + "/" + last for p in paras]:
            if cand in have:
                return cand
    return None


def find_refs(cc):
    arts = cc["articles"]
    by_label = {a["label"]: a for a in arts}
    order = [a["label"] for a in arts]
    pos = {lab: i for i, lab in enumerate(order)}
    refs = []
    for ai, a in enumerate(arts):
        unit_paths = [u["path"] for u in a["units"]]
        for u in a["units"]:
            w = u["words"]
            if not w:
                continue
            consumed = []  # spans already read as part of an anchored citation
            last_cited = [None]  # the article most recently cited in this unit (for "seu § 1º", a bare "inciso VI")
            cited_at = []  # (position, article) of each article cited in this unit
            ext_name = {}  # (position, article) -> the other instrument it belongs to
            site = {"art": a["label"], "path": u["path"]}

            def emit(start, end, targets, form, external=None, note=""):
                refs.append({
                    "site": site, "start": start, "end": end, "words": w[start:end],
                    "context": w[max(0, start - 60): end + 60],
                    "targets": targets, "form": form, "external": external, "note": note,
                })
                consumed.append((start, end))

            # 1. anchored on an article number
            for m in ANCHOR_NUM.finditer(w):
                pre = PRE_RE.search(w[: m.start()])
                start = pre.start() if pre and pre.group(0) else m.start()
                post = POST_RE.match(w[m.end():])
                end = m.end() + (post.end() if post else 0)
                tail = w[end: end + 140]
                ext = EXTERNAL_RE.match(tail)
                internal_q = INTERNAL_QUAL_RE.match(tail)
                items = expand_numlist(m.group("nums"))
                # subdivision chain
                subs = [""]
                note = ""
                if pre and pre.group(0):
                    parts = par_items(pre.group("par")) if pre.group("par") else [""]
                    if pre.group("inc"):
                        incs = roman_items(re.sub(r"(?i)^incisos?\s+", "", pre.group("inc")))
                        parts = [(p + "/" if p else "") + r for p in parts for r in incs]
                    if pre.group("ali"):
                        lets = letter_items(re.sub(r"(?i)^al[íi]neas?\s+[\"“]?", "", pre.group("ali")).strip("\"”"))
                        parts = [p + "/" + l for p in parts for l in lets]
                    subs = parts
                if post:
                    if post.group("par"):
                        ps = post_paths(post)
                        subs = [s2 for s2 in ps] if subs == [""] else subs
                    elif post.group("inc"):
                        incs = post_paths(post)
                        subs = incs if subs == [""] else subs
                    elif post.group("seu"):
                        if "único" in post.group("seu") or "unico" in post.group("seu"):
                            subs = ["", "pu"]
                        else:
                            subs = [""]
                            note = "e seus parágrafos"
                targets = []
                post_subs = None
                if post and subs != [""] and not (pre and pre.group(0)):
                    post_subs, subs = subs, [""]
                for ii, (kind, (lab, nodot), hi) in enumerate(items):
                    if kind == "one":
                        these = post_subs if (post_subs is not None and ii == len(items) - 1) else subs
                        if post_subs is not None and ii == len(items) - 1 and post and post.group("seu"):
                            these = post_subs
                        for s in these:
                            targets.append({"art": lab, "path": s, "printedWithoutDot": nodot})
                    else:
                        lab2, nodot2 = hi
                        targets.append({"art": lab, "path": "", "printedWithoutDot": nodot, "rangeStart": True, "rangeEnd": lab2})
                        targets.append({"art": lab2, "path": "", "printedWithoutDot": nodot2, "rangeEndOf": lab})
                # a list of articles each with its own subdivisions: "arts. 37, XI, 39, § 4º, 150, II, 153, III, e 153,
                # § 2º, I" (CF art. 28, § 2º); each further article starts after a subdivision
                if post:
                    plural = m.group("kw").lower() in ("arts.", "artigos")
                    while True:
                        # more subdivisions of the same article: "art. 159, III, e § 4º", "art. 195, I, "b", e IV, e § 12"
                        sm = re.match(r"^\s*,?\s+e\s+(?=§|par[áa]grafo\s+[úu]nico|(?-i:[IVXLC]+)(?![a-zA-Zà-ÿ]))", w[end:]) or \
                            re.match(r"^\s*,\s*(?=§)", w[end:])
                        if sm:
                            p3 = POST_RE.match(", " + w[end + sm.end():])
                            if p3 and p3.end() > 2:
                                last_lab = items[-1][1] if items[-1][0] == "one" else items[-1][2]
                                targets += [{"art": last_lab[0], "path": s3, "printedWithoutDot": last_lab[1]} for s3 in post_paths(p3)]
                                end = end + sm.end() + p3.end() - 2
                                continue
                        # a list of articles each with its own subdivisions: "arts. 37, XI, 39, § 4º, 150, II, 153, III,
                        # e 153, § 2º, I" (CF art. 28, § 2º); each further article starts after a subdivision
                        xm = NEXT_ART_RE.match(w[end:])
                        if not xm or re.match(r"^\s*(?:\(|%|anos|dias|meses|por\s+cento|de\s+\d|º\s+de|ª)", w[end + xm.end(): end + xm.end() + 20]):
                            break
                        # after "art." (singular) only a number with its own subdivision is another article
                        # ("art. 100, §§ 9º, 12 e 17, e 198, § 2º")
                        if not plural and not re.match(r"^\s*,\s*(?:§|(?-i:[IVXLC]+)\b)", w[end + xm.end():]):
                            break
                        lab2, nodot2 = canon_num(xm.group("n"), xm.group("suf"))
                        p2 = POST_RE.match(w[end + xm.end():])
                        subs2 = post_paths(p2) if p2 else [""]
                        targets += [{"art": lab2, "path": s2, "printedWithoutDot": nodot2} for s2 in subs2]
                        items.append(("one", (lab2, nodot2), None))
                        end = end + xm.end() + (p2.end() if p2 else 0)
                tail = w[end: end + 140]
                ext = EXTERNAL_RE.match(tail)
                internal_q = INTERNAL_QUAL_RE.match(tail)
                if ext and not internal_q:
                    # another instrument: the targets are kept for the caller to map if it is one of the corpus, and the
                    # article is remembered for "do mesmo artigo", "seus §§" after it
                    name = ext.group("name").strip()
                    emit(start, end, [], "external", external=name)
                    refs[-1]["extTargets"] = targets
                    last = items[-1][1][0] if items[-1][0] == "one" else items[-1][2][0]
                    cited_at.append((end, last))
                    ext_name[(end, last)] = name
                    continue
                cited_at.append((end, items[-1][1][0] if items[-1][0] == "one" else items[-1][2][0]))
                emit(start, end, targets, "explicit", note=note)

            # 2. anchored on a relative article phrase
            for m in ANCHOR_REL.finditer(w):
                if any(s <= m.start() < e for s, e in consumed):
                    continue
                pre = PRE_RE.search(w[: m.start()])
                start = pre.start() if pre and pre.group(0) else m.start()
                end = m.end()
                if m.group("this"):
                    tgt_art = a["label"]
                    form = "thisArticle"
                else:
                    rel = m.group("rel").lower()
                    plural = m.group("kw").lower() == "artigos"
                    if rel.startswith(("antecedente", "anterior", "precedente")):
                        tgt_i = ai - 1
                        form = "previousArticles" if plural else "previousArticle"
                    else:
                        tgt_i = ai + 1
                        form = "nextArticles" if plural else "nextArticle"
                    tgt_art = order[tgt_i] if 0 <= tgt_i < len(order) else None
                subs = [""]
                if pre and pre.group(0):
                    parts = par_items(pre.group("par")) if pre.group("par") else [""]
                    if pre.group("inc"):
                        incs = roman_items(re.sub(r"(?i)^incisos?\s+", "", pre.group("inc")))
                        parts = [(p + "/" if p else "") + r for p in parts for r in incs]
                    if pre.group("ali"):
                        lets = letter_items(re.sub(r"(?i)^al[íi]neas?\s+[\"“]?", "", pre.group("ali")).strip("\"”"))
                        parts = [p + "/" + l for p in parts for l in lets]
                    subs = parts
                targets = [{"art": tgt_art, "path": s} for s in subs] if tgt_art else []
                if tgt_art and form in ("previousArticle", "nextArticle"):
                    cited_at.append((end, tgt_art))
                if form in ("thisArticle",) and subs == [""]:
                    # "deste artigo" alone cites its own article: not a reference to check
                    consumed.append((start, end))
                    continue
                emit(start, end, targets, form)

            # 3. subdivisions with no article: the same article
            #    "§ 2º", "inciso II", "parágrafo único", "caput", "parágrafo antecedente", "inciso antecedente"
            for m in re.finditer(
                r"(?P<ali>\bal[íi]neas?\s+[\"“]?" + LETLIST + r"[\"”]?\s+(?:d[oa]s?|n[oa]s?)\s+)?"
                r"(?P<inc>\bincisos?\s+" + ROMLIST + r"(?![a-zA-Z]))?"
                r"(?:(?(inc)\s+(?:d[oa]s?|n[oa]s?)\s+)(?P<par>" + PARLIST + r"|\bpar[áa]grafo\s+[úu]nico|\bpar[áa]grafo\s+\d+" + ORD + r"|\bcaput))?"
                r"|(?P<relp>\bpar[áa]grafos?\s+(?:antecedentes?|anteriores?|anterior|seguintes?|precedentes?))"
                r"|(?P<reli>\bincisos?\s+(?:antecedentes?|anteriores?|anterior|seguintes?|precedentes?))",
                w, re.I,
            ):
                if not m.group(0).strip():
                    continue
                if any(s <= m.start() < e or s < m.end() <= e for s, e in consumed):
                    continue
                tail = w[m.end(): m.end() + 140]
                if EXTERNAL_RE.match(tail) and not INTERNAL_QUAL_RE.match(tail):
                    emit(m.start(), m.end(), [], "external", external=EXTERNAL_RE.match(tail).group("name").strip())
                    continue
                if m.group("relp"):
                    # the citing unit's paragraph number ("p3" or "p3-A" ↦ 3; caput, an inciso or "pena" ↦ none)
                    me = u["path"].split("/")[0]
                    mm = re.fullmatch(r"p(\d+)(?:-[A-Z])?", me)
                    me_n = int(mm.group(1)) if mm else None
                    paras = [p for p in unit_paths if re.fullmatch(r"p\d+|pu", p)]
                if m.group("relp") and re.search(r"(?i)seguintes?$", m.group("relp")):
                    # "parágrafos seguintes": the paragraphs after the citing unit
                    if me == "" or me_n is None and me != "pu":
                        after = paras
                    elif me_n is not None:
                        after = [p for p in paras if p != "pu" and int(p[1:]) > me_n]
                    else:
                        after = []
                    emit(m.start(), m.end(), [{"art": a["label"], "path": after[0]}] if after else [], "nextParagraph",
                         note="" if after else "no paragraph after the citing unit")
                    continue
                if m.group("relp"):
                    tgt = ("p" + str(me_n - 1)) if me_n is not None and me_n > 1 and me == "p%d" % me_n else (
                        "p%d" % me_n if me_n is not None and me != "p%d" % me_n else None)
                    emit(m.start(), m.end(), [{"art": a["label"], "path": tgt}] if tgt else [], "previousParagraph",
                         note="" if tgt else "no paragraph before the citing unit")
                    continue
                if m.group("reli"):
                    me = u["path"]
                    container = "/".join(me.split("/")[:-1]) if "/" in me else ""
                    last = me.split("/")[-1]
                    if last and all(c in ROMAN_V for c in last) and roman_to_int(last) > 1:
                        prevr = int_to_roman(roman_to_int(last) - 1)
                        tgt = (container + "/" if container else "") + prevr
                        emit(m.start(), m.end(), [{"art": a["label"], "path": tgt}], "previousInciso")
                    else:
                        emit(m.start(), m.end(), [], "previousInciso", note="no inciso before the citing unit")
                    continue
                parts = par_items(m.group("par")) if m.group("par") else None
                incs = roman_items(re.sub(r"(?i)^incisos?\s+", "", m.group("inc"))) if m.group("inc") else None
                if parts is None and incs is None:
                    continue
                # subdivisions written after a bare one: "inciso I, "a"", "§ 2º, XII, g"
                trail_end = m.end()
                trail_ali = None
                if incs is not None and len(incs) == 1 and not m.group("ali"):
                    tm = re.match(r"^\s*,\s*(?:al[íi]nea\s+)?[\"“]?([a-z])[\"”]?" + ALI_END, w[m.end():])
                    if tm:
                        trail_ali, trail_end = tm.group(1), m.end() + tm.end()
                elif parts is not None and incs is None and len(parts) == 1:
                    tm = re.match(r"^\s*,\s*(?:inciso\s+)?((?-i:[IVXLC]+))(?![a-zA-Z])(?:\s*,\s*(?:al[íi]nea\s+)?[\"“]?([a-z])[\"”]?" + ALI_END + r")?", w[m.end():])
                    if tm:
                        incs = [tm.group(1)]
                        trail_ali, trail_end = tm.group(2), m.end() + tm.end()
                if trail_end > m.end():
                    consumed.append((m.end(), trail_end))
                if parts is None:
                    # an inciso with no container named: the citing unit's own container first
                    container = u["path"].split("/")[0] if u["path"] and not all(c in ROMAN_V for c in u["path"].split("/")[0]) else ""
                    parts = [container]
                    implicit = True
                else:
                    implicit = False
                # "seu § 1º", "§§ 9º e 21 do referido artigo", "inciso III do caput do mesmo artigo": the article cited
                # just before in this unit
                before = w[max(0, m.start() - 6): m.start()].lower()
                owner = a["label"]
                how = "sameArticle"
                same_q = re.match(r"^(?:,\s*(?-i:[IVXLC]+)(?:,\s*[\"“]?[a-z][\"”]?)?)?,?\s+(?:d[oa]|deste)\s+(?:referido|mesmo|citado|aludido|último|mencionado)\s+(?:artigo|dispositivo)\b", tail, re.I)
                owner_ext = None
                ref_q = re.search(r"\b(?:referid|mencionad|citad|aludid)[oa]s?\s+$", w[max(0, m.start() - 14): m.start()], re.I)
                if re.search(r"\bseus?\s+$", before) or same_q or ref_q:
                    prior = [(e2, lab) for e2, lab in cited_at if e2 <= m.start()]
                    if prior:
                        owner, how = prior[-1][1], "possessive"
                        owner_ext = ext_name.get(prior[-1])
                        if same_q:
                            consumed.append((m.end(), m.end() + same_q.end()))
                paths = parts
                if incs:
                    paths = [(p + "/" if p else "") + r for p in parts for r in incs]
                if m.group("ali"):
                    lets = letter_items(re.sub(r"(?i)^al[íi]neas?\s+[\"“]?", "", m.group("ali")).split(" d")[0].strip("\"” "))
                    paths = [p + "/" + l for p in paths for l in lets]
                elif trail_ali:
                    paths = [p + "/" + trail_ali for p in paths]
                tg = [dict({"art": owner, "path": p, "implicitContainer": implicit}, **({"extOwner": owner_ext} if owner_ext else {})) for p in paths]
                if how == "sameArticle":
                    # a bare subdivision the citing article lacks, printed right after a citation of another
                    # article that has it, belongs to that article ("impedimentos do art. 1.521; ... inciso VI")
                    mine = {u2["path"] for u2 in a["units"]}
                    prior = [lab for e2, lab in cited_at if e2 <= m.start()]
                    if prior and not any(resolve_path(a, t["path"], implicit) for t in tg):
                        other = by_label.get(prior[-1])
                        if other and all(resolve_path(other, t["path"], implicit) for t in tg):
                            tg = [{"art": prior[-1], "path": t["path"], "implicitContainer": implicit} for t in tg]
                            how = "contextual"
                emit(m.start(), m.end(), tg, how)
    return refs


def main():
    cc = json.loads(CC.read_text(encoding="utf-8"))
    refs = finalize(find_refs(cc), cc)
    OUT.write_text(json.dumps(refs, ensure_ascii=False, indent=1), encoding="utf-8")
    internal = [r for r in refs if r["form"] != "external"]
    print(f"citations {len(refs)}  internal {len(internal)}  external {len(refs) - len(internal)}  "
          f"targets {sum(len(r['targets']) for r in internal)}", file=sys.stderr)


def finalize(refs, cc, strict=True):
    """Resolve the incisos cited with no container to the unit that has them, and apply the corrections of the second
    reading (data/refs-overrides.json). With `strict` off (another text, such as the Code as a bill would amend it), a
    correction whose citation is not there is skipped instead of stopping the run."""
    by_label = {a["label"]: a for a in cc["articles"]}
    for r in refs:
        for t in r["targets"]:
            if t.get("implicitContainer") and t["art"] in by_label:
                got = resolve_path(by_label[t["art"]], t["path"], True)
                if got is not None and got != t["path"]:
                    t["readAs"] = t["path"]
                    t["path"] = got
    # corrections from the second reading (data/refs-overrides.json): plural relative citations ("artigos
    # antecedentes") resolved to the articles the words mean, lists the pattern cut short, and citations it missed
    ovf = ROOT / "data/refs-overrides.json"
    if ovf.exists():
        for o in json.loads(ovf.read_text(encoding="utf-8")):
            tg = [{"art": t["article"], "path": t["path"]} for t in o["targets"]]
            if o.get("add"):
                site = by_label.get(o["siteArticle"])
                w = next((u["words"] for u in site["units"] if u["path"] == o["sitePath"]), "") if site else ""
                if o["citation"] not in w:
                    if strict:
                        sys.exit(f"override citation not found: {o}")
                    continue
                at = w.find(o["citation"])
                refs.append({"site": {"art": o["siteArticle"], "path": o["sitePath"]}, "start": at, "end": at + len(o["citation"]),
                             "words": o["citation"], "context": w[max(0, at - 60): at + len(o["citation"]) + 60],
                             "targets": tg, "form": o["form"], "external": None, "note": o["note"], "readBy": o["source"]})
                continue
            hit = [r for r in refs if r["site"] == {"art": o["siteArticle"], "path": o["sitePath"]} and r["words"] == o["citation"]]
            if len(hit) != 1:
                if strict:
                    sys.exit(f"override does not match exactly one citation: {o}")
                continue
            hit[0]["targets"] = tg
            hit[0]["readBy"] = o["source"]
            hit[0]["note"] = o["note"]
    return refs


if __name__ == "__main__":
    main()
