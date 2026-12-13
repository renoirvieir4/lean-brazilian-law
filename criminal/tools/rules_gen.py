#!/usr/bin/env python3
"""Write the rules layer (review/rules/out/<INS>_<number>.json, after review) as Lean, one module per batch.

Output: BrPenal/Rules/BNN.lean, BrPenal/Rules.lean, results/rules.jsonl, results/rules-summary.json

Per batch, the kernel proves: every item sits on a unit in force; every quote occurs word for word in its unit's
words; every cited provision exists; an item with no rules says why; and the items cover every unit in force with
words of the batch's articles, in order (`covers`).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402

ROOT = G.ROOT
BATCHES = json.loads((ROOT / "review/rules/batches.json").read_text(encoding="utf-8"))
OUT = ROOT / "review/rules/out"
lstr, loc = G.lstr, G.loc


def live(u):
    return u["status"] == "inForce" and not all(c in " .;:," for c in u["words"]) and not re.fullmatch(r"pena\d*", u["path"].split("/")[-1])


def norm_lean(r):
    refs = ", ".join(loc(x["art"], x["path"])[0] for x in r.get("refs", []))
    return ("{ kind := .%s, who := %s,\n        what := %s,\n        cond := [%s], exc := [%s],\n"
            "        when := %s, amt := %s, scope := %s,\n        refs := [%s],\n        quote := %s }") % (
        r["kind"], lstr(r["who"]), lstr(r["what"]), ", ".join(lstr(c) for c in r.get("cond", [])),
        ", ".join(lstr(c) for c in r.get("exc", [])), lstr(r.get("when", "")), lstr(r.get("amt", "")),
        lstr(r.get("scope", "")), refs, lstr(r["quote"]))


def main(only=None):
    (ROOT / "BrPenal/Rules").mkdir(parents=True, exist_ok=True)
    mods, rows, kinds = [], [], Counter()
    missing = []
    for b in BATCHES:
        nn = b["batch"]
        if only and nn not in only:
            if (ROOT / f"BrPenal/Rules/B{nn}.lean").exists():
                mods.append(nn)
            continue
        items, arts = [], []
        ok = True
        for lab in b["articles"]:
            a = G.ARTS[G.POS[lab]]
            lv = [u for u in a["units"] if live(u)]
            if not lv:
                continue
            arts.append(G.POS[lab])
            f = OUT / (lab.replace(":", "_") + ".json")
            if not f.exists():
                missing.append(lab)
                ok = False
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            by = {u["path"]: u for u in d["units"]}
            for u in lv:
                e = by.get(u["path"])
                if e is None:
                    missing.append(f"{lab}:{u['path']}")
                    ok = False
                    continue
                rules = e.get("rules") or []
                for r in rules:
                    kinds[r["kind"]] += 1
                    rows.append({"art": lab, "path": u["path"], **r})
                items.append("  { loc := %s,\n    rules := [%s],\n    note := %s }" % (
                    loc(lab, u["path"])[0], ("\n      " + ",\n      ".join(norm_lean(r) for r in rules)) if rules else "",
                    lstr(e.get("note", "") or "")))
        if not ok:
            print(f"batch {nn}: incomplete, not written", file=sys.stderr)
            continue
        body = [G.HEADER.replace("tools/generate.py from data/corpus.json", "tools/rules_gen.py from review/rules/out (rules layer, batch %s)" % nn),
                "import BrPenal.Corpus\nimport BrPenal.Kernel.Norm\n\nset_option maxRecDepth 100000\n",
                "/-! Rules layer, batch %s: arts. %s to %s. -/\n" % (nn, b["first"], b["last"]),
                "namespace BrPenal.Rules.B%s\n\nopen BrPenal\n" % nn,
                "def arts : List Nat := [%s]\n" % ", ".join(map(str, arts)),
                "def items : List Item := [\n" + ",\n".join(items) + "]\n",
                "theorem items_ok : items.all (Item.ok corpus) = true := by decide +kernel\n",
                "theorem items_cover : covers corpus arts items = true := by decide +kernel\n",
                "end BrPenal.Rules.B%s\n" % nn]
        (ROOT / f"BrPenal/Rules/B{nn}.lean").write_text("\n".join(body), encoding="utf-8")
        mods.append(nn)
    ms = sorted(set(mods))
    (ROOT / "BrPenal/Rules.lean").write_text(G.HEADER + "\n".join(f"import BrPenal.Rules.B{n}" for n in ms) + "\n\nnamespace BrPenal.Rules\nopen BrPenal\n\n"
                                           "/-- Every item of the rules layer, in the corpus's order. -/\ndef allItems : List Item := "
                                           + " ++ ".join(f"B{n}.items" for n in ms) + "\n\nend BrPenal.Rules\n", encoding="utf-8")
    if not only:
        with open(ROOT / "results/rules.jsonl", "w", encoding="utf-8") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        (ROOT / "results/rules-summary.json").write_text(json.dumps({"rules": len(rows), "byKind": kinds}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written:", sorted(set(mods)), "rules:", len(rows), "missing:", missing[:10], file=sys.stderr)


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
