#!/usr/bin/env python3
"""Lint PL nº 4/2025: apply its instructions to the Civil Code and check the result.

Input:  data/cc.json (the Code in force), data/bill/pl4.json (tools/bill_parse.py)
Output: data/bill/amended.json (the Code as the bill would leave it, and the unnumbered Livro VI),
        data/bill/lint.json (every finding of the mechanical lint, with the bill's words)

This program computes what the Lean kernel then recomputes from the same data (`BrLaw/Bill/`): the amendment itself
(`amend`), each check, and the exact list of findings. It mirrors the Lean definitions one for one; if the two
disagree, the build fails.

Semantics of an instruction, as Brazilian drafting uses it (LC 95/1998, art. 12, III): the quoted article lists its
units in order; a dotted line keeps the unit as it is; words replace it; "Revogado" revokes it. A unit of the article
the instruction does not mention stays as it is (it is listed, for reading, as `unmentioned`). An article printed with
"Revogado" in its caput and nothing else is revoked whole. An article the Code lacks is added.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refs as R  # noqa: E402
import generate as G  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CC = json.loads((ROOT / "data/cc.json").read_text(encoding="utf-8"))
VERSION = sys.argv[1] if len(sys.argv) > 1 else "filed"
SUFFIX = "" if VERSION == "filed" else "-avulso"
BILL = json.loads((ROOT / f"data/bill/pl4{SUFFIX}.json").read_text(encoding="utf-8"))
NOTE_TEXT, NOTE_REV = "Redação dada pelo PL nº 4/2025", "Revogado pelo PL nº 4/2025"


def key(num, suffix):
    """Lean: `artKeyLt`: by number, then by letters as they run (A..Z before AA..ZZ)."""
    return (num, len(suffix), suffix)


def unit_from(bu):
    if bu["body"] == "text":
        return {"path": bu["path"], "status": "inForce", "printed": bu["printed"], "words": bu["words"], "notes": [NOTE_TEXT]}
    return {"path": bu["path"], "status": "revoked", "printed": bu["printed"], "words": "", "notes": [NOTE_REV]}


def whole_revocation(ins):
    return len(ins["units"]) == 1 and ins["units"][0]["path"] == "" and ins["units"][0]["body"] == "revoked"


def apply_units(cur, ins):
    """Lean: `applyUnits`."""
    if whole_revocation(ins):
        return [dict(u, status="revoked", notes=u["notes"] + [NOTE_REV]) for u in cur]
    out = []
    for bu in ins["units"]:
        if bu["body"] == "keep":
            c = next((u for u in cur if u["path"] == bu["path"]), None)
            if c is not None:
                out.append(c)
        else:
            out.append(unit_from(bu))
    if partial(ins):
        mentioned = {bu["path"] for bu in ins["units"]}
        out += [u for u in cur if u["path"] not in mentioned]
    return sort_units(out)


def partial(ins):
    """An instruction that keeps some unit with a dotted line amends the article in part: the units it does not mention
    stay. One with no dotted line rewrites the article whole: what it does not reproduce is gone (LC 95/1998, art. 12,
    III, d: an article reordered by suppression)."""
    return any(bu["body"] == "keep" for bu in ins["units"])


def path_key(p):
    """Lean: `pathKey`: the canonical order of an article's units: the caput and its incisos, then the paragraphs."""
    out = []
    for k, s in enumerate(p.split("/") if p else []):
        if k == 0 and (s == "pu" or re.fullmatch(r"p\d+(-[A-Z])?", s)):
            base, _, let = s.partition("-")
            out += [1 if s == "pu" else int(base[1:]), (ord(let) - 64) if let else 0]
            continue
        if k == 0:
            out.append(0)
        kind, n = G.seg_of(s)
        if kind == "lettered":   # "IV-A" sorts after IV and before V
            out += [n[1], n[2]]
            continue
        out += [n, 0]
    return out or [0]


def sort_units(us):
    return sorted(us, key=lambda u: (path_key(u["path"]) if u["path"] else []))


def art_status(units):
    return "inForce" if any(u["status"] == "inForce" for u in units) else "revoked"


def new_art(ins):
    units = sort_units([unit_from(bu) for bu in ins["units"] if bu["body"] != "keep"])
    return {"label": ins["label"], "num": ins["num"], "suffix": ins["suffix"], "ordinal": ins.get("ordinal", False),
            "artDot": True, "ctx": [], "status": art_status(units), "units": units, "fromBill": "added"}


def amend(arts, instrs):
    """Lean: `mergeArts`: the Code and the instructions, both in article order, merged."""
    out, i, j = [], 0, 0
    while i < len(arts) or j < len(instrs):
        if j >= len(instrs):
            out.append(arts[i]); i += 1
        elif i >= len(arts):
            out.append(new_art(instrs[j])); j += 1
        else:
            a, ins = arts[i], instrs[j]
            if a["label"] == ins["label"]:
                units = apply_units(a["units"], ins)
                out.append(dict(a, units=units, status=art_status(units), fromBill="rewritten"))
                i += 1; j += 1
            elif key(ins["num"], ins["suffix"]) < key(a["num"], a["suffix"]):
                out.append(new_art(ins)); j += 1
            else:
                out.append(arts[i]); i += 1
    return out


def revoke(arts, revs):
    """Lean: `revokeAll`: Art. 20, XI of the bill."""
    pairs = {(r["art"], r["path"]) for r in revs}
    out = []
    labels = {l for l, _ in pairs}
    for a in arts:
        if a["label"] not in labels:
            out.append(a)
            continue
        whole = (a["label"], "") in pairs
        units = []
        for u in a["units"]:
            hit = whole or (a["label"], u["path"]) in pairs or any(
                u["path"].startswith(p + "/") for (l, p) in pairs if l == a["label"] and p)
            units.append(dict(u, status="revoked", notes=u["notes"] + [NOTE_REV]) if hit and u["status"] == "inForce" else u)
        out.append(dict(a, units=units, status=art_status(units)))
    return out


def instr_issues(arts, instrs):
    """Lean: `instrIssues`: per instruction, against the Code in force. Kinds:
    rewriteMissing  an unlettered article the Code lacks (the bill rewrites an article that does not exist)
    keepMissing     a dotted line keeps a unit the article lacks (the instruction cannot find its place)
    reusesRevoked   new words for an article or unit the Code has revoked or vetoed (LC 95/1998, art. 12, III, c)
    unmentioned     a unit of the article the instruction neither reproduces, keeps nor revokes (for reading)"""
    by = {a["label"]: a for a in arts}
    out = []
    for ins in instrs:
        a = by.get(ins["label"])
        if a is None:
            if not ins["suffix"]:
                out.append((ins["label"], "", "rewriteMissing"))
            for bu in ins["units"]:
                if bu["body"] == "keep" and bu["path"] != "…":
                    out.append((ins["label"], bu["path"], "keepMissing"))
            continue
        cur = {u["path"]: u for u in a["units"]}
        if a["status"] != "inForce" and any(bu["body"] == "text" for bu in ins["units"]) and not (
                cur.get("") and cur[""]["status"] != "inForce" and any(bu["path"] == "" and bu["body"] == "text" for bu in ins["units"])):
            # new words for an article the Code has revoked or vetoed whole, other than through its caput
            out.append((ins["label"], "", "reusesRevoked"))
        for bu in ins["units"]:
            c = cur.get(bu["path"])
            if bu["body"] == "keep" and c is None and bu["path"] != "…":
                out.append((ins["label"], bu["path"], "keepMissing"))
            if bu["body"] == "text" and c is not None and c["status"] != "inForce":
                out.append((ins["label"], bu["path"], "reusesRevoked"))
        if not whole_revocation(ins) and partial(ins):
            mentioned = {bu["path"] for bu in ins["units"]}
            for u in a["units"]:
                if u["path"] not in mentioned and u["status"] == "inForce":
                    out.append((ins["label"], u["path"], "unmentioned"))
    return out


def rev_issues(arts, instrs, revs):
    """Lean: `revIssues`: per provision Art. 20, XI revokes, against the Code (revokesAbsent: no such unit;
    revokesInactive: already revoked or vetoed), then against the bill (revokesRewritten: the same bill gives it new
    words). Both lists in the order of the revocations, which is the Code's."""
    by = {a["label"]: a for a in arts}
    ib = {i["label"]: i for i in instrs}
    code_side, bill_side = [], []
    for r in revs:
        a = by.get(r["art"])
        u = next((u for u in a["units"] if u["path"] == r["path"]), None) if a else None
        if u is None:
            code_side.append((r["art"], r["path"], "revokesAbsent"))
        elif u["status"] != "inForce":
            code_side.append((r["art"], r["path"], "revokesInactive"))
        ins = ib.get(r["art"])
        if ins and any(bu["path"] == r["path"] and bu["body"] == "text" for bu in ins["units"]):
            bill_side.append((r["art"], r["path"], "revokesRewritten"))
    return code_side + bill_side


def rev_key(r):
    m = re.fullmatch(r"(\d\.\d{3}|\d{1,3})(?:-([A-Z]{1,2}))?", r["art"])
    return key(int(m.group(1).replace(".", "")), m.group(2) or "")


def inline_vs_list(instrs, revs):
    """Revocations the bill states inline ("Art. 222. Revogado.") but not in Art. 20, XI, and the reverse for
    articles the bill also rewrites. Both lists should name the same provisions."""
    listed = {(r["art"], r["path"]) for r in revs}
    inline = {(i["label"], bu["path"]) for i in instrs for bu in i["units"] if bu["body"] == "revoked"}
    return sorted(inline - listed), sorted(p for p in listed - inline if any(i["label"] == p[0] for i in instrs))


def main():
    arts = CC["articles"]
    instrs = BILL["instructions"]
    if [key(i["num"], i["suffix"]) for i in instrs] != sorted(key(i["num"], i["suffix"]) for i in instrs):
        bad = [(a["label"], b["label"]) for a, b in zip(instrs, instrs[1:]) if key(a["num"], a["suffix"]) >= key(b["num"], b["suffix"])]
        print("instructions out of article order:", bad, file=sys.stderr)
    revs = sorted((r for r in BILL["revocations"] if not r.get("unparsed")), key=rev_key)
    amended = revoke(amend(arts, instrs), revs)
    lvi = [{"label": u["label"], "num": 0, "suffix": "", "ordinal": False, "artDot": True, "ctx": ["LIVRO VI"],
            "status": "inForce", "units": [unit_from(bu) for bu in u["units"] if bu["body"] != "keep"], "fromBill": "unnumbered"}
           for u in BILL["unnumbered"]]
    # references over the amended Code and Livro VI, read by the same finder as the Code in force; only citing units in
    # force count (a unit the bill revokes keeps its words in the data, but cites nothing any more)
    full = {"articles": amended + lvi}
    refs = R.finalize(R.find_refs(full), full, strict=False)
    cur_refs = json.loads((ROOT / "data/refs.json").read_text(encoding="utf-8"))
    cur_by = {}
    for r in cur_refs:
        cur_by.setdefault((r["site"]["art"], r["site"]["path"], r["words"]), []).extend(
            (t["art"], t["path"]) for t in r["targets"] if t.get("path") is not None)
    cur_bad = {(b[0], b[1]) for b in json.loads((ROOT / "results/structure.json").read_text(encoding="utf-8"))["refsBad"]}
    pos = {a["label"]: i for i, a in enumerate(full["articles"])}
    bad, shifted, checked, every = [], [], 0, []
    for r in refs:
        if r["form"] == "external":
            continue
        site = full["articles"][pos[r["site"]["art"]]]
        su = next(u for u in site["units"] if u["path"] == r["site"]["path"])
        if su["status"] != "inForce":
            continue
        new_site = NOTE_TEXT in su["notes"] or site.get("fromBill") in ("added", "unnumbered")
        key3 = (r["site"]["art"], r["site"]["path"], r["words"])
        if not new_site and r["form"] in ("previousArticle", "nextArticle", "previousArticles", "nextArticles") \
                and key3 in cur_by:
            now = [(t["art"], t["path"]) for t in r["targets"] if t.get("path") is not None]
            if sorted(set(now)) != sorted(set(cur_by[key3])):
                shifted.append({"site": [r["site"]["art"], r["site"]["path"]], "words": r["words"], "form": r["form"],
                                "before": cur_by[key3], "after": now, "context": r["context"]})
        for t in r["targets"]:
            if t.get("path") is None or t.get("art") is None:
                continue
            checked += 1
            ta = full["articles"][pos[t["art"]]] if t["art"] in pos else None
            tu = next((u for u in ta["units"] if u["path"] == t["path"]), None) if ta else None
            ok = tu is not None and tu["status"] == "inForce"
            every.append({"site": [r["site"]["art"], r["site"]["path"]], "dst": [t["art"], t["path"]],
                          "form": r["form"], "words": r["words"], "ok": ok})
            if ok:
                continue
            sk = r["site"]["art"] + ":" + r["site"]["path"]
            cls = "billText" if new_site else ("preExisting" if (sk, t["art"] + ":" + t["path"]) in cur_bad else "brokenByBill")
            bad.append({"site": [r["site"]["art"], r["site"]["path"]], "target": [t["art"], t["path"]],
                        "words": r["words"], "form": r["form"], "context": r["context"], "class": cls,
                        "targetState": "absent" if tu is None else tu["status"]})
    ii = instr_issues(arts, instrs)
    ri = rev_issues(arts, instrs, revs)
    inl, lst = inline_vs_list(instrs, revs)
    num = {
        "seqFaults": G_seq(amended), "gaps": [g for a in amended for g in G.gaps_in(a)],
        "dups": [d for a in amended + lvi for d in G.dups_in(a)],
        "badSegs": [d for a in amended + lvi for d in G.bad_segs_in(a)],
        "gapsLivroVI": [g for a in lvi for g in G.gaps_in(a)],
        "loneParagraphs": [a["label"] for a in amended + lvi if any(u["path"] == "p1" for u in a["units"]) and not any(u["path"] == "p2" for u in a["units"])],
        "uniqueBesideNumbered": [a["label"] for a in amended + lvi if any(u["path"] == "pu" for u in a["units"]) and any(re.fullmatch(r"p\d+", u["path"]) for u in a["units"])],
    }
    unnumbered_list = [{"label": u["label"], "printed": u["printed"], "words": u["units"][0]["words"][:120]} for u in BILL["unnumbered"]]
    designations = [{"label": i["label"], "printed": i["printed"]} for i in instrs
                    if not re.fullmatch(r"Art\. (\d\.\d{3}|\d{1,3})(º|\.|-[A-Z]{1,2}\.|º-[A-Z]{1,2}\.)?", i["printed"])
                    and not all(bu["body"] == "keep" for bu in i["units"][:1])]
    lint = {
        "instructions": len(instrs), "rewritten": sum(1 for a in amended if a.get("fromBill") == "rewritten"),
        "added": sum(1 for a in amended if a.get("fromBill") == "added"), "unnumbered": len(lvi),
        "revocations": len(revs),
        "instrIssues": [{"art": a, "path": p, "kind": k} for a, p, k in ii],
        "revIssues": [{"art": a, "path": p, "kind": k} for a, p, k in ri],
        "revokedInlineNotListed": inl, "listedButNotRevokedInline": lst,
        "numbering": num, "designations": designations, "unnumberedArticles": unnumbered_list, "refsFailing": bad, "refsShifted": shifted,
        "refsChecked": checked,
    }
    (ROOT / f"data/bill/amended{SUFFIX}.json").write_text(json.dumps({"articles": amended, "livroVI": lvi}, ensure_ascii=False, indent=0), encoding="utf-8")
    (ROOT / f"data/bill/refs{SUFFIX}.json").write_text(json.dumps(every, ensure_ascii=False, indent=0), encoding="utf-8")
    (ROOT / f"data/bill/lint{SUFFIX}.json").write_text(json.dumps(lint, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("rewritten", lint["rewritten"], "added", lint["added"], "unnumbered", lint["unnumbered"], "revocations", len(revs))
    print("instruction issues", Counter(k for _, _, k in ii))
    print("revocation issues", Counter(k for _, _, k in ri))
    print("inline-not-listed", len(inl), "listed-not-inline (rewritten articles)", len(lst))
    print("numbering", {k: len(v) for k, v in num.items()})
    print("designations", len(designations))
    print("refs checked", lint["refsChecked"], "failing", Counter(b["class"] for b in bad), "shifted", len(shifted))


def G_seq(arts):
    out = []
    for a, b in zip(arts, arts[1:]):
        if not ((b["num"] == a["num"] + 1 and b["suffix"] == "") or (b["num"] == a["num"] and b["suffix"] == G.next_suffix(a["suffix"]))):
            out.append((a["label"], b["label"]))
    return out


if __name__ == "__main__":
    main()
