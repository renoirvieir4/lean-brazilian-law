#!/usr/bin/env python3
"""Audit the parser against independent texts: is every unannotated unit the text of 1988, and does every unit in
force read the same in the Presidency's two pages of the Constitution?

1. A unit of the Constitution or the ADCT with no amendment note should carry the words promulgated on 5 October 1988.
   Each such unit is looked for in the original publication as the Chamber of Deputies keeps it (Legislação
   Informatizada, "Publicação Original", the DOU text), inside its own article's stretch, in 50-character pieces with
   accents, case and punctuation ignored (the spelling reform of 1990 changed accents and hyphens, not words). Each
   unit not found is sorted by what explains the difference:
     figures      the compilation writes a figure in digits and words where the original has one of them
     laterLaw     another unit of the same article carries an amendment's note: this one came with it, unannotated
     textDiffers  the words differ with no note of an amendment that changed them; listed with the difference (accents,
                  hyphens and spaces are folded away first, so the spelling reform of 1990 does not count: what is left
                  is a letter or a word). These are differences between the Presidency's compilation and the Chamber of
                  Deputies' transcription of the DOU; one is a fault only where a reading also finds the compiled words
                  wrong
2. The Presidency prints the Constitution twice: constituicao.htm (every wording, the superseded ones struck, read
   here) and ConstituicaoCompilado.htm (the text in force only). Every unit in force read from the first is looked for
   in the second; a unit missing there is listed with the nearest text, for a reader.
3. The parser's own fidelity: every unit's words, as read, occur in the page they were read from.

Output: results/unit-audit.json
"""
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_faults as VF  # noqa: E402

ROOT = VF.ROOT


def loose(t):
    t = unicodedata.normalize("NFD", VF.norm(t))
    t = "".join(c for c in t if not unicodedata.combining(c))
    # letters and digits only: spaces, hyphens and punctuation differ between printings ("habeas-data" / "habeas
    # data", "anti-semitismo" / "antissemitismo") without changing a word
    return re.sub(r"[^a-z0-9]+", "", t)


def pieces(w):
    return [w[k:k + 50] for k in range(0, len(w), 50) if len(w[k:k + 50]) > 12] or [w]


def nearest(w, t):
    """The stretch of t that best matches w, and the differences."""
    i = -1
    for k in range(0, max(1, len(w) - 20), 10):
        j = t.find(w[k:k + 20])
        if j >= 0:
            i = max(0, j - k)
            break
    orig = t[i:i + len(w) + 60] if i >= 0 else ""
    sm = difflib.SequenceMatcher(None, w, orig[:len(w) + 60], autojunk=False)
    ops = sm.get_opcodes()
    if ops and ops[-1][0] == "insert" and ops[-1][1] == len(w):
        ops = ops[:-1]
    return orig, [(w[a1:a2], orig[b1:b2]) for op, a1, a2, b1, b2 in ops if op != "equal"]


def main():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    out = {"units": {}, "found": {}, "misses": [], "rendering": {}}
    for ins, fname in (("CF", "cf1988-original.html"), ("ADCT", "adct1988-original.html")):
        full = loose(VF.text_of(VF.S2 / fname))
        I = next(i for i in corpus["instruments"] if i["id"] == ins)
        tot = ok = 0
        cursor = 0
        for a in I["articles"]:
            m = re.compile(r"art%d(?!\d)" % a["num"]).search(full, cursor)
            if m and not a["suffix"]:
                n2 = re.compile(r"art%d(?!\d)" % (a["num"] + 1)).search(full, m.end())
                t = full[m.start(): max(n2.start() if n2 else 0, m.start() + 15000)]
                cursor = m.start()
            else:
                t = full
            later = any(u["notes"] and re.search(r"Reda|Inclu|Acresc", " ".join(u["notes"])) for u in a["units"])
            for u in a["units"]:
                if u["notes"] or u["status"] != "inForce" or not u["words"].strip():
                    continue
                tot += 1
                w = loose(u["words"])
                if all(p in t for p in pieces(w)):
                    ok += 1
                    continue
                orig, diffs = nearest(w, t)
                if diffs and all(re.fullmatch(r"\d+", d[0]) or re.fullmatch(r"\d*", d[1]) and not d[0].strip("0123456789")
                                 for d in diffs[:3]):
                    why = "figures"
                elif later:
                    why = "laterLaw"
                else:
                    why = "textDiffers"
                out["misses"].append({"art": ins + ":" + a["label"], "path": u["path"], "why": why, "words": u["words"],
                                      "diff": diffs[:6]})
        out["units"][ins], out["found"][ins] = tot, ok
    # the second rendering
    comp = loose(VF.text_of(ROOT / "data/source/ConstituicaoCompilado.htm"))
    rtot = rok = 0
    rmiss = []
    for I in corpus["instruments"][:2]:
        for a in I["articles"]:
            for u in a["units"]:
                if u["status"] != "inForce" or not u["words"].strip():
                    continue
                rtot += 1
                w = loose(u["words"])
                if all(p in comp for p in pieces(w)):
                    rok += 1
                    continue
                orig, diffs = nearest(w, comp)
                rmiss.append({"art": I["id"] + ":" + a["label"], "path": u["path"], "words": u["words"], "diff": diffs[:6]})
    out["rendering"] = {"units": rtot, "found": rok, "missing": rmiss}
    # the parser's own fidelity
    page_total = page_ok = 0
    page_miss = []
    pages = {}
    for I in corpus["instruments"]:
        f = ROOT / I["source"]["file"]
        if f not in pages:
            raw = f.read_bytes()
            try:
                h = raw.decode("utf-8")
            except UnicodeDecodeError:
                h = raw.decode("cp1252")
            # the page as read, and the page without its struck text (words struck in the page are not the law's)
            unstruck = re.sub(r"(?is)<(strike|s)\b[^>]*>.*?</\1>", " ", h)
            tmp = ROOT / "results/.unstruck.html"
            tmp.write_text(unstruck, encoding="utf-8")
            pages[f] = (loose(VF.text_of(f)), loose(VF.text_of(tmp)))
            tmp.unlink()
        page, page_us = pages[f]
        page_nv = re.sub(r"vetado", "", page)
        for a in I["articles"]:
            for u in a["units"]:
                if not u["words"].strip():
                    continue
                page_total += 1
                w = loose(u["words"])
                if all(p in page for p in pieces(w)) or all(p in page_us for p in pieces(w)) or \
                        (any("etado" in n for n in u["notes"]) and all(p in page_nv for p in pieces(w))):
                    page_ok += 1
                else:
                    page_miss.append((I["id"] + ":" + a["label"], u["path"]))
    out["page"] = {"units": page_total, "found": page_ok, "missing": page_miss}
    print("parser fidelity: units whose words occur in the page read:", page_ok, "of", page_total, page_miss[:10])
    print("second rendering (ConstituicaoCompilado.htm): units in force found:", rok, "of", rtot)
    for m in rmiss:
        print("  not in the second rendering:", m["art"], m["path"], m["diff"][:3])
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/unit-audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("units without notes:", out["units"], "found word for word in 1988:", out["found"],
          "the rest:", Counter(m["why"] for m in out["misses"]))
    for m in out["misses"]:
        if m["why"] == "textDiffers":
            print("  differs from 1988:", m["art"], m["path"], [d for d in m["diff"][:3]])


if __name__ == "__main__":
    main()
