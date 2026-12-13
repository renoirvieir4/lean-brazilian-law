#!/usr/bin/env python3
"""Audit the parser against the official originals: is every unannotated unit the enacted text?

A unit with no amendment note should carry the words of the instrument as enacted. This reads each such unit of the
Criminal Code, Lei 8.137/1990 and Lei 1.521/1951 and looks for its words in the original publication (accents, case and
punctuation ignored, in 50-character pieces, so spelling reforms do not count as differences):

* the Criminal Code's General Part (arts. 1 to 120) in Lei nº 7.209/1984, which rewrote it whole;
* its Special Part in the DOU text of 1940 (Câmara dos Deputados, Legislação Informatizada);
* Leis 8.137 and 1.521 in their DOU text.

Each unit not found is sorted by what explains the difference, read from the two texts:
  fineAmount   the original names a fine amount (réis, cruzeiros) that the compilation dropped, as Lei nº 7.209/1984,
               art. 2º ordered (the penalty line is otherwise the same)
  figures      the compilation writes a figure in digits and words where the original has words only
  laterLaw     another unit of the same article carries a later law's note: this one came with it, unannotated
  spelling     single letters or hyphens differ: the spelling reforms of 1943 and 1971 ("destroe" / "destrói")
  textDiffers  the compilation's words differ from the original with no note of a law that changed them; listed with
               the difference, for a reader (a fault only where the reading confirmed one)

Output: results/unit-audit.json
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_faults as VF  # noqa: E402

ROOT = VF.ROOT


def loose(t):
    t = unicodedata.normalize("NFD", VF.norm(t))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def main():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    src = {k: loose(VF.text_of(VF.S2 / v)) for k, v in
           {"CPgeneral": "l7209.htm", "CP": "cp1940-original.html", "L8137": "l8137-original.html", "L1521": "l1521-original.html"}.items()}
    out = {"units": {}, "found": {}, "misses": []}
    for ins in ("CP", "L8137", "L1521"):
        I = next(i for i in corpus["instruments"] if i["id"] == ins)
        tot = ok = 0
        cursor = {}
        for a in I["articles"]:
            full = src["CPgeneral" if ins == "CP" and a["num"] <= 120 else ins]
            # the article's own stretch of the original: from its heading ("art 175 ") to the next article's
            key = "CPgeneral" if ins == "CP" and a["num"] <= 120 else ins
            m = re.compile(r"\bart %d (?!\d)" % a["num"]).search(full, cursor.get(key, 0))
            if m and not a["suffix"]:
                n2 = re.compile(r"\bart %d (?!\d)" % (a["num"] + 1)).search(full, m.end())
                t = full[m.start(): n2.start() if n2 else m.start() + 6000]
                cursor[key] = m.start()
            else:
                t = full
            later = any(u["notes"] and re.search(r"Reda|Inclu", " ".join(u["notes"])) for u in a["units"])
            for u in a["units"]:
                if u["notes"] or u["status"] != "inForce" or not u["words"].strip():
                    continue
                tot += 1
                w = loose(u["words"])
                pieces = [w[k:k + 50] for k in range(0, len(w), 50) if len(w[k:k + 50]) > 12]
                if all(p in t for p in pieces):
                    ok += 1
                    continue
                # anchor on the first piece of the unit that the original has, then compare the whole unit there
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
                    ops = ops[:-1]  # the original goes on past the unit: not a difference
                diffs = [(w[a1:a2], orig[b1:b2]) for op, a1, a2, b1, b2 in ops if op != "equal"]
                if re.search(r"\b(reis|contos|cruzeiros)\b", orig) and re.search(r"\bmulta\b", w):
                    why = "fineAmount"
                elif diffs and all(re.fullmatch(r"\s*\d+\s*", d[0]) or re.fullmatch(r"\s*", d[0]) for d in diffs[:3]):
                    why = "figures"
                elif diffs and all(len(d[0]) <= 1 and len(d[1]) <= 1 for d in diffs):
                    why = "spelling"  # one letter or a hyphen: the spelling reforms of 1943 and 1971 ("destroe" / "destrói")
                elif later:
                    why = "laterLaw"
                else:
                    why = "textDiffers"
                out["misses"].append({"art": ins + ":" + a["label"], "path": u["path"], "why": why, "words": u["words"],
                                      "diff": diffs[:6]})
        out["units"][ins], out["found"][ins] = tot, ok
    # the parser's own fidelity: every unit's words, as read, occur in the page they were read from
    page_total = page_ok = 0
    page_miss = []
    for I in corpus["instruments"]:
        page = loose(VF.text_of(ROOT / I["source"]["file"]))
        page_nv = re.sub(r" vetado ", " ", page)  # a word vetoed inside a sentence: "(Vetado)", moved to the unit's notes
        for a in I["articles"]:
            for u in a["units"]:
                if not u["words"].strip():
                    continue
                page_total += 1
                w = loose(u["words"])
                pieces = [w[k:k + 50] for k in range(0, len(w), 50) if len(w[k:k + 50]) > 12] or [w]
                if all(p in page for p in pieces) or (any("etado" in n for n in u["notes"]) and all(p in page_nv for p in pieces)):
                    page_ok += 1
                else:
                    page_miss.append((I["id"] + ":" + a["label"], u["path"]))
    out["page"] = {"units": page_total, "found": page_ok, "missing": page_miss}
    print("parser fidelity: units whose words occur in the page read:", page_ok, "of", page_total, page_miss[:10])
    (ROOT / "results/unit-audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("units without notes:", out["units"], "found word for word:", out["found"],
          "the rest:", Counter(m["why"] for m in out["misses"]))
    for m in out["misses"]:
        if m["why"] == "textDiffers":
            print("  differs:", m["art"], m["path"], [d for d in m["diff"][:3]])


if __name__ == "__main__":
    main()
