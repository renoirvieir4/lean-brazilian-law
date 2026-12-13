#!/usr/bin/env python3
"""Turn the second readers' corrections of machine-read citations (review/rules/review/batch-NN.json, "citations" with
verdict "wrong") into data/refs-overrides.json, for tools/refs_corpus.py to apply.

A correction is applied when its citation is still read as the reader saw it (the citation reader improved since some
batches were read: a correction the program now gets right on its own is dropped), when its "should" names units of the
corpus ("CF:153 p2/I", "CF:43 p2/IV and CF:43 p2/III", "CF:155 I (ITCMD)"), and when its site and words match exactly
one citation. Everything else is listed for a person to judge (results/citation-corrections.json).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNIT = re.compile(r"\b((?:CF|ADCT|ECR?\d+):[0-9]+(?:\.[0-9]{3})?(?:-[A-Z]{1,2})?|(?:ECR?\d+):único)(?:\s+((?:caput|p\d+(?:-[A-Z])?|pu|[IVXLC]+(?:-[A-Z])?|[a-z])(?:/(?:p\d+|pu|[IVXLC]+(?:-[A-Z])?|[a-z]|\d+))*))?")


def main():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    have = {(i["id"] + ":" + a["label"], u["path"]) for i in corpus["instruments"] for a in i["articles"] for u in a["units"]}
    refs = json.loads((ROOT / "data/refs.json").read_text(encoding="utf-8"))
    exf = ROOT / "data/refs-overrides-excluded.json"
    excluded = {(e["siteArticle"], e["sitePath"]): e["reason"] for e in (json.loads(exf.read_text(encoding="utf-8")) if exf.exists() else [])}
    out, report = [], []
    for f in sorted((ROOT / "review/rules/review").glob("batch-*.json")):
        log = json.loads(f.read_text(encoding="utf-8"))
        for c in log.get("citations", []):
            if c.get("verdict") != "wrong":
                continue
            should = str(c.get("should", ""))
            tg = []
            for m in UNIT.finditer(should):
                path = "" if (m.group(2) or "caput") == "caput" else m.group(2)
                tg.append({"article": m.group(1), "path": path})
            hits = [r for r in refs if r["site"] == {"art": c.get("art"), "path": c.get("path", "")} and
                    (r["words"] == c.get("citation") or c.get("citation", "\0") in r["words"] or r["words"] in c.get("citation", ""))]
            status = ""
            if not tg and re.search(r"extern|\bLei\b|Decreto", should, re.I) and len(hits) == 1:
                if hits[0]["form"] != "external":
                    out.append({"siteArticle": c["art"], "sitePath": c.get("path", ""), "citation": hits[0]["words"], "targets": [],
                                "external": re.sub(r"^\s*external:?\s*", "", should)[:80], "source": f"second reading, {f.stem}",
                                "note": should})
                    status = "applied (external)"
                else:
                    status = "already read right"
            elif not tg or not all((t["article"], t["path"]) in have for t in tg):
                status = "should does not name units of the corpus"
            elif len(hits) != 1:
                status = f"matches {len(hits)} citations"
            elif hits[0]["words"] != c.get("citation") and len(c.get("citation", "")) < len(hits[0]["words"]) and \
                    hits[0]["form"] == "explicit" and len(hits[0]["targets"]) > len(tg):
                status = "partial: the correction names part of a longer citation; not applied"
            elif (c["art"], c.get("path", "")) in excluded:
                status = "excluded: " + excluded[(c["art"], c.get("path", ""))]
            else:
                now = sorted((t.get("art"), t.get("path")) for t in hits[0]["targets"])
                want = sorted((t["article"], t["path"]) for t in tg)
                if now == want or set(want) <= set(now):
                    # the program now reads at least what the reader wanted (a correction may name only the part
                    # that was wrong)
                    status = "already read right"
                else:
                    out.append({"siteArticle": c["art"], "sitePath": c.get("path", ""), "citation": hits[0]["words"],
                                "targets": tg, "form": "explicit" if hits[0]["form"] in ("sameArticle", "possessive") and
                                any(t["article"].split(":")[0] != c["art"].split(":")[0] or t["article"] != c["art"] for t in tg)
                                else hits[0]["form"], "source": f"second reading, {f.stem}", "note": should})
                    status = "applied"
            report.append({**c, "batch": f.stem, "status": status})
    # one override per citation
    seen, uniq = set(), []
    for o in out:
        k = (o["siteArticle"], o["sitePath"], o["citation"])
        if k not in seen:
            seen.add(k)
            uniq.append(o)
    (ROOT / "data/refs-overrides.json").write_text(json.dumps(uniq, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/citation-corrections.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(uniq), "overrides;", Counter(r["status"] for r in report))


if __name__ == "__main__":
    main()
