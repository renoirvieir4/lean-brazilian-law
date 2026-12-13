#!/usr/bin/env python3
"""Parse PL nº 4/2025 (the Civil Code reform bill, as introduced) into amendment instructions.

Input:  data/bill/pl4-2025-inicial.pdf (Senado Federal, "Projeto de Lei Ordinária", 31 Jan 2025), read through
        `pdftotext -layout` (the plain extraction reorders text boxes: in Art. 20 it moved inciso IX after XI)
Output: data/bill/pl4.json

What is read:
  - Art. 2 of the bill, "A Lei nº 10.406 ... passa a vigorar com a seguinte redação:", is a sequence of quoted
    articles of the Civil Code. Each becomes an instruction: the article's label as printed, and its units in order,
    each with its path ("" caput, "I", "pu", "p2", "p2/I", "I/a") and a body: `keep` (a dotted line: the unit stays as
    it is), `text` (new words), or `revoked` ("Revogado").
  - The articles of the new Livro VI (Do Direito Civil Digital), which the bill prints "Art. ." with no number, are
    kept apart, in order, as unnumbered articles.
  - Art. 20, XI, the list of Civil Code provisions the bill revokes, expanded to (article, path) pairs.
  - The bill's own articles (1 to 20), as text, for reading.

The parser is not trusted for the lint: every finding quotes the bill's words, and tools/bill_verify.py checks each
quote against the raw text of this PDF and of the separately typeset "avulso" of the same bill.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSIONS = {  # the bill as filed, and the avulso the Senate published a week later (re-typeset, with corrections)
    "filed": (ROOT / "data/bill/pl4-2025-inicial.pdf", ROOT / "data/bill/pl4.json",
              "https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/90974bb3-27e0-46af-976a-99a7ebe3584d",
              "PL nº 4/2025, texto inicial (Senado Federal, 31 Jan 2025)"),
    "avulso": (ROOT / "data/bill/pl4-2025-avulso.pdf", ROOT / "data/bill/pl4-avulso.json",
               "https://legis.senado.leg.br/sdleg-getter/dadosabertos/documento/e5bd7def-215d-4fa1-a8c0-cde022119b5e",
               "PL nº 4/2025, avulso inicial da matéria (Senado Federal, 7 Feb 2025)"),
}
PDF, OUT = VERSIONS["filed"][:2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from refs import expand_numlist, par_items, roman_items  # noqa: E402

HEADER_RE = re.compile(r"^\s*(SF/\d+\.\d+-\d+|Avulso do PL 4/2025 \[\d+ de \d+\]|Página da matéria)\s*$")
ART_RE = re.compile(r"^“?Art?\.\s*(?:(\d\.\d{3}|\d{1,4})\s*(?:º|°|o(?=[\s.\-–]))?\s*(?:[-–]\s*([A-Z]{1,2})(?![a-zà-ÿ]))?)?\s*\.?\s*(.*)$")
INC_RE = re.compile(r"^([IVXLC]+(?:-[A-Z])?)\s*[-–—]\s*(.*)$")
PU_RE = re.compile(r"^Parágrafo\s+único\.?\s*[-–]?\s*(.*)$", re.I)
PAR_RE = re.compile(r"^§\s*(\d+)\s*(?:º|°|o(?=[\s.\-]))?(?:-([A-Z]))?\s*\.?\s*(.*)$")
ALI_RE = re.compile(r"^([a-z])\)\s*(.*)$")
HEAD_RE = re.compile(r"^“?(PARTE|LIVRO|T[ÍI]TULO|SUBT[ÍI]TULO|CAP[ÍI]TULO|Se[çc][ãa]o|SE[ÇC][ÃA]O|Subse[çc][ãa]o|SUBSE[ÇC][ÃA]O)\b")
DOTS_RE = re.compile(r"^[.…\s]*[:;,]?\s*$")
REVOKED_RE = re.compile(r"^\(?\s*Revogad[oa]s?\s*\)?\s*[.;]?\s*”?\s*[.;]?$", re.I)


def layout_lines():
    out = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    return [l for l in out.replace("\f", "\n").split("\n") if not HEADER_RE.match(l)]


CITE_PREV = re.compile(r"\b(no|do|ao|o|os|nos|dos|aos|e|ou|pelo|pelos|pela|pelas|com|em|de|a|à|às|na|da|nas|das|"
                       r"conforme|segundo|nesse|neste|este|esse|seu|sua|seus|suas)$", re.I)


def is_start(s, prev=""):
    """A line starts a unit when it opens with a designation or a heading, unless it continues a sentence: a line wrap
    can put a citation such as "§ 1º do art. 59" at the start of a line, after "no" or "do"."""
    if HEAD_RE.match(s) and not ART_RE.match(s):
        return True
    if DOTS_RE.match(s.strip("“”")) and len(s) > 5:  # a bare dotted line keeps the units it stands for
        return True
    art = bool(ART_RE.match(s) and re.match(r"^“?Art?\.\s*(\d|\.)", s))
    unit = bool(INC_RE.match(s) or PU_RE.match(s) or PAR_RE.match(s) or ALI_RE.match(s))
    if not (art or unit):
        return False
    if s.startswith("“"):
        return True
    # "... ; e" / "... , ou" closes the penultimate item of a list: the next designation opens the last one
    if prev and CITE_PREV.search(prev.rstrip()) and not re.search(r"[;,]\s*(e|ou)$", prev.rstrip()):
        return False
    if re.match(r"^§§?\s*\d+\s*(?:º|°)?\s*(?:,|e\b|do\b|da\b|deste\b|desta\b|do caput)", s):
        return False
    return True


def paragraphs(lines):
    """Join the layout lines into paragraphs: a paragraph starts at a unit designation or a heading, or after a blank
    line; other lines continue it. A line ending in a hyphen joins the next with no space (the bill's line ends fall
    only inside compounds: "má-|fé", "dar-|se-á")."""
    paras, cur = [], ""
    for l in lines:
        s = l.strip()
        if not s:
            if cur:
                paras.append(cur)
            cur = ""
            continue
        if cur and not is_start(s, cur):
            cur = cur + s if cur.endswith("-") else cur + " " + s
        else:
            if cur:
                paras.append(cur)
            cur = s
    if cur:
        paras.append(cur)
    # two glyphs of the PDF map to no character (U+FFFD); they stand where a space is printed
    return [re.sub(r"\s+", " ", p.replace("\ufffd", " ")).strip() for p in paras]


def body_of(words):
    w = words.strip().rstrip("”").strip()
    if DOTS_RE.match(w):
        return "keep", ""
    if REVOKED_RE.match(w):
        return "revoked", ""
    return "text", w


def parse_quoted(paras):
    """The quoted Civil Code articles of Art. 2, as instructions; and the unnumbered articles of Livro VI."""
    instrs, unnumbered, headings = [], [], []
    cur = None
    container, last_inc = "", None
    for p in paras:
        s = p.lstrip("“")
        if HEAD_RE.match(s) and not ART_RE.match(s):
            headings.append(p.strip("“”"))
            continue
        m = ART_RE.match(s)
        if m and re.match(r"^Art?\.\s*(\d|\.)", s):
            num, suf, rest = m.groups()
            printed = s[: len(s) - len(rest)].strip()
            if num is None:
                cur = {"label": f"LVI.{len(unnumbered) + 1}", "num": None, "suffix": "", "printed": printed,
                       "unnumbered": True, "units": []}
                unnumbered.append(cur)
            else:
                n = int(num.replace(".", ""))
                lab = (f"{n // 1000}.{n % 1000:03d}" if n >= 1000 else str(n)) + ("-" + suf if suf else "")
                cur = {"label": lab, "num": n, "suffix": suf or "", "printed": printed, "unnumbered": False,
                       "ordinal": bool(re.match(r"^Art\.\s*\d+\s*(º|°)", s)), "units": []}
                instrs.append(cur)
            b, w = body_of(rest)
            cur["units"].append({"path": "", "printed": printed, "body": b, "words": w, "raw": p})
            container, last_inc = "", None
            continue
        if cur is None:
            continue
        if DOTS_RE.match(s.strip("“”")):
            # a dotted line with no designation: the units between its neighbours stay as they are
            cur["units"].append({"path": "…", "printed": "", "body": "keep", "words": "", "raw": p})
            continue
        pm = PU_RE.match(s)
        qm = PAR_RE.match(s)
        im = INC_RE.match(s)
        am = ALI_RE.match(s)
        if pm:
            path, printed, rest = "pu", "Parágrafo único", pm.group(1)
            container, last_inc = "pu", None
        elif qm:
            path, rest = "p" + qm.group(1) + ("-" + qm.group(2) if qm.group(2) else ""), qm.group(3)
            printed = s[: len(s) - len(rest)].strip()
            container, last_inc = path, None
        elif im and all(c in "IVXLC" for c in im.group(1).split("-")[0]):
            path = (container + "/" if container else "") + im.group(1)
            printed, rest = im.group(1) + " -", im.group(2)
            last_inc = path
        elif am and last_inc is not None:
            path, printed, rest = last_inc + "/" + am.group(1), am.group(1) + ")", am.group(2)
        else:
            # words after an article's closing quote that are not a unit: the bill's own text; stop the article
            if cur["units"] and cur["units"][-1]["raw"].rstrip().endswith("”"):
                cur = None
                continue
            u = cur["units"][-1]
            u["raw"] += " " + p
            b, w = body_of(u["words"] + " " + p if u["body"] == "text" else p)
            u["body"], u["words"] = b, w
            continue
        b, w = body_of(rest)
        cur["units"].append({"path": path, "printed": printed, "body": b, "words": w, "raw": p})
    for a in instrs + unnumbered:
        for u in a["units"]:
            u["words"] = u["words"].rstrip("”").strip()
    return instrs, unnumbered, headings


def parse_revocations(text):
    """Art. 20, XI: the Civil Code provisions the bill revokes, as (article, path) pairs; ranges "1.039 ao 1.051"
    expanded over the articles of the current Code."""
    m = re.search(r"XI - os arts\. (.*?), todos da Lei nº 10\.406", re.sub(r"\s+", " ", text))
    if not m:
        raise SystemExit("Art. 20, XI not found")
    body = re.sub(r"\s+", " ", m.group(1))
    items = [x.strip() for x in re.split(r";\s*(?:e\s+)?", body) if x.strip()]
    cc = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
    order = [a["label"] for a in cc["articles"]]
    out = []
    for it in items:
        r = re.match(r"^(\d\.\d{3}(?:-[A-Z])?|\d{1,3}(?:-[A-Z])?)º?(?:\s+ao\s+(\d\.\d{3}|\d{1,3}))?\s*(?:,\s*(.*))?$", it)
        if not r:
            out.append({"words": it, "unparsed": True})
            continue
        a, b, sub = r.groups()
        if b:
            lo, hi = order.index(a), order.index(b) if b in order else None
            labs = order[lo: hi + 1] if hi is not None else [a]
            for lab in labs:
                out.append({"art": lab, "path": "", "words": it})
            continue
        if not sub:
            out.append({"art": a, "path": "", "words": it})
            continue
        paths = []
        for part in re.split(r"\s+e\s+(?=§|parágrafo|incisos?)", sub):
            part = part.strip()
            if part.startswith("parágrafo único"):
                paths.append("pu")
            elif part.startswith("§"):
                nums = re.findall(r"\d+", part)
                if re.search(r"\sao?\s", part) and len(nums) == 2:
                    paths += ["p" + str(k) for k in range(int(nums[0]), int(nums[1]) + 1)]
                else:
                    paths += ["p" + n for n in nums]
            elif part.startswith("inciso"):
                rr = re.sub(r"^incisos?\s+", "", part)
                rr = re.sub(r"\s+ao\s+", " a ", rr)
                paths += roman_items(rr)
            else:
                out.append({"art": a, "path": None, "words": it, "unparsed": True})
        for pth in paths:
            out.append({"art": a, "path": pth, "words": it})
    return out


def main():
    global PDF, OUT
    version = sys.argv[1] if len(sys.argv) > 1 else "filed"
    PDF, OUT, url, title = VERSIONS[version]
    lines = layout_lines()
    text = "\n".join(lines)
    i2 = next(i for i, l in enumerate(lines) if re.search(r"Art\. 2º A Lei nº 10\.406", l))
    i3 = next(i for i, l in enumerate(lines) if re.search(r"Art\. 3º O Decreto-Lei nº 2\.848", l))
    paras = paragraphs(lines[i2 + 2: i3])
    instrs, unnumbered, headings = parse_quoted(paras)
    iend = next(i for i, l in enumerate(lines) if l.strip() == "JUSTIFICAÇÃO")
    i2 = max(i for i, l in enumerate(lines[:i3]) if re.search(r"Art\. 2º A Lei nº 10\.406", l))
    own = paragraphs(lines[:i2 + 2] + lines[i3:iend])
    revs = parse_revocations(text)
    data = {
        "source": {"title": title, "version": version, "url": url,
                   "file": str(PDF.relative_to(ROOT)), "sha256": hashlib.sha256(PDF.read_bytes()).hexdigest()},
        "instructions": instrs, "unnumbered": unnumbered, "headings": headings,
        "revocations": revs, "billArticles": own,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"instructions {len(instrs)}  unnumbered (Livro VI) {len(unnumbered)}  headings {len(headings)}  "
          f"revocations {len(revs)}  units {sum(len(a['units']) for a in instrs + unnumbered)}", file=sys.stderr)


if __name__ == "__main__":
    main()
