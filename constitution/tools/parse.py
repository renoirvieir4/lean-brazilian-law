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
def ec_list():
    """Every constitutional amendment (EC 1/1992 to EC 142/2026) and revision amendment (ECR 1 to 6/1994)."""
    out = []
    for k in range(1, 143):
        out.append({"id": f"EC{k}", "file": f"ec/emc{k}.htm", "url": P + f"constituicao/Emendas/Emc/emc{k:02d}.htm" if k < 10 else
                    P + f"constituicao/Emendas/Emc/emc{k}.htm", "role": "amendment", "dir": "source2"})
    for k in range(1, 7):
        out.append({"id": f"ECR{k}", "file": f"ec/ecr{k}.htm", "url": P + f"constituicao/Emendas/ECR/ecr{k}.htm", "role": "revision", "dir": "source2"})
    return out


INSTRUMENTS = [
    {"id": "CF", "title": "Constituição da República Federativa do Brasil de 1988", "file": "constituicao.htm",
     "url": P + "constituicao/constituicao.htm", "role": "constitution", "from": r"^T[ÍI]TULO I$", "to": r"^Brasília, 5 de outubro de 1988"},
    {"id": "ADCT", "title": "Ato das Disposições Constitucionais Transitórias", "file": "constituicao.htm",
     "url": P + "constituicao/constituicao.htm", "role": "transitional", "from": r"^ATO DAS DISPOSI", "to": r"^Brasília, 5 de outubro de 1988"},
] + ec_list()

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
        elif tag == "strong" and "margin" in (dict(attrs).get("style") or ""):
            self.cur.append(" ")  # the DOU's bold style sets the word apart by its margins ("o<strong>caput</strong>deste")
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
        elif tag == "strong":
            self.cur.append(" ")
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
NOTE_WORDS = re.compile(r"^(Reda[çc][ãa]o|Inclu[íi]d|Revogad|Revigorad|Renumerad|Numerad|Transformad|VETAD|Vetad|Vide|Vig[êe]ncia|"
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
        raw_inner = re.sub(r"\s+", " ", m.group(1))
        inner = raw_inner.strip()
        # the compiler's punctuation after a note sits inside the link: "(Redação dada pela Lei ...)."
        core = inner.rstrip(" .;,")
        if core.startswith("(") and core.endswith(")"):
            parts = [p.strip() for p in re.findall(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)", core)]
            # a parenthesised link is a note only when it reads as one; otherwise it is the law's own words, such
            # as the citation "(Lei nº 3.071, de 1º de janeiro de 1916)" in art. 2.041, linked to that law
            if parts and all(NOTE_WORDS.match(p) for p in parts):
                notes.extend(parts)
                return " "
            return raw_inner  # the law's own words, as the page renders them (a link may end inside a word)
        if NOTE_WORDS.match(inner):
            # a note whose opening parenthesis is printed outside the link: "( ⟦Revogado);⟧"
            notes.append(inner.rstrip(" ();,."))
            return ")" if inner.rstrip(" ;,.").endswith(")") else " "
        return raw_inner  # "Constituição Federa</a>l" renders "Constituição Federal"

    # a parenthesis doubled around an editorial note belongs to the note: "atividade; (⟦(Incluído pela Lei ...)⟧" and
    # "dano: ⟦(Incluído pela Lei ...)⟧)" (CP arts. 273, § 1º-B, IV, 313-A and 359-G)
    line = re.sub(r"\(\s*(?=" + A_OPEN + r"\s*\()", "", line)
    line = re.sub(r"(" + A_OPEN + r"\s*\([^" + A_CLOSE + r"]*\)\s*" + A_CLOSE + r")\s*\)", r"\1", line)
    words = NOTE_RE.sub(take, line)
    # a link the page opens and never closes (nested anchors in the amendments' pages) leaves its mark: drop it
    words = words.replace(A_OPEN, "").replace(A_CLOSE, "")
    words = words.replace(S_OPEN, " ").replace(S_CLOSE, " ")
    # bare parenthesised status notes printed without a link
    for pat in (r"\(\s*(VETADO|Vetado|vetado)\s*\)", r"\(\s*([Rr]evogad[oa][^()]*?)\s*\)",
                r"\(\s*((?:Reda[çc][ãa]o dada|Inclu[íi]d[oa]|Vide|Vig[êe]ncia|Produ[çc][ãa]o de efeito|Renumerad[oa]|Numerad[oa]|Transformad[oa])[^()]*?)\s*\)",
                r"\(\s*((?:Par[áa]grafo|Artigo|Inciso|Al[íi]nea)\s+[^()]{0,30}?(?:renumerad|inclu[íi]d|acrescentad|alterad)[^()]*?)\s*\)"):
        for m in re.finditer(pat, words):
            notes.append(m.group(1).strip())
        words = re.sub(pat, " ", words)
    words = re.sub(r"\(\s*\)", " ", words)  # the parentheses of a note split around its link
    words = re.sub(r"\s+", " ", words).strip()
    words = re.sub(r"\s+([;.,:])", r"\1", words)
    words = re.sub(r"\.(\s*\.)+", ".", words)  # a point left on each side of a removed note
    words = re.sub(r",(\s*,)+", ",", words)  # a comma left on each side of struck words (art. 100, § 11: ADI 7.064)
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
END_RE = re.compile(r"^(?:(Brasília|Rio de Janeiro),\s*(em\s+)?\d|(?i:Mesa\s+da\s+C[âa]mara|Mesa\s+do\s+Senado|C[âa]mara\s+dos\s+Deputados\s*$|Senado\s+Federal\s*$))")
# the dash after the numeral is not the hyphen of a lettered inciso printed without its dash ("V-A as causas ...",
# art. 109; "I-A o Conselho Nacional de Justiça", art. 92)
INC_RE = re.compile(r"^([IVXLC]+(?:-[A-Z](?![a-zà-ÿ]))?)\s*([-–—](?![A-Z]\s+[a-zà-ÿ])|\))\s*(.*)$")
PU_RE = re.compile(r"^Par[áa]grafo\s+[úu]nico\s*[.:\-–]?\s*(.*)$", re.I)
PAR_RE = re.compile(r"^§\s*(\d+)\s*(º|°|o(?=[\s.\-–]|$)|\.)?(?:\s?[-–]([A-Z]{1,2})(?![a-zà-ÿ]))?\s*(\.)?\s*(.*)$")
ALI_RE = re.compile(r"^([a-z])\s?\)\s*(.*)$")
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
    if re.fullmatch(r"(?i)\(?\s*revogad[oa]s?\s*\)?", w):
        return "revoked"  # an amendment that writes "revogada" as the unit's words (EC 131/2023, art. 12, § 4º, II, a and b)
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


AMEND_RE = re.compile(r"(passa(m)? a vigorar|[ée] dada nova reda|passa(m)? a ter a seguinte reda|fica(m)? acrescid|acrescid[oa]s? |acrescentad|"
                      r"acrescente-se|acrescentem-se|com a seguinte reda|com as seguintes reda|dá-se (nova )?reda|renumerad|"
                      r"insere-se|inclua-se|ficam inseridos|^Inclui |fica substituída a expressão)", re.I)
REVOKE_RE = re.compile(r"^(Revoga|Ficam revogad|Fica revogad|São revogad|É revogad)", re.I)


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
    raw = (ROOT / "data" / spec.get("dir", "source") / spec["file"]).read_bytes()
    p = Lines()
    # composed accents throughout (some units are printed with combining marks)
    p.feed(unicodedata.normalize("NFC", decode(raw)))
    p.flush()
    lines = []
    for l in (clean_markers(l) for l in p.lines):
        # two paragraphs printed in one line ("... a que se refere o caput. § 2º O valor ...", EC 103, art. 21)
        lines.extend(x for x in re.split(r"(?<=[.;:])\s+(?=§\s*\d+º?\s+[A-ZÀ-Ú])", l) if x) if re.match(r"^(§|Art\.|[IVXLC]+\s*[-–])", l) else lines.append(l)
    W = [split_notes(l)[0] for l in lines]
    if spec.get("from"):
        # the Constitution and the ADCT share one page: each runs from its own first line to the signature after it
        start = next(i for i, w in enumerate(W) if re.match(spec["from"], w))
        end = next(i for i, w in enumerate(W) if i > start and re.match(spec["to"], w))
    else:
        # an amendment: from its first article to the signature line ("Brasília, ...")
        start = next(i for i, w in enumerate(W) if re.match(r"^(Art\.?\s*1\s*\.?[º°o]?|Artigo [úu]nico)", w))
        end = next((i for i, w in enumerate(W) if i > start and END_RE.match(w)), len(lines))
        if "title" not in spec:
            head = " ".join(W[:start])
            m = re.search(r"EMENDA CONSTITUCIONAL (DE REVIS[ÃA]O )?N\.?\s*[º°o]\s*(\d+),?\s+DE\s+(\d+º?|1º)\s+DE\s+([A-ZÇ]+)\s+DE\s+(\d{4})", head, re.I)
            if not m:
                raise ValueError("no title: " + spec["id"])
            kind = "Emenda Constitucional de Revisão" if m.group(1) else "Emenda Constitucional"
            spec["title"] = f"{kind} nº {m.group(2)}, de {m.group(3).replace('1º','1º')} de {m.group(4).lower()} de {m.group(5)}"
            spec["year"] = int(m.group(5))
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
        return (roman_to_int(rs[-1].split("-")[0]) + 1) if rs else 1

    for li, raw_line in enumerate(body):
        raw_line = struck(raw_line)
        if raw_line is None:
            continue
        words, notes = split_notes(raw_line)
        line = words
        # an amendment of a single article ("Artigo único") and the 1992-1994 ordinal style ("Art. 1.º", "§ 2.º")
        uniq = bool(re.match(r"^Artigo\s+[úu]nico\b", line))
        if uniq:
            line = re.sub(r"^Artigo\s+[úu]nico\.?\s*[-–—]?\s*", "Art. 1. ", line)
        line = re.sub(r"^((?:Art\.?|§)\s*\d+)\.\s*º", r"\1º", line)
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
            label = "único" if uniq else canon + ("-" + suffix if suffix else "")
            rest = strip_dash(rest)
            art = {"label": label, "printedLabel": num + ("-" + suffix if suffix else ""), "num": n, "suffix": suffix or "",
                   "printedHead": line[: len(line) - len(am.group(6))].strip().rstrip(" -–—").strip(),
                   "ordinal": bool(re.match(r"^Art\.?\s*\d+\s*(º|°|o)(\s|\.|-|$)", line)), "artDot": bool(dot_after_art),
                   "ctx": [dict(ctx[k], level=k) for k in LEVELS if ctx[k]], "units": []}
            if uniq:
                art.update(printedLabel="único", printedHead="Artigo único", ordinal=False)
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
        bm = re.match(r"^(\d+)\s*º\s+([A-ZÀ-Ú].*)$", line)
        if not qm and bm and art["units"]:
            have = [int(re.match(r"p(\d+)", u["path"]).group(1)) for u in art["units"] if re.fullmatch(r"p\d+", u["path"])]
            if int(bm.group(1)) == (max(have) + 1 if have else 1):
                # a paragraph printed without its sign ("1º São convalidados ...", EC 98, art. 3º, in the page)
                anomalies.append({"kind": "paragraphSignMissing", "article": art["label"], "path": "p" + bm.group(1), "line": raw_line})
                add_unit("p" + bm.group(1), "paragrafo", bm.group(1) + "º", bm.group(2).strip(), notes, raw_line)
                last_container, last_inciso, last_alinea = "p" + bm.group(1), None, None
                continue
        if qm:
            n, mark, letter, dot2, rest = qm.groups()
            n = n + ("-" + letter if letter else "")
            add_unit("p" + n, "paragrafo", line[: len(line) - len(rest)].strip(), strip_dash(rest), notes, raw_line)
            last_container, last_inciso, last_alinea = "p" + n, None, None
            continue
        lm2 = re.match(r"^([IVXLC]+-[A-Z])\s+([a-zà-ÿ].*)$", line)
        if lm2 and all(c in ROMAN for c in lm2.group(1).split("-")[0]):
            # a lettered inciso printed without its dash ("V-A as causas relativas a direitos humanos ...", art. 109)
            r = lm2.group(1)
            path = (last_container + "/" if last_container else "") + r
            add_unit(path, "inciso", r, lm2.group(2).strip(), notes, raw_line)
            last_inciso, last_alinea = path, None
            continue
        dm = re.match(r"^([IVXLC]+)\s+([a-zà-ÿ].*)$", line)
        if not im and dm and all(c in ROMAN for c in dm.group(1)) and roman_to_int(dm.group(1)) == next_inciso(last_container) and \
                (roman_to_int(dm.group(1)) > 1 or art["units"][-1]["words"].rstrip().endswith(":")):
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
    amending = []
    if spec["role"] in ("amendment", "revision"):
        # an amendment's own articles, numbered 1, 2, 3 ... (or "Artigo único"); articles printed between them with
        # other numbers are the text it writes into the Constitution (the revision amendments print it unquoted),
        # and its articles that only write text into the Constitution are executed there: both are left out
        own, expect = [], 1
        for a in articles:
            if a["label"] == "único" or (a["num"] == expect and not a["suffix"]):
                own.append(a)
                expect = a["num"] + 1 if a["label"] != "único" else expect
            elif a["num"] == expect - 1 and a["suffix"]:
                own.append(a)
        articles = []
        for a in own:
            cw = a["units"][0]["words"]
            qm = re.search(r":\s*[“\"]|[“\"]\s*(?:Art\.|§|[IVXLC]+\s*[-–]|CAP|T[ÍI]T|Se[çc])", cw)
            lead = cw[:qm.start() + 1 if qm and cw[qm.start()] == ":" else (qm.start() if qm else len(cw))].rstrip()
            if AMEND_RE.search(lead[:300]) and not REVOKE_RE.search(lead[:120]) and (lead.endswith(":") or len(lead) < len(cw)):
                # kept so that citations of it resolve ("art. 1º desta Emenda"), with its lead-in only: the text it
                # writes is in the Constitution
                amending.append(a["label"])
                cap = a["units"][0]
                cap["words"] = lead
                cap["amending"] = True
                a["amending"] = True
                # what follows the lead-in is the quoted text, where the page lost the quotation marks
                anomalies.extend({"kind": "quotedLeak", "article": a["label"], "path": u["path"], "line": u["line"]}
                                 for u in a["units"] if u["path"])
                a["units"] = a["units"][:1]
            articles.append(a)
    return {"id": spec["id"], "title": spec["title"], "role": spec["role"], "excerpt": bool(spec.get("only")), "amending": amending,
            "source": {"url": spec["url"], "file": "data/" + spec.get("dir", "source") + "/" + spec["file"], "sha256": hashlib.sha256(raw).hexdigest()},
            "articles": articles, "anomalies": anomalies}


def main():
    out = {"instruments": [parse_instrument(s) for s in INSTRUMENTS]}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for ins in out["instruments"]:
        a = ins["articles"]
        print(f"{ins['id']:7} articles {len(a):4}  units {sum(len(x['units']) for x in a):5}  anomalies {len(ins['anomalies'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
