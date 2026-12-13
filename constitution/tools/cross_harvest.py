#!/usr/bin/env python3
"""Collect the cross-check findings two readings agree on, and the findings awaiting a third reading.

Input:  review/cross/out/<batch>.json (first reading), review/cross/review/<batch>.json (second reading: a verdict per
        finding, and findings added), review/cross/third.json (third reading of every finding the first two did not
        share: added by the second, or reported by the first and rejected by the second)
Output: data/cross-faults-reading.json (fed to tools/cross_gen.py), review/cross/third-input.json and .md (findings
        awaiting a third reading, shown blind: the finding and the words, not the other reading's verdict),
        review/cross/rejected.json (findings the reading that settled them rejected, with the reason),
        review/cross/holding-leads.json (holdings the readers recalled), review/cross/stats.json

A finding enters the list when the first reading reported it and the second confirmed it, or when the two disagreed and
a third reading confirmed it. A finding reported twice (same unit, same kind) is listed once.

    python3 tools/cross_harvest.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cross_sweep as X  # noqa: E402

ROOT = X.ROOT
C = ROOT / "review/cross"
FIELDS = ("kind", "site", "quote", "target", "explanation", "severity", "shape")


_CUR = ROOT / "data/cross-curated.json"
RECHECK = {(x["art"], x["path"], x["kind"]): x
           for x in (json.loads(_CUR.read_text(encoding="utf-8")).get("recheck", []) if _CUR.exists() else [])}


def key(f):
    return (f["site"]["art"], f["site"]["path"], f["kind"])


def load(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def main():
    batches = load(C / "batches.json", [])
    third = {(t["site"]["art"], t["site"]["path"], t["kind"]): t for t in load(C / "third.json", [])}
    out, pending, rejected, leads, disputed = [], [], [], [], []
    st = Counter()
    for b in batches:
        name = b["batch"]
        first = load(C / "out" / f"{name}.json", None)
        if first is None:
            st["batchesUnread"] += 1
            continue
        st["batchesRead"] += 1
        st["articlesRead"] += len(first.get("read", []))
        leads += [dict(h, batch=name) for h in first.get("holdings", [])]
        rev = load(C / "review" / f"{name}.json", None)
        st["firstFindings"] += len(first["faults"])
        if rev is None:
            st["batchesUnreviewed"] += 1
            continue
        st["batchesReviewed"] += 1
        for k, fd in enumerate(first["faults"]):
            v = rev["verdicts"][k]
            if v["verdict"] == "confirmed":
                st["confirmed"] += 1
                g = dict(fd)
                g.update({x: v[x] for x in FIELDS if x in v})
                rc = RECHECK.get(key(g))
                if rc is None:
                    out.append((g, name, "found by the first reading, confirmed by the second"))
                    continue
                # two readings agree, but another batch's readings judged the same question the other way: the third
                # reading settles both, so the published findings are consistent (data/cross-curated.json, recheck)
                t = third.get(key(g))
                disputed.append(dict(g, batch=name, objection=rc["why"]))
                if t is None:
                    pending.append(disputed[-1])
                elif t["verdict"] == "confirmed":
                    out.append((g, name, "found by the first reading, confirmed by the second, and by a third reading "
                                         "held to the same question as another batch"))
                else:
                    rejected.append(dict(g, batch=name, reason="confirmed by the first two readings; rejected by a third "
                                         "reading held to the same question as another batch. " + t["reason"]))
                continue
            st["rejectedBySecond"] += 1
            t = third.get(key(fd))
            disputed.append(dict(fd, batch=name, objection=v.get("reason", "")))
            if t is None:
                pending.append(disputed[-1])
            elif t["verdict"] == "confirmed":
                g = dict(fd)
                g.update({x: t[x] for x in ("explanation", "severity") if t.get(x)})
                out.append((g, name, "found by the first reading, rejected by the second, confirmed by a third"))
            else:
                rejected.append(dict(fd, batch=name, reason="rejected by the second and the third readings. " + t["reason"]))
        for a in rev.get("added", []):
            st["addedBySecond"] += 1
            t = third.get(key(a))
            disputed.append(dict(a, batch=name))
            if t is None:
                pending.append(disputed[-1])
            elif t["verdict"] == "confirmed":
                g = dict(a)
                g.update({x: t[x] for x in ("explanation", "severity") if t.get(x)})
                out.append((g, name, "added by the second reading, confirmed by a third"))
            else:
                rejected.append(dict(a, batch=name, reason="added by the second reading, rejected by the third. " + t["reason"]))
    st["thirdConfirmed"] = sum(t["verdict"] == "confirmed" for t in third.values())
    st["thirdRejected"] = sum(t["verdict"] == "rejected" for t in third.values())
    seen, faults = set(), []
    for g, name, how in out:
        if key(g) in seen:
            continue
        seen.add(key(g))
        code = "cc" if g["site"]["art"].startswith("CC:") else "penal"
        faults.append({"id": ("X-CC-" if code == "cc" else "X-P-") + hashlib.sha1("|".join(key(g)).encode()).hexdigest()[:8],
                       "code": code, "kind": g["kind"], "site": [g["site"]["art"], g["site"]["path"]], "words": g["quote"],
                       "targets": [[t["art"], t["path"], t["quote"]] for t in g["target"]],
                       "explanation": g["explanation"], "severity": g.get("severity", ""), "shape": g.get("shape", ""),
                       "batch": name, "how": how})
    (ROOT / "data/cross-faults-reading.json").write_text(json.dumps(faults, ensure_ascii=False, indent=1), encoding="utf-8")
    # the third reading's input is every finding the first two readings did not share, whether or not it is judged yet,
    # so the file stays the record third.json answers to
    agreed = {key(g) for g, _, how in out if how == "found by the first reading, confirmed by the second"}
    seenp, uniq = set(), []
    for p in disputed:
        if key(p) not in seenp and key(p) not in agreed:
            seenp.add(key(p))
            uniq.append(p)
    (C / "third-input.json").write_text(json.dumps(uniq, ensure_ascii=False, indent=1), encoding="utf-8")
    words = X.load_words()
    md = ["# Cross reading: the third reading", "",
          "Each finding below was reported by one reading of the cross-check and not by the other. Where the other "
          "reading objected, its objection is shown: weigh claim and objection against the words, and check every fact "
          "either asserts. Judge each independently, from the words, by the criteria of `review/cross/SPEC.md` (read it first; use "
          "`tools/cf_show.py` to read any unit in full). Write `review/cross/third.json`: a list with one entry per "
          "finding, in this order, `{\"site\": {\"art\", \"path\"}, \"kind\", \"verdict\": \"confirmed\" | \"rejected\", "
          "\"reason\", \"explanation\" (if confirmed: two or three plain sentences), \"severity\" (if confirmed)}`, "
          "copying site and kind exactly. Then run `python3 -I tools/cross_check.py --third` until it prints OK.", ""]
    for k, it in enumerate(uniq, 1):
        s = it["site"]
        md += [f"## {k}. {s['art']} `{s['path'] or 'caput'}`: {it['kind']}", "",
               f"- code words: {words.get((s['art'], s['path']), ('?',))[0]}", f"- quote: \"{it['quote']}\"",
               f"- claim: {it.get('explanation', '')}"] + ([f"- objection: {it['objection']}"] if it.get("objection") else [])
        for t in it.get("target", []):
            md.append(f"- constitutional unit {t['art']} `{t['path'] or 'caput'}`: {words.get((t['art'], t['path']), ('?',))[0]}")
        md.append("")
    (C / "third-input.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (C / "rejected.json").write_text(json.dumps(rejected, ensure_ascii=False, indent=1), encoding="utf-8")
    (C / "holding-leads.json").write_text(json.dumps(leads, ensure_ascii=False, indent=1), encoding="utf-8")
    st["listed"], st["pendingThird"] = len(faults), len({key(p) for p in pending} - agreed)
    (C / "stats.json").write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(st))


if __name__ == "__main__":
    main()
