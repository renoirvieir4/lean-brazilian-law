#!/usr/bin/env python3
"""Cut the Code into encoding batches at chapter boundaries and write each batch's input.

Output: review/rules/batches.json and review/rules/input/batch-NN.md
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CC = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
REFS = json.loads((ROOT / "data/refs.json").read_text(encoding="utf-8"))
OUTDIR = ROOT / "review/rules/input"
TARGET = 300  # in-force units per batch, about


def live_units(a):
    return [u for u in a["units"] if u["status"] == "inForce" and u["words"].strip()]


def chapter_key(a):
    return tuple((c["head"], c["title"]) for c in a["ctx"] if c["level"] in ("parte", "livro", "titulo", "subtitulo", "capitulo"))


def main():
    arts = CC["articles"]
    # group consecutive articles of one chapter
    groups = []
    for a in arts:
        k = chapter_key(a)
        if groups and groups[-1]["key"] == k:
            groups[-1]["arts"].append(a)
        else:
            groups.append({"key": k, "arts": [a]})
    batches, cur = [], []
    for g in groups:
        n = sum(len(live_units(a)) for a in g["arts"])
        if cur and sum(len(live_units(a)) for a in cur) + n > TARGET * 1.25:
            batches.append(cur)
            cur = []
        cur.extend(g["arts"])
    if cur:
        batches.append(cur)
    refs_by_site = {}
    for r in REFS:
        refs_by_site.setdefault((r["site"]["art"], r["site"]["path"]), []).append(r)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    meta = []
    for i, b in enumerate(batches, 1):
        nn = f"{i:02d}"
        lines = [f"# Batch {nn}: arts. {b[0]['label']} to {b[-1]['label']}", ""]
        prev_ctx = None
        for a in b:
            ctx = " / ".join((c["head"] + " " + c["title"]).strip() for c in a["ctx"])
            if ctx != prev_ctx:
                lines += [f"## {ctx}", ""]
                prev_ctx = ctx
            lines.append(f"### Art. {a['label']}  (status: {a['status']})")
            for u in a["units"]:
                st = u["status"]
                notes = "; ".join(u["notes"]) if u["notes"] else ""
                lines.append(f"- path `{u['path']!r}` [{u['kind']}, {st}]" + (f"  notes: {notes}" if notes else ""))
                lines.append(f"  words: {u['words']}")
                for r in refs_by_site.get((a["label"], u["path"]), []):
                    if r["form"] == "external":
                        lines.append(f"  citation: \"{r['words']}\" -> another law ({r['external']})")
                    else:
                        tg = ", ".join(f"{t['art']}/{t['path']!r}" for t in r["targets"] if t.get("path") is not None) or "(unresolved)"
                        lines.append(f"  citation: \"{r['words']}\" -> {tg}")
            lines.append("")
        (OUTDIR / f"batch-{nn}.md").write_text("\n".join(lines), encoding="utf-8")
        meta.append({
            "batch": nn, "first": b[0]["label"], "last": b[-1]["label"],
            "articles": [a["label"] for a in b],
            "liveUnits": sum(len(live_units(a)) for a in b),
            "chars": sum(len(u["words"]) for a in b for u in a["units"]),
        })
    (ROOT / "review/rules/batches.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    for m in meta:
        print(m["batch"], m["first"], m["last"], len(m["articles"]), m["liveUnits"], m["chars"])


if __name__ == "__main__":
    main()
