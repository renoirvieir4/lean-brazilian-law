#!/usr/bin/env python3
"""Find the cross-references in the words of the corpus and resolve them, inside each law and across laws.

Input:  data/corpus.json (tools/parse.py), data/refs-overrides.json (corrections of the second reading, if any)
Output: data/refs.json

The citation patterns are those of the Civil Code project (tools/refs.py, `find_refs`), run over each instrument in
turn. A citation that names another instrument of the corpus ("art. 100 do Decreto-Lei nº 2.848, de 1940 - Código
Penal", "art. 25 da Lei nº 7.492") is resolved into that instrument; one that names a law outside the corpus stays
external and is not checked. Words that an article quotes as the new text of another law ("O art. 288 do Código
Penal passa a vigorar com a seguinte redação: 'Art. 288. ...'") are not read for citations: they belong to the
amended law.

Labels are qualified by instrument: "CP:121", "L9613:1". Whether a target exists and is in force is decided by the
kernel (BrPenal/Refs.lean), not here.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refs as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# how each instrument of the corpus is named in another's words
NAMES = [
    ("CPP", r"C[óo]digo\s+de\s+Processo\s+Penal|Decreto-Lei\s*n?\s*[º°o.]?\s*3\.?689"),
    ("CP", r"C[óo]digo\s+Penal|Decreto-Lei\s*n?\s*[º°o.]?\s*2\.?848"),
    ("L7492", r"Lei\s*n?\s*[º°o.]?\s*7\.?492"),
    ("L9613", r"Lei\s*n?\s*[º°o.]?\s*9\.?613"),
    ("L8137", r"Lei\s*n?\s*[º°o.]?\s*8\.?137"),
    ("L6385", r"Lei\s*n?\s*[º°o.]?\s*6\.?385"),
    ("L12850", r"Lei\s*n?\s*[º°o.]?\s*12\.?850"),
    ("L8176", r"Lei\s*n?\s*[º°o.]?\s*8\.?176"),
    ("L1521", r"Lei\s*n?\s*[º°o.]?\s*1\.?521"),
    ("L4729", r"Lei\s*n?\s*[º°o.]?\s*4\.?729"),
    ("L12846", r"Lei\s*n?\s*[º°o.]?\s*12\.?846"),
    ("L9099", r"Lei\s*n?\s*[º°o.]?\s*9\.?099"),
]


def instrument_named(name):
    for k, pat in NAMES:
        if re.match(r"^(?:" + pat + r")", name.strip(), re.I):
            return k
    return None


QUOTE_RE = re.compile(r"[“\"](?:\s*[A-ZÀ-Ú][^“”\"]{0,80})?\s*(?:Art\.|§|Pena|Par[áa]grafo)[^“”\"]*[”\"]?")


def mask_quotes(w):
    """Blank out text quoted as another law's new wording, keeping positions."""
    if not re.search(r"seguinte[s]? reda[çc][ãa]o|pelos seguintes|acrescid|acrescentad|passa(m)? a vigorar|substituam-se", w, re.I):
        return w
    i = min([k for k in (w.find("“"), w.find('"')) if k >= 0] or [len(w)])
    return w[:i] + " " * (len(w) - i)


GAP_RE = re.compile(r"^[\s,;]*(?:e\s+)?(?:(?:n|d)[oa]s?\s+|a[os]?\s+|respectiv[oa]s\s+)?$", re.I)
REVOKE_RE = re.compile(r"^(?:Revoga(?:m)?-se|Ficam?\s+revogad|Revoga\b|São\s+revogad|Fica\s+revogad)", re.I)


def fix_chains(out, corpus):
    """Readings the pattern finder makes one citation at a time, corrected over the whole unit.

    * A list of citations joined by connectives ("no caput e nos §§ 1º e 2º do art. 240, no caput e no parágrafo
      único do art. 241, ... e no § 1º do art. 244-A da Lei nº 8.069") takes the law named at its end, for every
      item: when the last is external, all are.
    * A bare "caput" or § joined by "e" to a citation of an article ("no caput e no § 1º do art. 180") is that
      article's, not the citing one's.
    * "seus arts. 86 a 88" after a citation of another law is that law's.
    * A clause that revokes ("Revogam-se ...", "Ficam revogados ...") cites what it revokes: those citations are kept,
      with the form `revocation`, and not checked (a revoked target is what they mean).
    """
    words = {}
    for ins in corpus["instruments"]:
        for a in ins["articles"]:
            for u in a["units"]:
                words[(ins["id"] + ":" + a["label"], u["path"])] = u["words"]
    by_unit = {}
    for r in out:
        by_unit.setdefault((r["site"]["art"], r["site"]["path"]), []).append(r)
    for key, rs in by_unit.items():
        w = words.get(key, "")
        rs.sort(key=lambda r: r["start"])
        if REVOKE_RE.match(w):
            for r in rs:
                if r["form"] != "external":
                    r["form"], r["note"] = "revocation", "a revoking clause cites what it revokes"
            continue
        # chains
        groups, cur = [], [rs[0]] if rs else []
        for a, b in zip(rs, rs[1:]):
            if GAP_RE.match(w[a["end"]:b["start"]]):
                cur.append(b)
            else:
                groups.append(cur)
                cur = [b]
        if cur:
            groups.append(cur)
        for g in groups:
            last = g[-1]
            if last["form"] == "external" and len(g) > 1:
                for r in g[:-1]:
                    if r["form"] != "external":
                        r["form"], r["targets"], r["external"] = "external", [], last["external"]
                        r["note"] = "part of a list of citations of " + (last["external"] or "another law")
            for a, b in zip(g, g[1:]):
                if a["form"] == "sameArticle" and b["form"] == "explicit" and b["targets"] and \
                        re.match(r"^\s*e\s+(?:n|d)?[oa]s?\s*$", w[a["end"]:b["start"]]):
                    owner = b["targets"][-1]["art"]
                    a["targets"] = [dict(t, art=owner) for t in a["targets"]]
                    a["form"], a["note"] = "contextual", "shares the article cited right after it"
        for r in rs:
            # "art. 2º da lei que institui o marco legal ...", "Artigo 4 da Convenção sobre ...": another instrument,
            # named in lower case or by a word the pattern finder does not know
            tail = w[r["end"]:r["end"] + 80]
            if r["form"] in ("explicit", "sameArticle") and not r.get("crossInstrument") and \
                    re.match(r"^[\s,]*(?:d[ao]s?|n[ao]s?)\s+(?:lei|leis|decreto|conven[çc][ãa]o|tratado|medida provis[óo]ria)\b", tail, re.I) and \
                    not re.match(r"^[\s,]*(?:d[ao]s?|n[ao]s?)\s+(?:lei|leis)\s+(?:n?[º°o.]?\s*)?$", tail, re.I):
                r["form"], r["targets"], r["external"] = "external", [], re.sub(r"^[\s,]*(?:d[ao]s?|n[ao]s?)\s+", "", tail).split(";")[0][:70]
                r["note"] = "cites another instrument, named after the citation"
                continue
            if r["form"] == "explicit" and re.search(r"\bseus?\s+$|\bsuas?\s+$", w[max(0, r["start"] - 8):r["start"]]):
                prior = [x for x in rs if x["form"] == "external" and x["end"] <= r["start"]]
                named = re.search(r"(Lei\s+n[ºo°]?\s*[\d.]+[^;]*?|Decreto[^;]*?)(?:,|$)", w[:r["start"]])
                if prior or named:
                    r["form"], r["targets"] = "external", []
                    r["external"] = prior[-1]["external"] if prior else named.group(1)
                    r["note"] = "'seus arts.': the law named before it"
    return out


def main():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    by_ins = {ins["id"]: ins for ins in corpus["instruments"]}
    labels = {ins["id"]: {a["label"] for a in ins["articles"]} for ins in corpus["instruments"]}
    out = []
    for ins in corpus["instruments"]:
        arts = json.loads(json.dumps(ins["articles"]))
        for a in arts:
            for u in a["units"]:
                u["words"] = mask_quotes(u["words"])
        found = R.find_refs({"articles": arts})
        for r in found:
            r["site"] = {"art": ins["id"] + ":" + r["site"]["art"], "path": r["site"]["path"]}
            r["words"] = r["words"].strip()
            if r["form"] == "external":
                k = instrument_named(r["external"] or "")
                if k is None or k == ins["id"] and False:
                    out.append(r)
                    continue
                # re-read the citation's targets as internal to instrument k
                inner = R.find_refs({"articles": [{"label": "X", "units": [{"path": "", "words": r["words"]}]}]})
                tg = [t for x in inner if x["form"] == "explicit" for t in x["targets"]]
                if not tg:
                    out.append(r)
                    continue
                missing = [t for t in tg if t["art"] not in labels[k]]
                if by_ins[k]["excerpt"] and missing:
                    r["note"] = "cites %s outside the excerpt of the corpus" % k
                    out.append(r)
                    continue
                r["form"] = "explicit"
                r["crossInstrument"] = k
                r["targets"] = [dict(t, art=k + ":" + t["art"]) for t in tg]
                out.append(r)
                continue
            if ins["excerpt"] and any(t.get("art") and t["art"] not in labels[ins["id"]] for t in r["targets"]):
                r["form"], r["external"] = "external", ins["id"] + " (outside the excerpt)"
                out.append(r)
                continue
            for t in r["targets"]:
                if t.get("art"):
                    t["art"] = ins["id"] + ":" + t["art"]
            out.append(r)
    out = fix_chains(out, corpus)
    # resolve incisos cited with no container, as tools/refs.py does
    arts_by = {ins["id"] + ":" + a["label"]: a for ins in corpus["instruments"] for a in ins["articles"]}
    for r in out:
        for t in r["targets"]:
            if t.get("implicitContainer") and t.get("art") in arts_by:
                got = R.resolve_path(arts_by[t["art"]], t["path"], True)
                if got is not None and got != t["path"]:
                    t["readAs"], t["path"] = t["path"], got
    ovf = ROOT / "data/refs-overrides.json"
    if ovf.exists():
        for o in json.loads(ovf.read_text(encoding="utf-8")):
            hit = [r for r in out if r["site"] == {"art": o["siteArticle"], "path": o["sitePath"]} and r["words"] == o["citation"]]
            if len(hit) != 1:
                sys.exit(f"override does not match exactly one citation: {o}")
            if o.get("external"):
                hit[0]["form"], hit[0]["targets"], hit[0]["external"] = "external", [], o["external"]
            else:
                hit[0]["targets"] = [{"art": t["article"], "path": t["path"]} for t in o["targets"]]
                hit[0]["form"] = o.get("form", hit[0]["form"])
            hit[0]["readBy"], hit[0]["note"] = o["source"], o["note"]
    (ROOT / "data/refs.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    internal = [r for r in out if r["form"] != "external"]
    cross = [r for r in internal if r.get("crossInstrument")]
    print(f"citations {len(out)}  internal {len(internal)} (across laws {len(cross)})  external {len(out) - len(internal)}  "
          f"targets {sum(len(r['targets']) for r in internal)}", file=sys.stderr)


if __name__ == "__main__":
    main()
