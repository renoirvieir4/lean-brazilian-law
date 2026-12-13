#!/usr/bin/env python3
"""Decide where each fault comes from: the law as enacted, or the compilation read here.

A fault's words are looked up in an independent source, chosen by the unit's amendment notes:

* a unit whose notes say "Redação dada pela Lei nº N" or "Incluído pela Lei nº N" got its words from law N: they are
  looked up in that law's own text (data/source2/, fetched from the Presidency's site and saved);
* a unit with no such note has the words of the instrument as enacted: the Criminal Code of 1940, Lei 8.137/1990 and
  Lei 1.521/1951 are checked against their original publication as the Chamber of Deputies keeps it (Legislação
  Informatizada, "Publicação Original", the text of the Diário Oficial); the other laws against their own page.

Found there: the fault is the law's (`law`). Not found there, but in the compilation: the compilation's
(`compilation`). Found in neither: this project misread the page (`implementation`), which tools/faults_gen.py refuses
to publish. A fault whose origin was settled by reading the sources (data/faults-curated.json carries `origin` and
`originReason`) keeps it; the check is run anyway and recorded.

    python3 -I tools/verify_faults.py      # writes results/fault-origin.json for the faults in results/faults.json
"""
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S2 = ROOT / "data/source2"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"


def text_of(path):
    raw = path.read_bytes()
    try:
        h = raw.decode("utf-8")
    except UnicodeDecodeError:
        h = raw.decode("cp1252")
    h = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", h)
    return html.unescape(re.sub(r"<[^>]+>", " ", h))


def fold_accents(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))


def norm(t):
    """Normalised for comparison: quotes, spaces, ordinals, case, and accents (the spelling reforms of 1943 and 1971
    changed accents, not words: "pêso" / "peso", "inflamavel" / "inflamável"); punctuation is kept."""
    t = fold_accents(t)
    t = t.replace("\xa0", " ").replace("“", '"').replace("”", '"').replace("’", "'").replace("–", "-").replace("—", "-")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(\d)\s*(?:º|°|o(?=[\s.,;:)\-]|$))", r"\1º", t)
    t = re.sub(r"\b[Nn]\s?(?:º|°|o)\s*(?=\d)", "nº ", t)
    t = re.sub(r"\s+([.,;:)])", r"\1", t)
    t = re.sub(r"\(\s+", "(", t)
    return t.strip().lower()


ORIGINAL = {"CP": "cp1940-original.html", "L8137": "l8137-original.html", "L1521": "l1521-original.html"}
_cache = {}


def source(name):
    if name not in _cache:
        _cache[name] = norm(text_of(S2 / name)) if (S2 / name).exists() else None
    return _cache[name]


def law_page(num, year):
    """The Presidency's page of Lei nº `num` of `year`, saved in data/source2/ (fetched once)."""
    n = num.replace(".", "")
    f = S2 / f"l{n}.htm"
    if f.exists():
        return f.name
    y = int(year)
    cands = []
    if y <= 2000:
        cands = [f"leis/l{n}.htm", f"leis/L{n}.htm"]
    elif y <= 2002:
        cands = [f"leis/{y}/l{n}.htm", f"leis/{y}/L{n}.htm"]
    else:
        per = "2003-2006" if y <= 2006 else "2007-2010" if y <= 2010 else "2011-2014" if y <= 2014 else \
            "2015-2018" if y <= 2018 else "2019-2022" if y <= 2022 else "2023-2026"
        cands = [f"_ato{per}/{y}/lei/l{n}.htm", f"_ato{per}/{y}/lei/L{n}.htm", f"leis/{y}/l{num}.htm"]
    for c in cands:
        try:
            req = urllib.request.Request("https://www.planalto.gov.br/ccivil_03/" + c, headers={"User-Agent": UA})
            data = urllib.request.urlopen(req, timeout=120).read()
            if len(data) > 3000:
                f.write_bytes(data)
                return f.name
        except Exception:  # noqa: BLE001
            continue
    return None


NOTE_LAW = re.compile(r"(?:Reda[çc][ãa]o dada|Inclu[íi]d[oa]|Acrescentad[oa])\s+pel[oa]\s+Lei\s+n?[º°o.]?\s*([\d.]+),?\s+de\s+[^)]*?(\d{4})", re.I)


def words_source(ins, notes):
    """The source that should hold the unit's words, and how it was chosen."""
    for n in notes:
        m = NOTE_LAW.search(n)
        if m:
            p = law_page(m.group(1), m.group(2))
            return p, f"Lei nº {m.group(1)}, de {m.group(2)} (gave the unit its words)"
    if ins in ORIGINAL:
        return ORIGINAL[ins], {"CP": "Decreto-Lei nº 2.848/1940 as published in the DOU",
                               "L8137": "Lei nº 8.137/1990 as published in the DOU",
                               "L1521": "Lei nº 1.521/1951 as published in the DOU"}[ins]
    return None, "the law's own page"


def origin_of(f, unit, ins, compiled_words):
    q = norm(f["words"])
    src, why = words_source(ins, unit["notes"] if unit else [])
    in_comp = q in norm(compiled_words)
    if src and source(src) is not None:
        if q in source(src):
            return "law", f"the words are in {why} ({src})"
        if in_comp:
            return "compilation", f"the words are in the compilation but not in {why} ({src})"
        return "implementation", f"the words are in neither the compilation nor {why}"
    if in_comp:
        return "law", f"the words are in the compilation; {why} (no other source for this unit)"
    return "implementation", "the words are not in the compilation"


def main():
    import faults_gen as FG  # noqa: E402
    print("use tools/faults_gen.py, which calls origin_of for every fault", file=sys.stderr)


if __name__ == "__main__":
    main()
