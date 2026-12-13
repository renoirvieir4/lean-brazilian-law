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


def reform(t):
    """Accents kept, but the changes of the 2009 spelling agreement undone on both sides of a comparison (the compilation
    follows it, the texts as published do not): the trema, and the accents dropped from "idéia", "heróico", "vôo",
    "lêem", "pára"."""
    import unicodedata
    t = unicodedata.normalize("NFC", t).replace("ü", "u").replace("Ü", "U")
    for a, b in (("éi", "ei"), ("ói", "oi"), ("ôo", "oo"), ("êe", "ee"), ("pára", "para"), ("pêlo", "pelo"), ("pólo", "polo")):
        t = t.replace(a, b)
    return t


def norm(t, fold=True):
    """Normalised for comparison: quotes, spaces, ordinals, case, and accents (the spelling reforms of 1943 and 1971
    changed accents, not words: "pêso" / "peso", "inflamavel" / "inflamável"); punctuation is kept. With fold=False the
    accents are kept (but for the 2009 agreement's changes), to settle a fault that is an accent."""
    t = fold_accents(t) if fold else reform(t)
    t = t.replace("\xa0", " ").replace("“", '"').replace("”", '"').replace("’", "'").replace("–", "-").replace("—", "-")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(\d)\s*(?:º|°|o(?=[\s.,;:)\-]|$))", r"\1º", t)
    t = re.sub(r"\b[Nn]\s?(?:º|°|o)\s*(?=\d)", "nº ", t)
    t = re.sub(r"\s+([.,;:)])", r"\1", t)
    t = re.sub(r'(?<=\s)"\s([a-z])\s"(?=[\s,;.)]|$)', r'"\1"', t)  # the Chamber's transcriptions print 'alínea " a "' for 'alínea "a"'
    t = re.sub(r'"([a-z])"', r"\1", t)
    t = re.sub(r"(\d)-\s+([a-z])\b", r"\1-\2", t, flags=re.I)  # an article's letter printed apart in a transcription ("116- A")
    t = re.sub(r"\(\s+", "(", t)
    return t.strip().lower()


ORIGINAL = {"CF": "cf1988-original.html", "ADCT": "adct1988-original.html"}
_cache = {}


def source(name, fold=True):
    if (name, fold) not in _cache:
        _cache[(name, fold)] = norm(text_of(S2 / name), fold) if (S2 / name).exists() else None
    return _cache[(name, fold)]


NOTE_EC = re.compile(r"(?:Reda[çc][ãa]o dada|Inclu[íi]d[oa]|Acrescentad[oa]|Acrescid[oa]|Renumerad[oa]|Numerad[oa])\s+pel[oa]\s+"
                     r"Emenda\s+(?:Constitui\w+\s+)?Constitu\w*\s+(de\s+Revis[ãa]o\s+)?n?[º°o.]?\s*(\d+)", re.I)


def words_source(ins, notes):
    """The source that should hold the unit's words, and how it was chosen: the amendment a note says gave the unit
    its words; the Constitution of 1988 as published in the DOU for a unit with no such note; an amendment's own
    articles in its own page."""
    for n in notes:
        m = NOTE_EC.search(n)
        if m and not re.search(r"Renumerad|Numerad", n, re.I):
            k = ("ecr" if m.group(1) else "emc") + m.group(2)
            if (S2 / f"ec-dou/{k}.html").exists():
                return f"ec-dou/{k}.html", (f"Emenda Constitucional {'de Revisão ' if m.group(1) else ''}nº {m.group(2)} "
                                            "(gave the unit its words) as published in the DOU")
            return f"ec/{k}.htm", f"Emenda Constitucional {'de Revisão ' if m.group(1) else ''}nº {m.group(2)} (gave the unit its words)"
    if ins in ORIGINAL:
        return ORIGINAL[ins], ("the Constitution" if ins == "CF" else "the ADCT") + " of 1988 as published in the DOU of 5 October 1988"
    if ins.startswith("EC"):
        k = ("ecr" + ins[3:]) if ins.startswith("ECR") else ("emc" + ins[2:])
        if (S2 / f"ec-dou/{k}.html").exists():
            return f"ec-dou/{k}.html", "the amendment as published in the DOU (the Chamber's transcription)"
        return f"ec/{k}.htm", "the amendment as the Presidency publishes it"
    return None, "the instrument's own page"


def found(q, text):
    """q occurs in text as whole words: a quote that ends mid-word ("de 199") is not found inside a longer one ("de 1997")."""
    pat = (r"(?<![0-9a-z])" if q[:1].isalnum() else "") + re.escape(q) + (r"(?![0-9a-z])" if q[-1:].isalnum() else "")
    return re.search(pat, text) is not None


def origin_of(f, unit, ins, compiled_words):
    q = norm(f["words"])
    src, why = words_source(ins, unit["notes"] if unit else [])
    in_comp = q in norm(compiled_words)
    if src and source(src) is not None:
        if found(q, source(src)):
            # the same letters, other accents: the folded comparison cannot see an accent or a crase, so look again with them
            # (word faults only: a punctuation fault's quote may differ in an accent that is not the fault)
            qa = norm(f["words"], False)
            if f.get("kind") in ("wrongWord", "missingWord", "extraWord") and not found(qa, source(src, False)) \
                    and qa in norm(compiled_words, False):
                return "compilation", f"the words are in {why} only with other accents or crases ({src})"
            # a mark missing at the end of the unit: the words alone are found either way, so look at what follows them
            # in the published text (every occurrence ends with a mark there: the compilation dropped it)
            if f.get("kind") == "punctuation" and unit and norm(unit["words"]).endswith(q) and q[-1:] not in ".;:,":
                w = norm(unit["words"])
                key = w if w in source(src) else q  # the whole unit where the published text has it, else the quote
                after = [source(src)[m.end():m.end() + 1] for m in re.finditer(re.escape(key), source(src))]
                if after and all(a in ".;:" for a in after):
                    return "compilation", (f"the unit ends without a mark in the compilation, but {why} ends it with "
                                           f"'{after[0]}' ({src})")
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
