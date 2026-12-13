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
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data/source/l10406compilada.htm"
OUT = ROOT / "data/cc.json"
URL = "https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm"

BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "table", "tr", "td", "li", "blockquote"}
A_OPEN, A_CLOSE = "⟦", "⟧"  # ⟦ ⟧ mark text inside <a>
S_OPEN, S_CLOSE = "⟪", "⟫"  # ⟪ ⟫ mark text inside <strike>


class Lines(HTMLParser):
    """One line per block element; <a> and <strike> text is marked."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lines, self.cur = [], []

    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.cur)).strip()
        if t:
            self.lines.append(t)
        self.cur = []

    def handle_starttag(self, tag, attrs):
        if tag in BLOCK:
            self.flush()
        elif tag == "a":
            self.cur.append(A_OPEN)
        elif tag in ("strike", "s"):
            self.cur.append(S_OPEN)
        elif tag == "br":
            self.cur.append(" ")

    def handle_endtag(self, tag):
        if tag in BLOCK:
            self.flush()
        elif tag == "a":
            self.cur.append(A_CLOSE)
        elif tag in ("strike", "s"):
            self.cur.append(S_CLOSE)

    def handle_data(self, d):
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

    words = NOTE_RE.sub(take, line)
    words = words.replace(S_OPEN, " ").replace(S_CLOSE, " ")
    # bare parenthesised status notes printed without a link
    for pat in (r"\(\s*(VETADO|Vetado|vetado)\s*\)", r"\(\s*([Rr]evogad[oa][^()]*?)\s*\)",
                r"\(\s*((?:Reda[çc][ãa]o dada|Inclu[íi]d[oa]|Vide|Vig[êe]ncia|Produ[çc][ãa]o de efeito|Renumerad[oa])[^()]*?)\s*\)"):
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
    r"^Art(\.?)\s*(\d\.\d{3}|\d{4}|\d{1,3})(?!\d)(?:\s*(?:º|°|o)(?=\s|\.|$))?\s*(?:-\s*([A-Z]{1,2}))?\s*(\.)?\s*(.*)$"
)
INC_RE = re.compile(r"^([IVXLC]+)\s*[-–—]\s*(.*)$")
PU_RE = re.compile(r"^Par[áa]grafo\s+[úu]nico\s*[.:\-–]?\s*(.*)$", re.I)
PAR_RE = re.compile(r"^§\s*(\d+)\s*(º|°|o(?=\s|\.)|\.)?\s*(\.)?\s*(.*)$")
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


def parse():
    raw = SRC.read_bytes()
    html = raw.decode("cp1252")
    p = Lines()
    p.feed(html)
    p.flush()
    lines = [clean_markers(l) for l in p.lines]

    # body runs from the first heading to the signature line
    start = next(i for i, l in enumerate(lines) if re.match(r"^P A R T E G E R A L", l))
    end = next(i for i, l in enumerate(lines) if l.startswith("Brasília, 10 de janeiro de 2002"))
    body = lines[start:end]

    ctx = {k: None for k in LEVELS}
    articles = []
    anomalies = []
    art = None
    last_container = None  # path of the unit incisos attach to ("" caput, "pu", "pN")
    last_inciso = None
    last_alinea = None
    pending_head = None  # heading whose title may follow on the next line

    def add_unit(path, kind, printed, words, notes, raw_line):
        st = status_of(notes, words)
        art["units"].append({
            "path": path, "kind": kind, "printed": printed, "words": words,
            "notes": notes, "status": st, "line": raw_line,
        })

    for raw_line in body:
        words, notes = split_notes(raw_line)
        line = words
        if not line and pending_head and ctx[pending_head] is not None:
            ctx[pending_head]["notes"] += notes  # a heading's note on its own line
            continue
        m = HEAD_RE.match(line)
        if m and not ART_RE.match(line):
            lvl = level_of(m.group(1))
            title = m.group(2).strip()
            idx = LEVELS.index(lvl)
            ctx[lvl] = {"head": re.sub(r"\s+", " ", m.group(1)), "title": title, "notes": notes}
            for k in LEVELS[idx + 1:]:
                ctx[k] = None
            pending_head = lvl if not title else None
            continue
        am = ART_RE.match(line)
        if am:
            dot_after_art, num, suffix, dot, rest = am.groups()
            ordinal = bool(re.match(r"^Art\.?\s*\d+\s*(º|°|o)(\s|\.|$)", line))
            n = int(num.replace(".", ""))
            canon = f"{n // 1000}.{n % 1000:03d}" if n >= 1000 else str(n)
            label = canon + ("-" + suffix if suffix else "")
            rm = re.match(r"^a\s+(\d\.\d{3}|\d{1,3})\.?\s*(.*)$", rest)
            if rm and not suffix:
                # a revoked range printed as one line: "Art. 1.620. a 1.629. (Revogados ...)"
                hi = int(rm.group(1).replace(".", ""))
                for k in range(n, hi + 1):
                    lab = f"{k // 1000}.{k % 1000:03d}" if k >= 1000 else str(k)
                    art = {
                        "label": lab, "num": k, "suffix": "", "printedHead": line,
                        "printedLabel": num, "ordinal": ordinal, "artDot": bool(dot_after_art),
                        "rangePrinted": f"{canon} a {rm.group(1)}",
                        "ctx": [dict(ctx[c], level=c) for c in LEVELS if ctx[c]], "units": [],
                    }
                    articles.append(art)
                    add_unit("", "caput", line, rm.group(2).strip(), notes, raw_line)
                last_container, last_inciso, last_alinea = "", None, None
                pending_head = None
                continue
            art = {
                "label": label,
                "printedLabel": num + ("-" + suffix if suffix else ""),
                "num": n,
                "suffix": suffix or "",
                "printedHead": line[: len(line) - len(rest)].strip(),
                "ordinal": ordinal,
                "artDot": bool(dot_after_art),
                "ctx": [dict(ctx[k], level=k) for k in LEVELS if ctx[k]],
                "units": [],
            }
            articles.append(art)
            add_unit("", "caput", art["printedHead"], rest.strip(), notes, raw_line)
            last_container, last_inciso, last_alinea = "", None, None
            pending_head = None
            continue
        if art is None or (pending_head and not (INC_RE.match(line) or PU_RE.match(line) or PAR_RE.match(line))):
            # a heading's title printed on its own line
            if pending_head and ctx[pending_head] is not None:
                ctx[pending_head]["title"] = (ctx[pending_head]["title"] + " " + line).strip()
                ctx[pending_head]["notes"] += notes
                pending_head = None
                continue
            anomalies.append({"kind": "unplaced", "line": raw_line})
            continue
        pm = PU_RE.match(line)
        if pm:
            add_unit("pu", "paragrafoUnico", "Parágrafo único", pm.group(1).strip(), notes, raw_line)
            last_container, last_inciso, last_alinea = "pu", None, None
            continue
        qm = PAR_RE.match(line)
        if qm:
            n, mark, dot2, rest = qm.groups()
            printed = line[: len(line) - len(rest)].strip()
            add_unit("p" + n, "paragrafo", printed, rest.strip(), notes, raw_line)
            last_container, last_inciso, last_alinea = "p" + n, None, None
            continue
        im = INC_RE.match(line)
        if im and all(c in ROMAN for c in im.group(1)):
            r = im.group(1)
            path = (last_container + "/" if last_container else "") + r
            add_unit(path, "inciso", r + " -", im.group(2).strip(), notes, raw_line)
            last_inciso, last_alinea = path, None
            continue
        lm = ALI_RE.match(line)
        if lm and last_inciso is not None:
            path = last_inciso + "/" + lm.group(1)
            add_unit(path, "alinea", lm.group(1) + ")", lm.group(2).strip(), notes, raw_line)
            last_alinea = path
            continue
        tm = ITEM_RE.match(line)
        if tm and last_alinea is not None:
            path = last_alinea + "/" + tm.group(1)
            add_unit(path, "item", tm.group(1) + ".", tm.group(2).strip(), notes, raw_line)
            continue
        # a line that continues the previous unit (or a heading title)
        if pending_head is None and art["units"]:
            u = art["units"][-1]
            anomalies.append({"kind": "continuation", "article": art["label"], "path": u["path"], "line": raw_line})
            u["words"] = (u["words"] + " " + words).strip()
            u["notes"] += notes
            u["status"] = status_of(u["notes"], u["words"])
            continue
        anomalies.append({"kind": "unplaced", "line": raw_line})

    # statuses: an article is revoked/vetoed when its caput is and every unit is;
    # a unit under a unit not in force is not in force either.
    for a in articles:
        by_path = {u["path"]: u for u in a["units"]}
        cap = by_path[""]
        others = [u for u in a["units"] if u["path"]]
        if cap["status"] != "inForce" and all(u["status"] != "inForce" for u in others):
            a["status"] = cap["status"]
        else:
            a["status"] = "inForce"
        for u in a["units"]:
            parts = u["path"].split("/") if u["path"] else []
            for k in range(1, len(parts)):
                parent = by_path.get("/".join(parts[:k]))
                if parent and parent["status"] != "inForce" and u["status"] == "inForce":
                    u["status"] = parent["status"]
                    u["inherited"] = True
            if a["status"] != "inForce" and u["status"] == "inForce":
                u["status"] = a["status"]
                u["inherited"] = True

    return {
        "source": {
            "title": "Lei nº 10.406, de 10 de janeiro de 2002 (Código Civil), texto compilado",
            "url": URL,
            "file": str(SRC.relative_to(ROOT)),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "encoding": "cp1252",
        },
        "articles": articles,
        "anomalies": anomalies,
    }


def main():
    data = parse()
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    arts = data["articles"]
    units = sum(len(a["units"]) for a in arts)
    print(f"articles {len(arts)}  units {units}  anomalies {len(data['anomalies'])}", file=sys.stderr)


if __name__ == "__main__":
    main()
