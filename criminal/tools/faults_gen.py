#!/usr/bin/env python3
"""Write the fault list and the figures check as Lean.

Input:  data/corpus.json, data/refs.json, data/faults-curated.json (faults settled against the sources: structural,
        figures, outdated currency, court holdings), data/faults-reading.json (if present: faults found by the reading
        and confirmed by two readings, tools/harvest_faults.py)
Output: BrPenal/Faults.lean, BrPenal/Figures.lean, results/faults.json, results/faults.csv, results/fault-origin.json,
        results/figures.json

Every fault gets an origin (tools/verify_faults.py): the law, or the compilation. A fault that comes from this
project's reading of the page stops the run: it is a bug to fix, not a fault to publish.
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402
import verify_faults as VF  # noqa: E402

ROOT = G.ROOT
CUR = json.loads((ROOT / "data/faults-curated.json").read_text(encoding="utf-8"))
READ_F = ROOT / "data/faults-reading.json"
LOGIC_F = ROOT / "data/faults-logic.json"  # the logic sweep's findings two readings agree on (tools/logic_harvest.py)
READING = json.loads(READ_F.read_text(encoding="utf-8")) if READ_F.exists() else []
_have = {(tuple(f["site"]), f["kind"]) for f in READING}
READING += [f for f in (json.loads(LOGIC_F.read_text(encoding="utf-8")) if LOGIC_F.exists() else [])
            if (tuple(f["site"]), f["kind"]) not in _have]
lstr, loc = G.lstr, G.loc
NUMWORDS = set("""zero um uma dois duas três quatro cinco seis sete oito nove dez onze doze treze quatorze catorze quinze
dezesseis dezessete dezoito dezenove vinte trinta quarenta cinquenta cinqüenta sessenta setenta oitenta noventa cem cento
duzentos duzentas trezentos trezentas quatrocentos quatrocentas quinhentos quinhentas seiscentos seiscentas setecentos
setecentas oitocentos oitocentas novecentos novecentas mil milhão milhões e por reais real meio meia terço terços quarto
quartos quinto quintos sexto sextos sétimo sétimos oitavo oitavos nono nonos décimo décimos""".split())
INS = {a["label"]: a["ins"] for a in G.ARTS}


def fid(*parts):
    return hashlib.sha1("|".join(parts).encode()).hexdigest()[:10]


def evidence_lean(e, site, label):
    t = e["type"]
    if t == "drafting":
        return ".drafting %d %s %s" % (G.POS[label], lstr(label), lstr(e["rule"]))
    if t == "gap":
        return ".gap %d %s %s" % (G.POS[label], lstr(label), lstr(e["path"]))
    if t == "figure":
        return ".figure %s %s %s" % (site, lstr(e["digits"]), lstr(e["fig"]))
    if t == "currency":
        return ".currency %s %s %s" % (site, lstr(e["term"]), lstr(e["cancelledBy"]))
    if t == "sameWords":
        return ".sameWords %s %s" % (site, loc(*e["other"])[0])
    if t == "model":
        return ".model %s %s %s" % (site, lstr(e["quote"]), lstr(e["theorem"]))
    if t == "held":
        return ".held %s %s %s" % (site, lstr(e["case"]), lstr(e["holding"]))
    if t == "reading":
        return ".reading %s %s [%s] %s" % (site, lstr(e["quote"]), ", ".join(loc(*o)[0] for o in e.get("others", [])), lstr(e["why"]))
    if t in ("inactive", "missing"):
        return ".%s %s" % (t, loc(*e["dst"])[0])
    raise SystemExit("unknown evidence " + t)


def notes_of(label, path):
    u = G.unit_at(label, path)
    return u["notes"] if u else []


def law_of(notes, pat):
    return next((n for n in notes if re.search(pat, n)), "")


def figures():
    """Every figure printed in digits and words ("16 (dezesseis)"), and those whose parenthesis takes in more than the
    number ("40 (quarenta anos)")."""
    pat = re.compile(r"((?:R\$\s?)?(?<![\d,])(\d[\d.]*(?:,\d\d)?(?:/\d+)?)(%?))\s*\(([^()]{1,60})\)")
    good, spill = [], []
    for a in G.ARTS:
        for u in a["units"]:
            for m in pat.finditer(u["words"]):
                digits, words = m.group(1).replace("R$ ", "R$"), m.group(4).strip()
                ws = words.split()
                if all(w in NUMWORDS for w in ws):
                    good.append((a["label"], u["path"], m.group(2) + m.group(3), words))
                elif re.fullmatch(r"(?:\S+ )+(?:anos?|meses|mês|dias?|de BTN)", words) and \
                        all(w in NUMWORDS for w in re.sub(r" (?:anos?|meses|mês|dias?|de BTN)$", "", words).split()):
                    # the parenthesis that spells out the number takes in the unit after it as well; money is spelt
                    # with its unit inside by convention ("R$ 1.510,00 (um mil, quinhentos e dez reais)")
                    spill.append((a["label"], u["path"], m.group(2) + m.group(3), words))
    return good, spill


def main():
    faults = []
    # 1. reference faults, from the reference layer (the kernel proves the same list in BrPenal/Refs.lean)
    seen = set()
    for r in G.REFS:
        if r["form"] in ("external", "revocation"):
            continue
        for t in r["targets"]:
            if t.get("path") is None or not t.get("art"):
                continue
            u = G.unit_at(t["art"], t["path"])
            if u is not None and u["status"] == "inForce":
                continue
            key = (r["site"]["art"], r["site"]["path"], t["art"], t["path"])
            if key in seen:
                continue
            seen.add(key)
            if u is None:
                kind, ev, intro = "danglingRef", {"type": "missing", "dst": [t["art"], t["path"]]}, ""
            else:
                kind, ev = "refToInactive", {"type": "inactive", "dst": [t["art"], t["path"]]}
                tn = notes_of(t["art"], t["path"]) or notes_of(t["art"], "")
                broke = law_of(tn, r"Revogad|VETAD|Vetad")
                intro = (broke + " (broke later: the citing words were left as they were)") if broke else ""
            faults.append({"id": r["site"]["art"].split(":")[0] + "-R-" + fid(kind, *key), "kind": kind,
                           "site": [r["site"]["art"], r["site"]["path"]], "words": r["words"], "evidence": ev,
                           "note": "cites %s, %s, which is %s" % (t["art"], t["path"] or "caput",
                                                                  "absent" if u is None else u["status"]),
                           "introducedBy": intro})
    # 2. curated faults, settled against the sources
    for f in CUR["faults"]:
        f = json.loads(json.dumps(f))
        if f["evidence"]["type"] == "gap":
            f["evidence"]["path"] = f["site"][1]
        faults.append(f)
    # 3. faults found by reading and confirmed by two readings
    for f in READING:
        f = dict(f)
        if not f.get("introducedBy"):
            by = law_of(notes_of(*f["site"]), r"^(Redação dada|Incluíd)")
            ins = INS.get(f["site"][0], "")
            f["introducedBy"] = re.sub(r"^(Redação dada|Incluíd[oa]) pela ", "", by) if by else \
                next((i["title"].split(" (")[0] for i in G.INS if i["id"] == ins), ins) + " (original text)"
        faults.append(f)
    # faults the reading found that a Lean model now proves (BrPenal/Logic.lean): the evidence becomes the model
    for up in CUR.get("modelUpgrades", []):
        hit = [f for f in faults if tuple(f["site"]) == tuple(up["site"]) and f["kind"] in up["fromKinds"]]
        if not hit:
            hit = [{"id": up["site"][0].split(":")[0] + "-L-" + fid(*up["site"]), "site": up["site"], "introducedBy": ""}]
            faults.append(hit[0])
        f = hit[0]
        for other in hit[1:]:
            faults.remove(other)
        f.update({"kind": up["kind"], "words": up["quote"], "evidence": {"type": "model", "quote": up["quote"], "theorem": up["theorem"]},
                  "note": up["note"], "shape": up.get("shape", ""), "severity": up.get("severity", ""), "featured": up.get("featured", False)})
    # a conflict between two units, read from both sides, is one fault per pair: keep the first reading of it
    pairs, kept = set(), []
    for f in faults:
        if f["kind"] in ("conflictingFigures", "contradiction", "conflictingDefinition") and f["evidence"]["type"] == "reading":
            me = tuple(f["site"])
            others = {tuple(o) for o in f["evidence"].get("others", [])}
            if any((o, me) in pairs for o in others):
                continue
            pairs |= {(me, o) for o in others}
        kept.append(f)
    faults[:] = kept
    # where each fault comes from
    overrides = {tuple(o["site"]): o for o in CUR.get("originOverrides", [])}
    audit = []
    for f in faults:
        a = G.ARTS[G.POS[f["site"][0]]]
        u = G.unit_at(*f["site"])
        o, why = VF.origin_of(f, u, a["ins"], (u["words"] + " " + u["printed"]) if u else "")
        audit.append({"id": f["id"], "site": f["site"], "words": f["words"], "check": o, "checkReason": why})
        if "origin" in f:
            pass
        elif tuple(f["site"]) in overrides:
            f["origin"], f["originReason"] = overrides[tuple(f["site"])]["origin"], overrides[tuple(f["site"])]["originReason"]
        else:
            f["origin"], f["originReason"] = o, why
        if f["origin"] == "implementation" or (o == "implementation" and "origin" not in f):
            raise SystemExit(f"fault {f['id']} at {f['site']} comes from the implementation: {why}")
    entries = []
    for f in faults:
        site, _ = loc(*f["site"])
        entries.append(("  { id := %s, kind := .%s,\n    site := %s,\n    words := %s,\n    evidence := %s,\n    note := %s,\n"
                        "    introducedBy := %s,\n    origin := .%s, originReason := %s }") % (
            lstr(f["id"]), f["kind"], site, lstr(f["words"]), evidence_lean(f["evidence"], site, f["site"][0]),
            lstr(f.get("note", "")), lstr(f.get("introducedBy", "")), f["origin"], lstr(f["originReason"])))
    header = G.HEADER.replace("tools/generate.py from data/corpus.json", "tools/faults_gen.py from data/faults-curated.json, "
                              "data/faults-reading.json and data/refs.json")
    lean = [header, "import BrPenal.Refs\nimport BrPenal.Kernel.Fault\n\nset_option maxRecDepth 100000\n",
            "/-!\n# Faults found in the corpus\n\nEvery fault, with its evidence. `faults_ok` proves each one: the site exists, the quoted words are at\n"
            "the site, and the evidence checks (`Evidence.check`): proved outright for structural and textual evidence, and for\n"
            "court holdings and readings the half the official text can show. `faults_cover_refs` ties the reference faults to\n"
            "the reference layer: they are exactly the references `refs_bad` proves to fail. Each fault says where it comes\n"
            "from: the law as enacted, or the compilation (`tools/verify_faults.py`).\n-/\n",
            "namespace BrPenal\n",
            "def faults : List Fault := [\n" + ",\n".join(entries) + "]\n",
            "theorem faults_length : faults.length = %d := by decide +kernel\n" % len(faults),
            "/-- How many faults are the law's own, and how many the compilation's. -/\n"
            "theorem faults_law : (faults.filter (·.origin == .law)).length = %d := by decide +kernel\n" % sum(f["origin"] == "law" for f in faults),
            "theorem faults_compilation : (faults.filter (·.origin == .compilation)).length = %d := by decide +kernel\n"
            % sum(f["origin"] == "compilation" for f in faults),
            "theorem faults_ok : faults.all (Fault.ok corpus) = true := by decide +kernel\n",
            "/-- The reference faults are the failing references, no more and no fewer. -/\n"
            "theorem faults_cover_refs :\n    ((badRefs corpus refs).map (fun x => (x.1, x.2.1))).eraseDups =\n"
            "    faults.filterMap (fun f => match f.evidence with\n"
            "      | .inactive d | .missing d => some (f.site.label ++ \":\" ++ f.site.path, d.label ++ \":\" ++ d.path)\n"
            "      | _ => none) := by decide +kernel\n",
            "/-- How many faults each kind has. -/\ndef faultCount (k : FaultKind) : Nat := (faults.filter (·.kind == k)).length\n",
            "end BrPenal\n"]
    (ROOT / "BrPenal/Faults.lean").write_text("\n".join(lean), encoding="utf-8")

    good, spill = figures()
    figs = [G.HEADER.replace("tools/generate.py", "tools/faults_gen.py"), "import BrPenal.Corpus\nimport BrPenal.Kernel.Words\n\nset_option maxRecDepth 100000\n",
            "/-!\n# Figures in digits and words\n\nEvery figure the corpus prints both ways (\"1 (um)\", \"2/3 (dois terços)\", \"200.000 (duzentos mil)\").\n"
            "The kernel reads the words as a number (`figureAgrees`) and proves every pair agrees; `spills` lists the\n"
            "figures whose parenthesis runs past the number (\"40 (quarenta anos)\"), which `Faults.lean` reports.\n-/\n",
            "namespace BrPenal\n",
            "def figures : List (Loc × String × String) := [\n" + ",\n".join(
                "  (%s, %s, %s)" % (loc(l, p)[0], lstr(d), lstr(w)) for l, p, d, w in good) + "]\n",
            "theorem figures_length : figures.length = %d := by decide +kernel\n" % len(good),
            "theorem figures_agree : figures.all (fun f => f.1.valid corpus && quoted f.2.1 (f.1.words corpus) &&\n"
            "    quoted f.2.2 (f.1.words corpus) && figureAgrees f.2.1 f.2.2) = true := by decide +kernel\n",
            "def spills : List (Loc × String × String) := [\n" + ",\n".join(
                "  (%s, %s, %s)" % (loc(l, p)[0], lstr(d), lstr(w)) for l, p, d, w in spill) + "]\n",
            "theorem spills_disagree : spills.all (fun f => f.1.valid corpus && quoted f.2.2 (f.1.words corpus) &&\n"
            "    !figureAgrees f.2.1 f.2.2) = true := by decide +kernel\n",
            "end BrPenal\n"]
    (ROOT / "BrPenal/Figures.lean").write_text("\n".join(figs), encoding="utf-8")

    for f in faults:
        f["family"] = {"danglingRef": "reference", "refToInactive": "reference", "wrongReference": "reference",
                       "duplicateDesignation": "numbering", "designationGap": "numbering", "draftingRule": "numbering",
                       "wrongWord": "wording", "missingWord": "wording", "extraWord": "wording", "punctuation": "wording",
                       "figureSlip": "wording", "expired": "outdated", "staleName": "outdated",
                       "heldUnconstitutional": "outdated", "supersededByAmendment": "outdated"}.get(f["kind"], "logic")
        f["instrument"] = INS[f["site"][0]]
    (ROOT / "results/faults.json").write_text(json.dumps(faults, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/fault-origin.json").write_text(json.dumps({"faults": audit, "explained": CUR.get("explained", [])},
                                                               ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/figures.json").write_text(json.dumps({"agree": good, "spills": spill}, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(ROOT / "results/faults.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "instrument", "family", "kind", "article", "unit", "words", "evidence", "origin", "introduced_by", "note", "origin_reason"])
        for f in faults:
            w.writerow([f["id"], f["instrument"], f["family"], f["kind"], f["site"][0], f["site"][1], f["words"], f["evidence"]["type"],
                        f["origin"], f.get("introducedBy", ""), f.get("note", ""), f["originReason"]])
    print(len(faults), "faults;", Counter(f["origin"] for f in faults), Counter(f["kind"] for f in faults))
    print("figures", len(good), "spills", spill)
    for a in audit:
        f = next(f for f in faults if f["id"] == a["id"])
        a["settled"] = f["origin"]
        a["settledReason"] = f["originReason"]
    (ROOT / "results/fault-origin.json").write_text(json.dumps({"faults": audit, "explained": CUR.get("explained", [])},
                                                               ensure_ascii=False, indent=1), encoding="utf-8")
    print("origin: the words check agrees for", sum(a["check"] == a["settled"] for a in audit), "of", len(audit),
          "faults; the others were settled by reading the sources (results/fault-origin.json)")


if __name__ == "__main__":
    main()
