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
kernel (BrConst/Refs.lean), not here.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refs as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CF_YEAR_BEFORE = r"(?!\s+(?:de\s+19(?:[0-7]\d|8[0-7])|do\s+Estado|Estadua|anterior|dos\s+Estados|de\s+Estado))"


def instrument_named(name):
    """The instrument of the corpus a name in the words means: the Constitution, the ADCT, or an amendment."""
    n = name.strip()
    m = re.match(r"^Emenda\s+Constitucional\s+(de\s+Revis[ãa]o\s+)?n?\.?\s*[º°o]?\s*(\d+)", n, re.I)
    if m:
        k = ("ECR" if m.group(1) else "EC") + m.group(2)
        return k
    if re.match(r"^Ato\s+das\s+Disposi[çc][õo]es\s+Constitucionais\s+Transit[óo]rias", n, re.I):
        return "ADCT"
    if re.match(r"^Constitui[çc][ãa]o(?:\s+Federal|\s+da\s+Rep[úu]blica(?:\s+Federativa\s+do\s+Brasil)?)?" + CF_YEAR_BEFORE, n, re.I):
        return "CF"
    return None


# a citation of a wording no longer in force ("na redação anterior à desta Emenda", "na redação original", "na redação
# vigente até ..."): its target is what the provision said then, and is not checked against the text now
HISTORICAL_RE = re.compile(r"^[^;]{0,120}?\b(?:em\s+sua|na|com\s+a)\s+reda[çc][ãa]o\s+(?:anterior|original|origin[áa]ria|"
                           r"vigente\s+(?:at[ée]|antes|na\s+data|em|anteriormente)|em\s+vigor\s+(?:at[ée]|antes|na\s+data|em)|"
                           r"dada\s+pela\s+Emenda\s+Constitucional\s+n?\.?\s*[º°o]?\s*(?:1\d|[2-9])\d?\b(?!\d))", re.I)
THIS_CF_RE = re.compile(r"^[\s,]*(?:d|n)(?:esta|a)\s+(?:presente\s+)?Constitui[çc][ãa]o" + CF_YEAR_BEFORE, re.I)
THIS_ACT_RE = re.compile(r"^[\s,]*(?:d|n)(?:este|o)\s+Ato\b", re.I)
THIS_EC_RE = re.compile(r"^[\s,]*(?:d|n)(?:esta|a)\s+(?:presente\s+)?Emenda(?:\s+Constitucional)?(?!\s+Constitucional\s+(?:de\s+Revis[ãa]o\s+)?n)", re.I)


QUOTE_RE = re.compile(r"[“\"](?:\s*[A-ZÀ-Ú][^“”\"]{0,80})?\s*(?:Art\.|§|Pena|Par[áa]grafo)[^“”\"]*[”\"]?")


def mask_quotes(w):
    """Blank out text quoted as another law's new wording, keeping positions."""
    if not re.search(r"seguinte[s]? reda[çc][ãa]o|pelos seguintes|acrescid|acrescentad|passa(m)? a vigorar|substituam-se", w, re.I):
        return w
    i = min([k for k in (w.find("“"), w.find('"')) if k >= 0] or [len(w)])
    return w[:i] + " " * (len(w) - i)


GAP_RE = re.compile(r"^[\s,;]*(?:e\s+)?(?:(?:n|d)?[oa]s?\s+|a[os]?\s+|respectiv[oa]s\s+)?$", re.I)
REVOKE_RE = re.compile(r"^(?:Revoga(?:m)?-se|Ficam?\s+revogad|Revoga\b|São\s+revogad|Fica\s+revogad|É\s+revogad)", re.I)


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
    words, amending, revoking = {}, set(), set()
    for ins in corpus["instruments"]:
        for a in ins["articles"]:
            if a.get("amending"):
                amending.add((ins["id"] + ":" + a["label"], ""))
            # an article whose caput revokes ("Revogam-se:") revokes in each of its incisos and alíneas too
            # (an amendment's revoking article only: ADCT art. 25 opens "Ficam revogados" and its paragraphs rule)
            if ins["id"].startswith("EC") and REVOKE_RE.match(a["units"][0]["words"]) and not a["units"][0]["words"].rstrip().endswith("."):
                revoking.add((ins["id"] + ":" + a["label"], ""))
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
        if REVOKE_RE.match(w) or ((key[0], "") in revoking and not re.match(r"p\d|pu", key[1])):
            for r in rs:
                if r["form"] != "external":
                    r["form"], r["note"] = "revocation", "a revoking clause cites what it revokes"
            continue
        if key in amending:
            for r in rs:
                if r["form"] != "external":
                    r["form"], r["note"] = "revocation", "an amending clause cites what it rewrites (executed; its text is in the Constitution)"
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
                named = re.search(r"(Lei\s+n[ºo°]?\s*[\d.]+[^;]*?|Decreto[^;]*?|Constitui[çc][ãa]o\s+de\s+19[0-8]\d[^;]*?)(?:,|$)", w[:r["start"]])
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
    unit_set = {(ins["id"] + ":" + a["label"], u["path"]) for ins in corpus["instruments"] for a in ins["articles"] for u in a["units"]}
    for ins in corpus["instruments"]:
        arts = json.loads(json.dumps(ins["articles"]))
        for a in arts:
            for u in a["units"]:
                u["words"] = mask_quotes(u["words"])
        found = R.find_refs({"articles": arts})
        uw = {(a["label"], u["path"]): u["words"] for a in arts for u in a["units"]}
        num_of = {a["label"]: (a["num"], a["suffix"]) for a in ins["articles"]}
        for r in found:
            tail = uw[(r["site"]["art"], r["site"]["path"])][r["end"]:r["end"] + 200]
            site_art = r["site"]["art"]
            r["site"] = {"art": ins["id"] + ":" + r["site"]["art"], "path": r["site"]["path"]}
            r["words"] = r["words"].strip()
            if HISTORICAL_RE.match(tail):
                r["historical"] = True
            if r["form"] == "explicit":
                # which instrument a citation with no law named after it means
                home = ins["id"]
                if ins["id"] != "CF" and THIS_CF_RE.match(tail):
                    home, r["named"] = "CF", "desta Constituição"
                elif ins["id"] == "ADCT" and THIS_ACT_RE.match(tail):
                    home, r["named"] = "ADCT", "deste Ato"
                elif ins["id"].startswith("EC") and THIS_EC_RE.match(tail):
                    home, r["named"] = ins["id"], "desta Emenda"
                elif ins["id"] == "ADCT":
                    # the ADCT of 1988 cites the permanent text by bare number ("os arts. 148, 149, 150, 154, I, 156,
                    # III, e 159, I, c", art. 34, § 1º) and its own articles as "deste Ato"; the articles the
                    # amendments added cite their neighbours by bare number ("arts. 80, II, e 82, § 2º", art. 83)
                    # a bare number goes where the cited units exist; where both have them, the ADCT of 1988 means
                    # the permanent text and the articles added later mean their own
                    n, suf = num_of[site_art]
                    tg = [t for t in r["targets"] if t.get("art")]
                    in_cf = bool(tg) and all(("CF:" + t["art"], t.get("path") or "") in unit_set for t in tg)
                    in_adct = bool(tg) and all(("ADCT:" + t["art"], t.get("path") or "") in unit_set for t in tg)
                    hits = {k: sum((k + ":" + t["art"], t.get("path") or "") in unit_set for t in tg) for k in ("CF", "ADCT")}
                    if in_cf != in_adct:
                        home = "CF" if in_cf else "ADCT"
                    elif hits["CF"] != hits["ADCT"]:
                        home = "CF" if hits["CF"] > hits["ADCT"] else "ADCT"
                    else:
                        home = "CF" if (n <= 70 and not suf) else "ADCT"
                    r["bareIn"] = "ADCT"
                elif ins["id"].startswith("EC"):
                    # an amendment's bare number is its own article when it has that unit, and otherwise the article
                    # of the Constitution (or of the ADCT) it amends: "inciso IV do caput do art. 51" (EC 103, art. 5º)
                    tg = [t for t in r["targets"] if t.get("art")]
                    r["bareIn"] = ins["id"]
                    for k in (ins["id"], "CF", "ADCT"):
                        if tg and all((k + ":" + t["art"], t.get("path") or "") in unit_set for t in tg):
                            home = k
                            break
                    else:
                        own = {a["label"] for a in ins["articles"]}
                        if tg and not all(t["art"] in own for t in tg):
                            home = "CF"
                if home != ins["id"]:
                    for t in r["targets"]:
                        if t.get("art"):
                            t["art"] = home + ":" + t["art"]
                    r["crossInstrument"] = home
                    out.append(r)
                    continue
            if r["form"] == "external" and r.get("extTargets") is not None:
                k = instrument_named(r["external"] or "")
                if k is not None and r["extTargets"]:
                    missing = [t for t in r["extTargets"] if t["art"] not in labels.get(k, ())]
                    r["form"], r["crossInstrument"] = "explicit", k
                    r["targets"] = [dict(t, art=k + ":" + t["art"]) for t in r.pop("extTargets")]
                    out.append(r)
                    continue
                r.pop("extTargets", None)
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
            owners = {t.get("extOwner") for t in r["targets"] if t.get("extOwner")}
            if owners:
                # "do referido artigo", "seus §§" after a citation of another instrument
                k = instrument_named(next(iter(owners)))
                if k is None:
                    r["form"], r["external"], r["targets"] = "external", next(iter(owners)), []
                    r["note"] = "a subdivision of an article of another instrument cited before it"
                    out.append(r)
                    continue
                for t in r["targets"]:
                    t["art"] = k + ":" + t["art"]
                    t.pop("extOwner", None)
                r["crossInstrument"] = k
                out.append(r)
                continue
            # a possessive or contextual citation of an article an earlier citation of the unit placed elsewhere
            if r["form"] in ("possessive", "contextual"):
                prior = [x for x in out if x["site"] == r["site"] and x.get("crossInstrument") and x["start"] < r["start"]]
                homes = [x["crossInstrument"] for x in prior if any(t.get("art", "").split(":")[-1] == r["targets"][0]["art"] for t in x["targets"])] if r["targets"] else []
                if homes:
                    for t in r["targets"]:
                        t["art"] = homes[-1] + ":" + t["art"]
                    r["crossInstrument"] = homes[-1]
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
    # a range ("incisos I a IV", "§§ 2º a 5º") is checked at its two ends: the units inside it are marked, as the
    # Criminal Code project did, since a range may span a unit revoked later without citing it
    for r in out:
        spans = []
        for m in re.finditer(r"\b((?-i:[IVXLC]+))\s+a\s+((?-i:[IVXLC]+))\b", r["words"]):
            lo, hi = R.roman_to_int(m.group(1)), R.roman_to_int(m.group(2))
            spans.append(("inc", lo, hi))
        for m in re.finditer(r"§§\s*(\d+)[º°]?\s+a\s+(\d+)", r["words"]):
            spans.append(("par", int(m.group(1)), int(m.group(2))))
        for t in r["targets"]:
            last = (t.get("path") or "").split("/")[-1]
            for kind, lo, hi in spans:
                if kind == "inc" and re.fullmatch(r"[IVXLC]+", last) and lo < R.roman_to_int(last) < hi:
                    t["rangeInterior"] = True
                if kind == "par" and re.fullmatch(r"p\d+", last) and lo < int(last[1:]) < hi:
                    t["rangeInterior"] = True
    # a subdivision of an article revoked whole, which the compilation prints as "Art. 107. (Revogado)": the citation
    # reaches the revoked article
    unit_paths = {ins["id"] + ":" + a["label"]: ({u["path"] for u in a["units"]}, a["units"][0]["status"])
                  for ins in corpus["instruments"] for a in ins["articles"]}
    for r in out:
        for t in r["targets"]:
            got = unit_paths.get(t.get("art"))
            if got and t.get("path") and t["path"] not in got[0] and got[1] != "inForce" and got[0] == {""}:
                t["readAs"], t["path"], t["note"] = t["path"], "", "the article is revoked whole; its subdivisions are not printed"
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
