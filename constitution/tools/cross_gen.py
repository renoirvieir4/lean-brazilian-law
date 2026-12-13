#!/usr/bin/env python3
"""The cross-check's faults: as Lean values (BrCross/Faults.lean, with the theorem that every quote is printed in force
where it says) and as results in Lexifina's columns (results/cross/).

Input:  data/cross-faults-reading.json (tools/cross_harvest.py: findings two readings agree on),
        data/cross-holdings.json (the Supreme Court's decisions on the codes, researched with sources; only `struck` and
        `notReceived` decisions that are confirmed and whose words the compilation still prints become faults),
        data/cross-curated.json (English notes, exclusions, and findings a Lean model proves)
Output: BrReview/Data.lean, BrCross/Faults.lean, results/cross/faults.csv, faults.jsonl, logical.csv, results/cross/origin.json

    python3 tools/cross_gen.py
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cross_origin as XO  # noqa: E402
import cross_sweep as X  # noqa: E402

ROOT = X.ROOT
FAMILY = {"contradiction": "logic", "conflictingFigures": "logic", "conflictingDefinition": "logic", "circular": "logic",
          "vacuousCondition": "logic", "gap": "logic", "staleName": "outdated", "heldUnconstitutional": "outdated"}
LAWS = {"CP": "CP", "CPP": "CPP", "L7492": "Lei 7.492/1986", "L9613": "Lei 9.613/1998", "L8137": "Lei 8.137/1990",
        "L6385": "Lei 6.385/1976", "L12850": "Lei 12.850/2013", "L8176": "Lei 8.176/1991", "L1521": "Lei 1.521/1951",
        "L4729": "Lei 4.729/1965", "L12846": "Lei 12.846/2013", "L9099": "Lei 9.099/1995", "CC": "CC", "CF": "CF",
        "ADCT": "ADCT"}
COLS = ["id", "family", "kind", "basis", "citation", "words", "target_citation", "explanation", "severity", "source",
        "shape", "screen_note", "featured", "origin", "origin_reason", "introduced_by", "code", "label", "path"]


def load(p, default):
    p = ROOT / p
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def ordinal(n):
    return f"{n}º" if n.isdigit() and int(n) < 10 else n


def cite(label, path):
    ins, art = label.split(":", 1)
    m = re.match(r"ECR?(\d+)", ins)
    head = (f"EC {m.group(1)}" if m and ins.startswith("EC") and not ins.startswith("ECR") else
            f"ECR {m.group(1)}" if m else LAWS.get(ins, ins))
    num = re.match(r"(\d+(?:\.\d+)?)(.*)", art)
    s = f"{head}, art. " + (ordinal(num.group(1)) + num.group(2) if num else art)
    for part in [p for p in path.split("/") if p]:
        if part == "pu":
            s += ", parágrafo único"
        elif re.fullmatch(r"p\d+(-[A-Z])?", part):
            n = re.match(r"p(\d+)(.*)", part)
            s += f", § {ordinal(n.group(1))}{n.group(2)}"
        elif re.fullmatch(r"[a-z](-[A-Z])?", part):
            s += f", {part})"
        elif part.isdigit():
            s += f", item {part}"
        else:
            s += f", {part}"
    return s


def lean_str(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    cur = load("data/cross-curated.json", {})
    excluded = {x["id"] for x in cur.get("exclude", [])}
    faults = []
    for f in load("data/cross-faults-reading.json", []):
        if f["id"] in excluded:
            continue
        faults.append(dict(f, family=FAMILY[f["kind"]], basis="reading",
                           source=f"cross reading, batch {f['batch']} ({f['how']})"))
    for h in load("data/cross-holdings.json", []):
        if h.get("effect") not in ("struck", "notReceived") or not h.get("confirmed"):
            continue
        code = "cc" if h["art"].startswith("CC:") else "penal"
        words = X.load_words().get((h["art"], h["path"]), ("", "", ""))[0]
        q = h.get("words", "")
        if not q or re.sub(r"\s+", " ", q) not in re.sub(r"\s+", " ", words):
            print("holding words not printed in the unit, not listed:", h["art"], h["path"], h.get("case"), file=sys.stderr)
            continue
        fid = ("X-CC-H-" if code == "cc" else "X-P-H-") + hashlib.sha1((h["art"] + "|" + h["path"]).encode()).hexdigest()[:6]
        if fid in excluded:
            continue
        faults.append({"id": fid, "code": code, "kind": "heldUnconstitutional", "family": "outdated", "basis": "mechanical",
                       "site": [h["art"], h["path"]], "words": q, "targets": [],
                       "explanation": h["note"], "severity": "high", "shape": h["effect"],
                       "case": h["case"], "source": "court holdings (" + h["case"] + "; " + ", ".join(h.get("sources", [])[:2]) + ")"})
    for up in cur.get("modelUpgrades", []):
        for f in faults:
            if f["id"] == up["id"]:
                f["basis"], f["theorem"] = "proved", up["theorem"]
    for f in faults:
        if f["id"] in cur.get("notes", {}):
            f["explanation"] = cur["notes"][f["id"]]
        f["origin"], f["originReason"] = XO.origin(f["code"], f["site"][0], f["site"][1], f["words"], f["kind"])
    faults.sort(key=lambda f: (f["code"], f["family"], f["kind"], f["site"][0], f["site"][1]))
    bad = [f["id"] for f in faults if f["origin"] == "implementation"]
    if bad:
        sys.exit(f"faults traced to this project's reading (fix them, never list them): {bad}")

    # Lean
    kinds = sorted(set(FAMILY))
    lean = ["-- Generated by tools/cross_gen.py from data/cross-faults-reading.json and data/cross-holdings.json.",
            "-- Do not edit by hand.", "", "import BrReview.Source", "",
            "/-!", "# The cross-check's faults", "",
            "Every inconsistency found between a code and the Constitution: the code's unit and its words, the "
            "constitutional units and their words, the kind (Lexifina's), the basis and the origin. `crossFaults_ok` "
            "proves every quote is printed, in force, where the fault says: the textual half of each finding; the "
            "judgment that the words conflict is the two readings' (basis `reading`), or the Supreme Court's (basis "
            "`mechanical`), or a theorem's (basis `proved`).", "-/", "", "set_option maxRecDepth 100000", "",
            "namespace BrCross", "", "inductive XKind where"]
    lean += [f"  | {k}" for k in kinds]
    lean += ["  deriving Repr, DecidableEq", "", "structure XFault where", "  id : String", "  kind : XKind", "  src : Src",
             "  label : String", "  path : String", "  words : String",
             "  /-- constitutional units in conflict: label, path, the words quoted there -/",
             "  targets : List (String × String × String)", "  basis : String", "  origin : String", "  ruling : String", "  deriving Repr", "",
             "def crossFaults : List XFault := ["]
    rows = []
    for f in faults:
        lab = f["site"][0][3:] if f["code"] == "cc" else f["site"][0]
        tg = ", ".join(f"({lean_str(t[0])}, {lean_str(t[1])}, {lean_str(t[2])})" for t in f["targets"])
        rows.append(f"  {{ id := {lean_str(f['id'])}, kind := .{f['kind']}, src := .{f['code']}, label := {lean_str(lab)}, "
                    f"path := {lean_str(f['site'][1])}, words := {lean_str(f['words'])}, targets := [{tg}], "
                    f"basis := {lean_str(f['basis'])}, origin := {lean_str(f['origin'])}, ruling := {lean_str(f.get('case', ''))} }}")
    lean.append(",\n".join(rows))
    lean += ["]", "", "end BrCross", ""]
    (ROOT / "BrReview").mkdir(exist_ok=True)
    (ROOT / "BrReview/Data.lean").write_text("\n".join(lean), encoding="utf-8")
    lean = ["-- Generated by tools/cross_gen.py. Do not edit by hand.", "import BrCross.Basic", "",
            "set_option maxRecDepth 100000", "", "namespace BrCross", "",
             "def XFault.ok (f : XFault) : Bool :=",
             "  printedIn f.src f.label f.path f.words && f.targets.all (fun t => printedIn .const t.1 t.2.1 t.2.2)", "",
             "/-- Every fault's words are printed, in force, in its code unit, and every constitutional unit it names "
             "prints the words quoted from it, in force. -/",
             "theorem crossFaults_ok : crossFaults.all XFault.ok = true := by decide +kernel", "",
             f"theorem crossFaults_count : crossFaults.length = {len(faults)} := by decide", "", "end BrCross", ""]
    (ROOT / "BrCross/Faults.lean").write_text("\n".join(lean), encoding="utf-8")

    # results
    out = ROOT / "results/cross"
    out.mkdir(parents=True, exist_ok=True)
    recs = []
    for f in faults:
        recs.append({"id": f["id"], "family": f["family"], "kind": f["kind"], "basis": f["basis"],
                     "citation": cite(*f["site"]), "words": f["words"],
                     "target_citation": "; ".join(cite(t[0], t[1]) for t in f["targets"]) or f.get("case", ""),
                     "explanation": f["explanation"], "severity": f["severity"], "source": f["source"],
                     "shape": f.get("shape", ""), "screen_note": "", "featured": f.get("featured", False),
                     "origin": f["origin"], "origin_reason": f["originReason"], "introduced_by": "", "code": f["code"],
                     "label": f["site"][0], "path": f["site"][1], "targets": f["targets"],
                     "theorem": f.get("theorem", "")})
    with open(out / "faults.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(recs)
    with open(out / "logical.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows([r for r in recs if r["family"] == "logic"])
    (out / "faults.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs), encoding="utf-8")
    (out / "origin.json").write_text(json.dumps([{"id": f["id"], "origin": f["origin"], "reason": f["originReason"]}
                                                 for f in faults], ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(faults), "cross faults;", dict(Counter(f["code"] for f in faults)), dict(Counter(f["kind"] for f in faults)),
          dict(Counter(f["origin"] for f in faults)))


if __name__ == "__main__":
    main()
