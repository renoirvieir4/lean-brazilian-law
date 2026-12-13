#!/usr/bin/env python3
"""Write the fault list and the figures check as Lean.

Input:  data/cc.json, data/refs.json, data/faults-curated.json, data/faults-reading.json (if present: faults found by
        the rules-layer reading and confirmed by the second reading)
Output: BrLaw/Faults.lean, BrLaw/Figures.lean, results/faults.json, results/faults.csv, results/figures.json
"""
import csv
import hashlib
import json
import sys
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402  # tools/generate.py: places, string escaping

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
setecentas oitocentos oitocentas novecentos novecentas mil e por reais real meio meia terço terços quarto quartos quinto
quintos sexto sextos sétimo sétimos oitavo oitavos nono nonos décimo décimos""".split())


def fid(*parts):
    return hashlib.sha1("|".join(parts).encode()).hexdigest()[:10]


def date_lean(d):
    return "{ y := %d, m := %d, d := %d }" % tuple(d)


def evidence_lean(e, site):
    t = e["type"]
    if t == "misaimed":
        return ".misaimed %s %s %s %s %s" % (site, loc(*e["cited"])[0], loc(*e["meant"])[0], lstr(e["term"]), lstr(e["why"]))
    if t == "drafting":
        return ".drafting %d %s %s" % (G.POS[e["label"]], lstr(e["label"]), lstr(e["rule"]))
    if t == "pastDate":
        return ".pastDate %s %s %s %s" % (site, lstr(e["quote"]), date_lean(e["date"]), date_lean(CUR["asOf"]))
    if t == "model":
        return ".model %s %s %s" % (site, lstr(e["quote"]), lstr(e["theorem"]))
    if t == "held":
        return ".held %s %s %s" % (site, lstr(e["case"]), lstr(e["holding"]))
    if t == "amendment":
        return ".amendment %s %s %s" % (site, lstr(e["source"]), lstr(e["holding"]))
    if t == "reading":
        return ".reading %s %s [%s] %s" % (site, lstr(e["quote"]), ", ".join(loc(*o)[0] for o in e.get("others", [])), lstr(e["why"]))
    if t in ("inactive", "missing"):
        return ".%s %s" % (t, loc(*e["dst"])[0])
    raise SystemExit("unknown evidence " + t)


def notes_of(label, path):
    u = G.unit_at(label, path)
    return u["notes"] if u else []


def law_of(notes, pat):
    for n in notes:
        if re.search(pat, n):
            return n
    return ""


def main():
    faults = []
    # 1. reference faults, from the reference layer (the kernel proves the same list in BrLaw/Refs.lean)
    seen = set()
    for r in G.REFS:
        if r["form"] == "external":
            continue
        for t in r["targets"]:
            if t.get("path") is None:
                continue
            u = G.unit_at(t["art"], t["path"])
            if u is not None and u["status"] == "inForce":
                continue
            key = (r["site"]["art"], r["site"]["path"], t["art"], t["path"])
            if key in seen:
                continue
            seen.add(key)
            if u is None:
                kind, ev = "danglingRef", {"type": "missing", "dst": [t["art"], t["path"]]}
                intro = ""
            else:
                kind, ev = "refToInactive", {"type": "inactive", "dst": [t["art"], t["path"]]}
                tn = notes_of(t["art"], t["path"]) or notes_of(t["art"], "")
                broke = law_of(tn, r"Revogad|VETAD|Vetad")
                if re.fullmatch(r"(?i)revogad[oa]s?", broke):
                    # the compilation prints a bare "(Revogado)" beside the note of the law that revoked it
                    by = law_of(tn, r"Lei")
                    broke = "Revogado (" + re.sub(r"^Redação dada pela ", "", by) + ")" if by else broke
                sn = notes_of(r["site"]["art"], r["site"]["path"])
                intro = (broke + " (broke later: the citing words were left as they were)") if broke else ""
                if re.search(r"VETAD|Vetad", broke):
                    intro = "vetoed at sanction; the citing words came in with the same law (" + (law_of(sn, r"Incluíd") or "see notes") + ")"
            faults.append({"id": "CC-" + fid(kind, *key), "kind": kind, "site": [r["site"]["art"], r["site"]["path"]],
                           "words": r["words"], "evidence": ev,
                           "note": "cites %s, %s, which is %s" % (t["art"], t["path"] or "caput", "absent from the Code" if u is None else u["status"]),
                           "introducedBy": intro})
    # 2. curated faults
    for f in CUR["faults"]:
        f = dict(f)
        ev = dict(f["evidence"])
        if ev["type"] == "drafting":
            ev["label"] = f["site"][0]
        if ev["type"] == "pastDate":
            ev["quote"] = f["words"]
        f["evidence"] = ev
        faults.append(f)
    # 3. faults found by reading, confirmed by the second reading; the words come from the law the unit's notes
    #    name ("Redação dada pela", "Incluído pela"), or from the original text of 2002 when it has none
    for f in READING:
        f = dict(f)
        if not f.get("introducedBy"):
            sn = notes_of(*f["site"])
            by = law_of(sn, r"^(Redação dada|Incluíd)")
            f["introducedBy"] = (re.sub(r"^(Redação dada|Incluíd[oa]) pela ", "", by) if by else "Lei nº 10.406, de 2002 (original text)") + \
                (" (the words; the institution they name was abolished later)" if f["kind"] == "staleName" else "")
        faults.append(f)

    # where each fault comes from: the law as enacted, or the compilation (tools/verify_faults.py); an implementation
    # origin means this project misread the page, which must be fixed before the list is published
    import verify_faults as VF  # noqa: E402
    for f in faults:
        f["origin"], f["originReason"] = VF.origin_of(f)
        if f["origin"] == "implementation":
            raise SystemExit(f"fault {f['id']} at {f['site']} comes from the implementation: {f['originReason']}")
    entries = []
    for f in faults:
        site, _ = loc(*f["site"])
        entries.append("  { id := %s, kind := .%s,\n    site := %s,\n    words := %s,\n    evidence := %s,\n    note := %s,\n    introducedBy := %s }" % (
            lstr(f["id"]), f["kind"], site, lstr(f["words"]), evidence_lean(f["evidence"], site), lstr(f.get("note", "")), lstr(f.get("introducedBy", ""))))
        entries[-1] = entries[-1][:-2] + ",\n    origin := .%s, originReason := %s }" % (f["origin"], lstr(f["originReason"]))
    ref_pairs = [(f["site"][0] + ":" + f["site"][1], f["evidence"]["dst"][0] + ":" + f["evidence"]["dst"][1])
                 for f in faults if f["evidence"]["type"] in ("inactive", "missing")]
    lean = [G.HEADER.replace("data/cc.json", "data/faults-curated.json, data/faults-reading.json and data/refs.json"),
            "import BrLaw.Refs\nimport BrLaw.Kernel.Fault\n",
            "/-!\n# Faults found in the Civil Code\n\nEvery fault, with its evidence. `faults_ok` proves each one: the site exists, the quoted words are at\n"
            "the site, and the evidence checks (`Evidence.check`): proved outright for structural and textual evidence, and for\n"
            "holdings and readings the half the official text can show. `faults_cover_refs` ties the reference faults to the\n"
            "reference layer: they are exactly the references `refs_bad` proves to fail.\n-/\n",
            "namespace BrLaw\n",
            "def faults : List Fault := [\n" + ",\n".join(entries) + "]\n",
            "theorem faults_length : faults.length = %d := by decide +kernel\n" % len(faults),
            "/-- How many faults are the law's own, and how many the compilation's. -/\n"
            "theorem faults_law : (faults.filter (·.origin == .law)).length = %d := by decide +kernel\n" % sum(f["origin"] == "law" for f in faults),
            "theorem faults_compilation : (faults.filter (·.origin == .compilation)).length = %d := by decide +kernel\n" % sum(f["origin"] == "compilation" for f in faults),
            "theorem faults_ok : faults.all (Fault.ok code) = true := by decide +kernel\n",
            "/-- The reference faults are the failing references, no more and no fewer. -/\n"
            "theorem faults_cover_refs :\n    ((badRefs code refs).map (fun x => (x.1, x.2.1))).eraseDups =\n"
            "    faults.filterMap (fun f => match f.evidence with\n"
            "      | .inactive d | .missing d => some (f.site.label ++ \":\" ++ f.site.path, d.label ++ \":\" ++ d.path)\n"
            "      | _ => none) := by decide +kernel\n",
            "/-- How many faults each kind has. -/\n"
            "def faultCount (k : FaultKind) : Nat := (faults.filter (·.kind == k)).length\n",
            "end BrLaw\n"]
    (ROOT / "BrLaw/Faults.lean").write_text("\n".join(lean), encoding="utf-8")

    # figures
    figs = []
    pat = re.compile(r"((?:R\$\s?)?(\d[\d.]*(?:,\d\d)?(?:/\d+)?)(%?))\s*\(([^()]{1,60})\)")
    for a in G.ARTS:
        for u in a["units"]:
            for m in pat.finditer(u["words"]):
                words = m.group(4).strip()
                if not all(w in NUMWORDS for w in words.split()):
                    continue
                digits = m.group(2) + m.group(3)
                figs.append({"art": a["label"], "path": u["path"], "digits": digits, "words": words, "status": u["status"]})
    fl = [G.HEADER, "import BrLaw.Code\nimport BrLaw.Kernel.Words\n",
          "/-!\n# Figures in digits and words\n\nEvery figure the Code prints both ways (\"16 (dezesseis) anos\", \"2% (dois por cento)\", \"2/3 (dois\n"
          "terços)\"). The kernel reads the words as a number (`figureAgrees`) and proves every pair agrees.\n-/\n",
          "namespace BrLaw\n",
          "def figures : List (Loc × String × String) := [\n" + ",\n".join(
              "  (%s, %s, %s)" % (loc(f["art"], f["path"])[0], lstr(f["digits"]), lstr(f["words"])) for f in figs) + "]\n",
          "theorem figures_length : figures.length = %d := by decide +kernel\n" % len(figs),
          "theorem figures_printed : figures.all (fun f => f.1.valid code && quoted f.2.1 (f.1.words code) && quoted f.2.2 (f.1.words code)) = true := by decide +kernel\n",
          "theorem figures_agree : figures.filter (fun f => !figureAgrees f.2.1 f.2.2) = [] := by decide +kernel\n",
          "end BrLaw\n"]
    (ROOT / "BrLaw/Figures.lean").write_text("\n".join(fl), encoding="utf-8")
    (ROOT / "results/figures.json").write_text(json.dumps(figs, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/faults.json").write_text(json.dumps(faults, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(ROOT / "results/faults.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "origin", "kind", "article", "path", "words", "evidence", "proved", "introducedBy", "originReason", "note"])
        for f in faults:
            w.writerow([f["id"], f["origin"], f["kind"], f["site"][0], f["site"][1], f["words"], f["evidence"]["type"],
                        "yes" if f["evidence"]["type"] in ("inactive", "missing", "drafting", "pastDate", "figure", "duplicate", "gap") else "recorded",
                        f.get("introducedBy", ""), f["originReason"], f.get("note", "")])
    print(len(faults), "faults;", len(figs), "figures")


if __name__ == "__main__":
    main()
