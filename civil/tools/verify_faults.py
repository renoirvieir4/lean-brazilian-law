#!/usr/bin/env python3
"""Decide where each fault comes from: the law, the compilation, or this implementation.

A fault listed by this project can have three origins:
  - law:            the words are in the law as enacted (the Code as published in the DOU on 11 Jan 2002, or the
                    amending law that gave the unit its words), so the inconsistency is the law's own;
  - compilation:    the words are in the Planalto compilation read here but not in the enacted text, so the slip is
                    the compiler's, not the law's;
  - implementation: the words are not in the source page as quoted, so the fault is an artifact of this project's
                    parser or reader, and must be fixed.

Sources, each read independently of tools/parse.py (tags stripped, entities decoded, whitespace and ordinal marks
normalised):
  - data/source/l10406compilada.htm           the compilation the project is built from
  - data/source2/camara-original.html         Câmara dos Deputados, Lei 10.406/2002, "publicação original" (DOU text)
  - data/source2/planalto-l10406.htm          Planalto, Lei 10.406/2002 with struck-through superseded wording
  - data/source2/L13146.htm, L13105.htm, L13777.htm, L11127.htm   the amending laws, as published by Planalto
  - data/source2/L3071.htm                    the Civil Code of 1916 (for the README's comparisons)

Output: results/fault-origin.json, and a summary on stdout.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S2 = ROOT / "data/source2"


def text_of(path, enc=None):
    b = path.read_bytes()
    if enc is None:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:  # Planalto serves Windows-1252 whatever its meta tag says
            t = b.decode("cp1252")
    else:
        t = b.decode(enc)
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?is)<!--.*?-->", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return norm(t)


def norm(t):
    t = t.replace("\xa0", " ").replace("“", '"').replace("”", '"').replace("’", "'")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(\d)\s*(?:º|°|o(?=[\s.,;:)]|$))", r"\1º", t)   # "1 o", "1o", "1°" -> "1º"
    t = re.sub(r"\b[Nn]\s?(?:º|°|o)\s*(?=\d)", "nº ", t)            # "n o 3.071", "nº3.071" -> "nº 3.071"
    t = re.sub(r"([:;])(?=[\"\w])", r"\1 ", t)                       # "termos:\"De" -> "termos: \"De"
    t = re.sub(r"\s+([.,;:)])", r"\1", t)
    t = re.sub(r"\(\s+", "(", t)
    return t.strip()


SOURCES = {
    "compilation": text_of(ROOT / "data/source/l10406compilada.htm", "cp1252"),
    "enacted2002": text_of(S2 / "camara-original.html"),
    "planaltoOriginal": text_of(S2 / "planalto-l10406.htm"),
}
LAWS = {
    "13.146": text_of(S2 / "L13146.htm"),
    "13.105": text_of(S2 / "L13105.htm"),
    "13.777": text_of(S2 / "L13777.htm"),
    "11.127": text_of(S2 / "L11127.htm"),
}
CODE1916 = text_of(S2 / "L3071.htm")


def found(q, t):
    return norm(q) in t


# Where the law itself revoked or vetoed a unit the Code still cites: the words of the revoking or vetoing law, as
# Planalto publishes it, that do so. Each is checked to occur in that law's text.
REVOKED_BY = {
    ("1.557", "IV"): ("13.146", "V - o inciso IV do art. 1.557 da Lei nº 10.406", "Lei nº 13.146/2015, art. 123, V"),
    ("1.772", ""): ("13.105", "1.768 a 1.773 da Lei nº 10.406", "Lei nº 13.105/2015 (Código de Processo Civil), art. 1.072, II"),
    ("1.358-J", "p5"): ("13.777", "§ 4º (VETADO). § 5º (VETADO). Art. 1.358-K", "Lei nº 13.777/2018, which prints art. 1.358-J, § 5º as vetoed"),
}
_CC = None


def unit_words(label, path):
    global _CC
    if _CC is None:
        _CC = {a["label"]: a for a in json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))["articles"]}
    a = _CC.get(label)
    u = next((u for u in a["units"] if u["path"] == path), None) if a else None
    return (u["words"], u["printed"]) if u else ("", "")


def origin_of(f):
    """("law" | "compilation" | "implementation", reason) for one fault (a dict as in results/faults.json)."""
    label, path = f["site"]
    words, printed = unit_words(label, path)
    q = f["words"]
    if not found(q, SOURCES["compilation"]):
        return "implementation", "the quoted words are not in the compilation page"
    law = re.search(r"Lei nº ?(\d+\.\d+)", f.get("introducedBy", ""))
    law = law.group(1) if law and law.group(1) in LAWS else None
    if f["kind"] == "punctuation":
        # a printed designation: compare the designation with the first words of the unit, as each source prints it
        head = printed + " " + " ".join(words.split()[:4])
        if found(head, SOURCES["enacted2002"]):
            return "law", "the designation is printed so in the text as enacted (DOU 2002, Câmara transcription) as well as in the compilation"
        return "compilation", "the enacted text (DOU 2002, Câmara transcription) prints the designation correctly; the slip is the compilation's"
    sources = []
    if words and found(words, SOURCES["enacted2002"]):
        sources.append("the text as enacted in 2002 (DOU, Câmara transcription)")
    for k, t in LAWS.items():
        if words and found(words, t):
            sources.append(f"Lei nº {k} as published")
    if not sources and law and found(q, LAWS[law]):
        sources.append(f"Lei nº {law} as published")
    if not sources:
        return "compilation", "the unit's words are in the compilation but not in the enacted text"
    reason = "the unit's words are in " + " and ".join(sources)
    if f["evidence"]["type"] in ("inactive", "missing"):
        d = tuple(f["evidence"]["dst"])
        rb = REVOKED_BY.get(d)
        if not rb or not found(rb[1], LAWS[rb[0]]):
            return "implementation", "the revocation or veto of the cited unit is not confirmed in the amending law"
        reason += f"; the cited unit was revoked or vetoed by {rb[2]}"
    return "law", reason


def audit_units():
    """Every unit's words, as the parser read them, must occur in the compilation page; and every unit the compilation
    marks with no amendment (no note on it or on its article's caput) must occur in the text as enacted in 2002."""
    cc = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
    comp, dou = SOURCES["compilation"], SOURCES["enacted2002"]
    notin_comp, notin_dou, n = [], [], 0
    for a in cc["articles"]:
        cap_notes = a["units"][0]["notes"]
        for u in a["units"]:
            w = u["words"].strip()
            if u["status"] != "inForce" or not w:
                continue
            n += 1
            nw = norm(w)
            if nw not in comp:
                notin_comp.append({"art": a["label"], "path": u["path"], "words": w})
            if not u["notes"] and not any(re.match(r"(Incluíd|Redação)", x) for x in cap_notes) and nw not in dou:
                notin_dou.append({"art": a["label"], "path": u["path"], "words": w})
    return {"unitsChecked": n, "notInCompilation": notin_comp, "unannotatedNotInEnacted": notin_dou}


def main():
    faults = json.loads((ROOT / "results/faults.json").read_text(encoding="utf-8"))
    out = []
    for f in faults:
        q = f["words"]
        r = {"id": f["id"], "kind": f["kind"], "site": f["site"], "words": q, "evidence": f["evidence"]["type"],
             "introducedBy": f.get("introducedBy", "")}
        for k, t in SOURCES.items():
            r[k] = found(q, t)
        law = re.search(r"Lei nº ?(\d+\.\d+)", r["introducedBy"])
        r["amendingLaw"] = law.group(1) if law and law.group(1) in LAWS else None
        r["inAmendingLaw"] = found(q, LAWS[r["amendingLaw"]]) if r["amendingLaw"] else None
        r["origin"], r["originReason"] = origin_of(f)
        out.append(r)
    units = audit_units()
    (ROOT / "results/fault-origin.json").write_text(json.dumps({"faults": out, "units": units}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"units checked {units['unitsChecked']}; not in the compilation page: {len(units['notInCompilation'])}; "
          f"unannotated but not in the enacted text: {len(units['unannotatedNotInEnacted'])}")
    for x in units["notInCompilation"] + units["unannotatedNotInEnacted"]:
        print("  ", x["art"], x["path"], x["words"][:120])
    for r in out:
        print(f"{r['kind']:22} {r['site'][0]:>8} {r['site'][1]:6} comp={int(r['compilation'])} "
              f"dou={int(r['enacted2002'])} plo={int(r['planaltoOriginal'])} "
              f"amend={r['amendingLaw']}:{r['inAmendingLaw']} origin={r['origin']} | {r['words'][:50]}")


if __name__ == "__main__":
    sys.exit(main())
