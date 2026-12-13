#!/usr/bin/env python3
"""Parse the official compiled Civil Code (Planalto HTML) into structural JSON.

Input:  data/source/l10406compilada.htm  (Lei nº 10.406/2002, texto compilado,
        www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm, cp1252)
Output: data/cc.json

What is read, per article:
  - label as printed ("1.829", "980-A"), its number and letter suffix
  - the heading context (Parte, Livro, Título, Subtítulo, Capítulo, Seção, Subseção)
  - every unit below it: caput (path ""), incisos ("I"), alíneas ("I/a"),
    itens ("I/a/1"), parágrafo único ("pu") and numbered paragraphs ("p1")
    with their incisos ("p1/I", "pu/II")
  - each unit's words (annotations removed), its annotations as printed
    ("Redação dada pela Lei nº 13.146, de 2015", "Revogado", "VETADO", ...),
    its status (inForce / revoked / vetoed), and its printed designation
    (to check the drafting rules of LC 95/1998 art. 10).

Standard library only. Nothing here is a proof: the parser's output is data
that the Lean files state and the kernel checks. Where the parser could be
wrong, the faults quote the words so a reader can check them by hand.
"""
import hashlib
import json
import re
import unicodedata
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/corpus.json"
P = "https://www.planalto.gov.br/ccivil_03/"
# The corpus: the Criminal Code, and the special laws on white-collar, financial and money-laundering crime, as
# compiled by the Presidency (Planalto). `only` keeps an excerpt: the articles a law contributes to this corpus.
INSTRUMENTS = [
    {"id": "CP", "title": "Decreto-Lei nº 2.848, de 7 de dezembro de 1940 (Código Penal)", "file": "cp.htm",
     "url": P + "decreto-lei/del2848compilado.htm", "role": "code"},
    {"id": "L7492", "title": "Lei nº 7.492, de 16 de junho de 1986 (crimes contra o sistema financeiro nacional)", "file": "l7492.htm",
     "url": P + "leis/l7492.htm", "role": "whiteCollar"},
    {"id": "L9613", "title": "Lei nº 9.613, de 3 de março de 1998 (lavagem de dinheiro)", "file": "l9613.htm",
     "url": P + "leis/l9613compilado.htm", "role": "whiteCollar"},
    {"id": "L8137", "title": "Lei nº 8.137, de 27 de dezembro de 1990 (crimes contra a ordem tributária, econômica e as relações de consumo)",
     "file": "l8137.htm", "url": P + "leis/l8137.htm", "role": "whiteCollar"},
    {"id": "L6385", "title": "Lei nº 6.385, de 7 de dezembro de 1976, arts. 27-C a 27-F (crimes contra o mercado de capitais)",
     "file": "l6385.htm", "url": P + "leis/l6385compilada.htm", "role": "whiteCollar", "only": ["27-C", "27-D", "27-E", "27-F"]},
    {"id": "L12850", "title": "Lei nº 12.850, de 2 de agosto de 2013 (organizações criminosas)", "file": "l12850.htm",
     "url": P + "_ato2011-2014/2013/lei/l12850.htm", "role": "whiteCollar"},
    {"id": "L8176", "title": "Lei nº 8.176, de 8 de fevereiro de 1991 (crimes contra a ordem econômica)", "file": "l8176.htm",
     "url": P + "leis/l8176.htm", "role": "whiteCollar"},
    {"id": "L1521", "title": "Lei nº 1.521, de 26 de dezembro de 1951 (crimes contra a economia popular)", "file": "l1521.htm",
     "url": P + "leis/l1521.htm", "role": "whiteCollar"},
    {"id": "L4729", "title": "Lei nº 4.729, de 14 de julho de 1965 (crime de sonegação fiscal)", "file": "l4729.htm",
     "url": P + "leis/1950-1969/l4729.htm", "role": "whiteCollar"},
    {"id": "L12846", "title": "Lei nº 12.846, de 1º de agosto de 2013 (Lei Anticorrupção: responsabilidade administrativa e civil de pessoas jurídicas)",
     "file": "l12846.htm", "url": P + "_ato2011-2014/2013/lei/l12846.htm", "role": "related"},
    {"id": "L9099", "title": "Lei nº 9.099, de 26 de setembro de 1995, arts. 61 e 89 (infração de menor potencial ofensivo; suspensão condicional do processo)",
     "file": "l9099.htm", "url": P + "leis/l9099.htm", "role": "excerpt", "only": ["61", "89"]},
    {"id": "CPP", "title": "Decreto-Lei nº 3.689, de 3 de outubro de 1941 (Código de Processo Penal), arts. 28-A (acordo de não persecução penal) e 313 (prisão preventiva)",
     "file": "cpp.htm", "url": P + "decreto-lei/del3689compilado.htm", "role": "excerpt", "only": ["28-A", "313"]},
]

BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "table", "tr", "td", "li", "blockquote"}
A_OPEN, A_CLOSE = "⟦", "⟧"  # ⟦ ⟧ mark text inside <a>
S_OPEN, S_CLOSE = "⟪", "⟫"  # ⟪ ⟫ mark text inside <strike>


class Lines(HTMLParser):
    """One line per block element; <a> and <strike> text is marked."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lines, self.cur = [], []
        self.skip = 0  # inside <script>/<style>
        self.depth = 0  # open <strike> elements: a line break inside one closes the mark and reopens it on the next line

    def flush(self):
        t = unicodedata.normalize("NFC", re.sub(r"\s+", " ", "".join(self.cur) + (S_CLOSE if self.depth else "")).strip())
        if t:
            self.lines.append(t)
        self.cur = [S_OPEN] if self.depth else []

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK:
            self.flush()
        elif tag == "a":
            self.cur.append(A_OPEN)
        elif tag in ("strike", "s"):
            self.depth += 1
            self.cur.append(S_OPEN)
        elif tag in ("script", "style"):
            self.skip += 1
        elif tag == "br":
            # these pages break units with <br> inside one paragraph (CP arts. 187-196, Lei 1.521 art. 9)
            self.flush()

    def handle_endtag(self, tag):
        if tag in BLOCK:
            self.flush()
        elif tag == "a":
            self.cur.append(A_CLOSE)
        elif tag in ("strike", "s"):
            self.depth = max(0, self.depth - 1)
            self.cur.append(S_CLOSE)
        elif tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, d):
        if not self.skip:
            self.cur.append(d)


def clean_markers(line):
    """Drop empty anchors and empty struck spans (layout debris)."""
    prev = None
    while prev != line:
        prev = line
        line = re.sub(A_OPEN + r"\s*" + A_CLOSE, " ", line)
        line = re.sub(S_OPEN + r"\s*" + S_CLOSE, " ", line)
    return re.sub(r"\s+", " ", line).strip()


NOTE_RE = re.compile(A_OPEN + r"([^" + A_CLOSE + r"]*)" + A_CLOSE)
NOTE_WORDS = re.compile(r"^(Reda[çc][ãa]o|Inclu[íi]d|Revogad|Revigorad|Renumerad|VETAD|Vetad|Vide|Vig[êe]ncia|"
                        r"Produ[çc][ãa]o de efeito|Regulamento|Mensagem de veto)", re.I)


def split_notes(line):
    """Split a line into its words and its annotations.

    An annotation is the text of a link, as Planalto prints amendment notes:
    "(Redação dada pela Lei nº 13.146, de 2015)", "(Vigência)", "(Revogado)".
    Link text that is not parenthesised is kept as words (it is part of the
    sentence), with the link markers removed. Parenthesised notes that are not
    links but have the same form ("(VETADO)", "(Revogado)") are also notes.
    """
    notes = []

    def take(m):
        inner = re.sub(r"\s+", " ", m.group(1)).strip()
        # the compiler's punctuation after a note sits inside the link: "(Redação dada pela Lei ...)."
        core = inner.rstrip(" .;,")
        if core.startswith("(") and core.endswith(")"):
            parts = [p.strip() for p in re.findall(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)", core)]
            # a parenthesised link is a note only when it reads as one; otherwise it is the law's own words, such
            # as the citation "(Lei nº 3.071, de 1º de janeiro de 1916)" in art. 2.041, linked to that law
            if parts and all(NOTE_WORDS.match(p) for p in parts):
                notes.extend(parts)
                return " "
            return " " + inner + " "
        if NOTE_WORDS.match(inner):
            # a note whose opening parenthesis is printed outside the link: "( ⟦Revogado);⟧"
            notes.append(inner.rstrip(" ();,."))
            return ")" if inner.rstrip(" ;,.").endswith(")") else " "
        return " " + inner + " "

    # a parenthesis doubled around an editorial note belongs to the note: "atividade; (⟦(Incluído pela Lei ...)⟧" and
    # "dano: ⟦(Incluído pela Lei ...)⟧)" (CP arts. 273, § 1º-B, IV, 313-A and 359-G)
    line = re.sub(r"\(\s*(?=" + A_OPEN + r"\s*\()", "", line)
    line = re.sub(r"(" + A_OPEN + r"\s*\([^" + A_CLOSE + r"]*\)\s*" + A_CLOSE + r")\s*\)", r"\1", line)
    words = NOTE_RE.sub(take, line)
    words = words.replace(S_OPEN, " ").replace(S_CLOSE, " ")
    # bare parenthesised status notes printed without a link
    for pat in (r"\(\s*(VETADO|Vetado|vetado)\s*\)", r"\(\s*([Rr]evogad[oa][^()]*?)\s*\)",
                r"\(\s*((?:Reda[çc][ãa]o dada|Inclu[íi]d[oa]|Vide|Vig[êe]ncia|Produ[çc][ãa]o de efeito|Renumerad[oa])[^()]*?)\s*\)",
                r"\(\s*((?:Par[áa]grafo|Artigo|Inciso|Al[íi]nea)\s+[^()]{0,30}?(?:renumerad|inclu[íi]d|acrescentad|alterad)[^()]*?)\s*\)"):
        for m in re.finditer(pat, words):
            notes.append(m.group(1).strip())
        words = re.sub(pat, " ", words)
    words = re.sub(r"\(\s*\)", " ", words)  # the parentheses of a note split around its link
    words = re.sub(r"\s+", " ", words).strip()
    words = re.sub(r"\s+([;.,:])", r"\1", words)
    words = re.sub(r"\.(\s*\.)+", ".", words)  # a point left on each side of a removed note
    return words, notes


ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman_to_int(s):
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMAN[ch]
        total = total - v if v < prev else total + v
        prev = max(prev, v)
    return total


HEAD_RE = re.compile(
    r"^(P A R T E G E R A L|PARTE GERAL|P A R T E E S P E C I A L|PARTE ESPECIAL|LIVRO COMPLEMENTAR|LIVRO [IVX]+|"
    r"SUBT[ÍI]TULO (?:[IVX]+|[ÚU]NICO)|T[ÍI]TULO (?:[IVX]+(?:-[A-Z])?|[ÚU]NICO)|CAP[ÍI]TULO (?:[IVX]+(?:-[A-Z])?|[ÚU]NICO)|"
    r"Se[çc][ãa]o (?:[IVX]+(?:-[A-Z])?|[ÚU]nica)|SE[ÇC][ÃA]O (?:[IVX]+(?:-[A-Z])?|[ÚU]NICA)|"
    r"Subse[çc][ãa]o (?:[IVX]+(?:-[A-Z])?|[ÚU]nica)|SUBSE[ÇC][ÃA]O (?:[IVX]+(?:-[A-Z])?|[ÚU]NICA))(?![\wÀ-ÿ])\s*(.*)$"
)
LEVELS = ["parte", "livro", "titulo", "subtitulo", "capitulo", "secao", "subsecao"]

ART_RE = re.compile(
    r"^Art(\.?)\s*(\d\.\d{3}|\d{4}|\d{1,3})(?!\d)(?:\s*(?:º|°|o)(?=[\s.\-–]|$))?"
    r"(?:\s?-([A-Z]{1,2}(?:-[A-Z])?)(?![a-zà-ÿ])|([A-Z])(?=\.))?\s*(\.)?\s*(.*)$"
)
PENA_RE = re.compile(r"^Penas?\s*[-–—:]\s*(.*)$", re.I)
END_RE = re.compile(r"^(Brasília|Rio de Janeiro),\s*(em\s+)?\d")
INC_RE = re.compile(r"^([IVXLC]+(?:-[A-Z])?)\s*([-–—]|\))\s*(.*)$")
PU_RE = re.compile(r"^Par[áa]grafo\s+[úu]nico\s*[.:\-–]?\s*(.*)$", re.I)
PAR_RE = re.compile(r"^§\s*(\d+)\s*(º|°|o(?=[\s.\-–]|$)|\.)?(?:\s?[-–]([A-Z]{1,2})(?![a-zà-ÿ]))?\s*(\.)?\s*(.*)$")
ALI_RE = re.compile(r"^([a-z])\)\s*(.*)$")
ITEM_RE = re.compile(r"^(\d+)\s*[\.\)]\s*(.*)$")


def level_of(head):
    h = head.upper().replace("Í", "I").replace("Ç", "C").replace("Ã", "A")
    if h.startswith("P A R T E") or h.startswith("PARTE"):
        return "parte"
    if h.startswith("LIVRO"):
        return "livro"
    if h.startswith("SUBTITULO"):
        return "subtitulo"
    if h.startswith("TITULO"):
        return "titulo"
    if h.startswith("CAPITULO"):
        return "capitulo"
    if h.startswith("SUBSECAO"):
        return "subsecao"
    if h.startswith("SECAO"):
        return "secao"
    raise ValueError(head)


def status_of(notes, words):
    joined = " | ".join(notes)
    w = words.strip(" .;:-–")
    if re.search(r"\bRevogad[oa]s?\b", joined, re.I) and len(w) <= 3:
        return "revoked"
    if re.search(r"\bVETAD[OA]\b|\bVetad[oa]\b", joined) and len(w) <= 3:
        return "vetoed"
    return "inForce"


def decode(raw):
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("cp1252")


def strip_dash(rest):
    return re.sub(r"^[-–—]\s*", "", rest.strip())


def struck(line):
    """A line with struck text (⟪...⟫), as the compilation prints wording that is no longer law.

    The struck words are dropped. A line that is all struck is either a revoked unit, when a note says so (its
    designation is kept and its words dropped: "Art. 5° (Revogado pela Lei nº 12.529, de 2011)"), or a superseded
    wording printed before the one in force, dropped whole (None).
    """
    if S_OPEN not in line:
        return line
    kept = re.sub(S_OPEN + r"[^" + S_CLOSE + r"]*" + S_CLOSE, " ", line).replace(S_OPEN, " ").replace(S_CLOSE, " ")
    w, notes = split_notes(kept)
    if len(re.sub(r"[\s.;:,()\-–—]", "", w)) > 2:
        return kept  # words outside the struck span remain: they are the text in force
    inner = re.sub(r"[" + S_OPEN + S_CLOSE + r"]", " ", line)
    iw, _ = split_notes(inner)
    iw = re.sub(r"^A\s+rt", "Art", iw)  # a strike that opens after the first letter: "A⟪rt 9º"
    if any(re.search(r"Revogad|VETAD|Vetad", n) for n in notes):
        m = re.match(r"^(Art\.?\s*\d[\d.]*\s*(?:º|°|o)?(?:-[A-Z]+)?\.?|§\s*\d+\s*(?:º|°|o)?\.?|Par[áa]grafo [úu]nico\.?|"
                     r"[IVXLC]+\s*[-–—]|[a-z]\)|Penas?\s*[-–—:])", iw)
        if m:
            return m.group(1) + " " + " ".join(A_OPEN + "(" + n + ")" + A_CLOSE for n in notes)
        return None
    if not any(re.search(r"Vig[êe]ncia encerrada", n) for n in notes):
        # an article struck with no note: revoked, unless the compilation prints it again in force further on (then
        # the struck text was a superseded wording, and the reprint replaces it)
        m = re.match(r"^(Art\.?\s*\d[\d.]*\s*(?:º|°|o)?(?:-[A-Z]+)?\.?)", iw)
        if m:
            return m.group(1) + " " + A_OPEN + "(Revogado: texto tachado na compilação, sem nota)" + A_CLOSE
    return None


def is_next_article(art, line):
    """The line opens the article that follows `art` in this law (not one the law quotes)."""
    am = ART_RE.match(line)
    if not am or not re.match(r"^Art\.?\s*\d", line) or art is None:
        return False
    n = int(am.group(2).replace(".", ""))
    return n == art["num"] + 1 or (n == art["num"] and bool(am.group(3) or am.group(4)))


def drop_last(art):
    """Drop the last unit read: its wording lapsed."""
    art["units"].pop()


def parse_instrument(spec):
    raw = (ROOT / "data/source" / spec["file"]).read_bytes()
    p = Lines()
    # composed accents throughout (two units of the Code are printed with combining marks)
    p.feed(unicodedata.normalize("NFC", decode(raw)))
    p.flush()
    lines = [clean_markers(l) for l in p.lines]
    # the body runs from the first heading or article to the signature line ("Brasília, ..." / "Rio de Janeiro, ...")
    start = next(i for i, l in enumerate(lines) if HEAD_RE.match(split_notes(l)[0]) or re.match(r"^Art\.?\s*1\s*[º°o]?", split_notes(l)[0]))
    end = next((i for i, l in enumerate(lines) if i > start and END_RE.match(split_notes(l)[0])), len(lines))
    body = lines[start:end]

    ctx = {k: None for k in LEVELS}
    articles, anomalies = [], []
    art = None
    last_container, last_inciso, last_alinea = None, None, None
    pending_head, rubric = None, None

    def add_unit(path, kind, printed, words, notes, raw_line):
        nonlocal rubric
        prior = next((k for k, u in enumerate(art["units"]) if u["path"] == path), None)
        if prior is not None and kind != "pena":
            # printed again: an earlier wording (struck in the official page or not) and then the wording in force
            # (Lei 12.850, art. 1º, § 2º, II; art. 5º, VI); the later printing is the law
            anomalies.append({"kind": "reprinted", "article": art["label"], "path": path, "line": raw_line})
            old = art["units"].pop(prior)
            rubric = rubric or old.get("rubric")
        if any(u["path"] == path for u in art["units"]) and kind == "pena":
            k = 2
            while any(u["path"] == f"{path}{k}" for u in art["units"]):
                k += 1
            path = f"{path}{k}"
        art["units"].append({"path": path, "kind": kind, "printed": printed, "words": words, "notes": notes,
                             "status": status_of(notes, words), "rubric": rubric, "line": raw_line})
        rubric = None

    quoting = False

    def opens_article(k):
        for nxt in body[k + 1:k + 3]:
            w, _ = split_notes(nxt)
            if w:
                return bool(re.match(r"^Art\.?\s*\d", w))
        return False

    def next_inciso(container):
        """The inciso that would come next in this container: I, or the one after the last."""
        prefix = (container + "/") if container else ""
        rs = [u["path"][len(prefix):] for u in art["units"] if u["kind"] == "inciso" and u["path"].startswith(prefix)
              and "/" not in u["path"][len(prefix):]]
        return (roman_to_int(rs[-1]) + 1) if rs else 1

    for li, raw_line in enumerate(body):
        raw_line = struck(raw_line)
        if raw_line is None:
            continue
        words, notes = split_notes(raw_line)
        line = words
        if not line and not notes:
            continue
        if any(re.search(r"Vig[êe]ncia encerrada", n, re.I) for n in notes):
            # the wording of a provisional measure that lapsed (MP 703/2015 in Lei 12.846): not law
            if art and art["units"] and not line:
                drop_last(art)
            continue
        # text another law's article quotes, as an amendment it makes ("Art. 288. ..."), belongs to the unit
        # that quotes it, until the closing quotation mark
        if quoting and is_next_article(art, line):
            quoting = False  # this law's next article ends a quotation whose closing mark was struck
        if art is not None and (quoting or re.match(r'^[“"]', line)):
            u = art["units"][-1]
            u["words"] = (u["words"] + " " + words).strip()
            u["notes"] += notes
            quoting = not re.search(r'[”"]\s*(\(NR\))?\s*[.;]?\s*$', line) or (re.match(r'^[“"]', line) and len(re.findall(r'[“”"]', line)) < 2 and quoting)
            continue
        if not line and pending_head and ctx[pending_head] is not None:
            ctx[pending_head]["notes"] += notes
            continue
        m = HEAD_RE.match(line)
        if m and not ART_RE.match(line):
            lvl = level_of(m.group(1))
            ctx[lvl] = {"head": re.sub(r"\s+", " ", m.group(1)), "title": m.group(2).strip(), "notes": notes}
            for k in LEVELS[LEVELS.index(lvl) + 1:]:
                ctx[k] = None
            pending_head = lvl if not m.group(2).strip() else None
            continue
        am = ART_RE.match(line)
        if am and re.match(r"^Art\.?\s*\d", line):
            dot_after_art, num, suffix, suffix2, dot, rest = am.groups()
            suffix = suffix or suffix2
            n = int(num.replace(".", ""))
            canon = f"{n // 1000}.{n % 1000:03d}" if n >= 1000 else str(n)
            label = canon + ("-" + suffix if suffix else "")
            rest = strip_dash(rest)
            art = {"label": label, "printedLabel": num + ("-" + suffix if suffix else ""), "num": n, "suffix": suffix or "",
                   "printedHead": line[: len(line) - len(am.group(6))].strip().rstrip(" -–—").strip(),
                   "ordinal": bool(re.match(r"^Art\.?\s*\d+\s*(º|°|o)(\s|\.|-|$)", line)), "artDot": bool(dot_after_art),
                   "ctx": [dict(ctx[k], level=k) for k in LEVELS if ctx[k]], "units": []}
            prior = next((k for k, a in enumerate(articles) if a["label"] == label), None)
            if prior is not None:
                # printed again: the compilation prints a lapsed wording and then the text in force (Lei 12.846,
                # arts. 15, 17, 18 and 30, under MP 703/2015); the later printing is the law
                anomalies.append({"kind": "reprinted", "article": label, "line": raw_line})
                articles.pop(prior)
            articles.append(art)
            add_unit("", "caput", art["printedHead"], rest, notes, raw_line)
            last_container, last_inciso, last_alinea = "", None, None
            pending_head = None
            continue
        if pending_head and ctx[pending_head] is not None and not (INC_RE.match(line) or PU_RE.match(line) or PAR_RE.match(line) or PENA_RE.match(line)):
            ctx[pending_head]["title"] = (ctx[pending_head]["title"] + " " + line).strip()
            ctx[pending_head]["notes"] += notes
            pending_head = None
            continue
        if art is None:
            # a heading-like line before the first article: a rubric of the first article
            rubric = line
            continue
        pm, qm, im, lm, tm, nm = PU_RE.match(line), PAR_RE.match(line), INC_RE.match(line), ALI_RE.match(line), ITEM_RE.match(line), PENA_RE.match(line)
        if nm:
            path = (last_container + "/" if last_container else "") + "pena"
            add_unit(path, "pena", "Pena", nm.group(1).strip(), notes, raw_line)
            continue
        if pm:
            add_unit("pu", "paragrafoUnico", "Parágrafo único", strip_dash(pm.group(1)), notes, raw_line)
            last_container, last_inciso, last_alinea = "pu", None, None
            continue
        if qm:
            n, mark, letter, dot2, rest = qm.groups()
            n = n + ("-" + letter if letter else "")
            add_unit("p" + n, "paragrafo", line[: len(line) - len(rest)].strip(), strip_dash(rest), notes, raw_line)
            last_container, last_inciso, last_alinea = "p" + n, None, None
            continue
        dm = re.match(r"^([IVXLC]+)\s+([a-zà-ÿ].*)$", line)
        if not im and dm and all(c in ROMAN for c in dm.group(1)) and roman_to_int(dm.group(1)) == next_inciso(last_container) > 1:
            # an inciso printed without its dash ("III perda ou inutilização do membro", CP art. 129, § 2º)
            r = dm.group(1)
            path = (last_container + "/" if last_container else "") + r
            add_unit(path, "inciso", r, dm.group(2).strip(), notes, raw_line)
            last_inciso, last_alinea = path, None
            continue
        if im and all(c in ROMAN for c in im.group(1).split("-")[0]):
            r = im.group(1)
            path = (last_container + "/" if last_container else "") + r
            add_unit(path, "inciso", r + " " + im.group(2), im.group(3).strip(), notes, raw_line)
            last_inciso, last_alinea = path, None
            continue
        if lm and (last_inciso is not None or art["units"]):
            # alíneas sit under an inciso, or directly under a paragraph or the caput (CP art. 7, § 2º)
            path = (last_inciso if last_inciso is not None else last_container) + "/" + lm.group(1)
            path = path.lstrip("/")
            add_unit(path, "alinea", lm.group(1) + ")", lm.group(2).strip(), notes, raw_line)
            last_alinea = path
            continue
        if tm and last_alinea is not None:
            add_unit(last_alinea + "/" + tm.group(1), "item", tm.group(1) + ".", tm.group(2).strip(), notes, raw_line)
            continue
        # a short line with no closing punctuation is a marginal heading (rubrica: "Homicídio simples") of the next
        # unit; anything else continues the unit before
        if (len(line) < 140 and not re.search(r"[.;:]$", line) and not line[:1].islower()) or \
                (len(line) < 200 and not line[:1].islower() and opens_article(li)):
            rubric = (line + (" " + "; ".join(notes) if notes else "")).strip() if False else line
            continue
        u = art["units"][-1]
        anomalies.append({"kind": "continuation", "article": art["label"], "path": u["path"], "line": raw_line})
        u["words"] = (u["words"] + " " + words).strip()
        u["notes"] += notes
        u["status"] = status_of(u["notes"], u["words"])

    for a in articles:
        # a penalty printed after a single inciso is that inciso's own (CP art. 197: "I - ...: Pena - ...; II - ...:
        # Pena - ..."); after a run of incisos it is the container's (CP art. 121, § 2º)
        U = a["units"]
        for i, u in enumerate(U):
            if u["kind"] == "pena" and i > 0 and U[i - 1]["kind"] == "inciso" and (i < 2 or U[i - 2]["kind"] not in ("inciso", "alinea", "item")):
                u["path"] = U[i - 1]["path"] + "/pena"
        by_path = {u["path"]: u for u in a["units"]}
        cap = by_path[""]
        others = [u for u in a["units"] if u["path"]]
        a["status"] = cap["status"] if cap["status"] != "inForce" and all(u["status"] != "inForce" for u in others) else "inForce"
        for u in a["units"]:
            parts = u["path"].split("/") if u["path"] else []
            for k in range(1, len(parts)):
                parent = by_path.get("/".join(parts[:k]))
                if parent and parent["status"] != "inForce" and u["status"] == "inForce":
                    u["status"], u["inherited"] = parent["status"], True
            if a["status"] != "inForce" and u["status"] == "inForce":
                u["status"], u["inherited"] = a["status"], True
    if spec.get("only"):
        articles = [a for a in articles if a["label"] in spec["only"]]
    return {"id": spec["id"], "title": spec["title"], "role": spec["role"], "excerpt": bool(spec.get("only")),
            "source": {"url": spec["url"], "file": "data/source/" + spec["file"], "sha256": hashlib.sha256(raw).hexdigest()},
            "articles": articles, "anomalies": anomalies}


def main():
    out = {"instruments": [parse_instrument(s) for s in INSTRUMENTS]}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for ins in out["instruments"]:
        a = ins["articles"]
        print(f"{ins['id']:7} articles {len(a):4}  units {sum(len(x['units']) for x in a):5}  anomalies {len(ins['anomalies'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
