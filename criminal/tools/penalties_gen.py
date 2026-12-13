#!/usr/bin/env python3
"""Read every penalty in the corpus and write the penalty layer as Lean.

Input:  data/corpus.json
Output: BrPenal/Penalties/P*.lean   every penalty: its place and what its words state (`Sanction`); the kernel proves
                                    each entry by reading the words again (`Sanction.read`)
        BrPenal/Penalties.lean      the list, the consequences of each range (CP art. 109, Lei 9.099 arts. 61 and 89,
                                    CPP arts. 28-A and 313), the statutes' thresholds checked against their words, the
                                    white-collar table, and the comparisons between a crime's forms, all proved
        results/penalties.json, results/penalties.csv

`read` below mirrors `Sanction.read` in BrPenal/Kernel/Penalty.lean step for step. The mirror is not trusted: the
kernel recomputes every entry, and the build fails if they differ.
"""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402

ROOT = G.ROOT
lstr = G.lstr
YEAR = 360

PT_UNIT = {"zero": 0, "um": 1, "uma": 1, "dois": 2, "duas": 2, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
           "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13, "quatorze": 14, "catorze": 14,
           "quinze": 15, "dezesseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19, "vinte": 20, "trinta": 30,
           "quarenta": 40, "cinquenta": 50, "cinqüenta": 50, "sessenta": 60, "setenta": 70, "oitenta": 80,
           "noventa": 90, "cem": 100, "cento": 100, "duzentos": 200, "duzentas": 200, "trezentos": 300,
           "trezentas": 300, "quatrocentos": 400, "quatrocentas": 400, "quinhentos": 500, "quinhentas": 500,
           "seiscentos": 600, "seiscentas": 600, "setecentos": 700, "setecentas": 700, "oitocentos": 800,
           "oitocentas": 800, "novecentos": 900, "novecentas": 900}
P_CHARS = set('(),.;:"“”')


def trim(w):
    i, j = 0, len(w)
    while i < j and w[i] in P_CHARS:
        i += 1
    while j > i and w[j - 1] in P_CHARS:
        j -= 1
    return w[i:j]


def lower_ascii(w):
    return "".join(c.lower() if "A" <= c <= "Z" else c for c in w)


def toks(s):
    return [x for x in (lower_ascii(trim(w)) for w in s.split(" ")) if x]


def is_num(w):
    return w in PT_UNIT or w in ("mil", "milhão", "milhões")


def take_num(ws):
    if len(ws) >= 3 and ws[1] == "e":
        w, v = ws[0], ws[2]
        if is_num(w) and is_num(v):
            a, b = take_num(ws[2:])
            return [w, "e"] + a, b
        if is_num(w):
            return [w], ws[1:]
        return [], ws
    if ws and is_num(ws[0]):
        a, b = take_num(ws[1:])
        return [ws[0]] + a, b
    return [], ws


def pt_words(ws):
    acc, cur = 0, 0
    for w in ws:
        if w == "e":
            continue
        if w == "mil":
            acc += (cur or 1) * 1000
            cur = 0
        elif w in ("milhão", "milhões"):
            acc += (cur or 1) * 1000000
            cur = 0
        elif w in PT_UNIT:
            cur += PT_UNIT[w]
        else:
            return None
    return acc + cur


def digits(w):
    d = w.replace(".", "")
    return int(d) if d and d.isdigit() else None


def read_num(ws):
    if not ws:
        return None
    n = digits(ws[0])
    if n is not None:
        return n, take_num(ws[1:])[1]
    nw, rest = take_num(ws)
    if not nw:
        return None
    v = pt_words(nw)
    return (v, rest) if v is not None else None


UNIT = {"ano": 360, "anos": 360, "mês": 30, "meses": 30, "dia": 1, "dias": 1}


def read_range(c, ws):
    if ws and ws[0] == "de":
        ws = ws[1:]
    r = read_num(ws)
    if r is None:
        return None
    n1, r1 = r
    u1 = None
    if r1 and r1[0] in UNIT:
        u1, r1 = UNIT[r1[0]], r1[1:]
    if not r1 or r1[0] not in ("a", "até"):
        return None
    r2 = read_num(r1[1:])
    if r2 is None or not r2[1] or r2[1][0] not in UNIT:
        return None
    n2, r3 = r2
    d2 = UNIT[r3[0]]
    return {"custody": c, "lo": n1 * (u1 if u1 is not None else d2), "hi": n2 * d2}, r3[1:]


def read_custody(ws):
    if ws[:3] == ["reclusão", "ou", "detenção"]:
        return "reclusaoOuDetencao", ws[3:]
    if ws[:1] == ["reclusão"]:
        return "reclusao", ws[1:]
    if ws[:1] == ["detenção"]:
        return "detencao", ws[1:]
    if ws[:2] == ["prisão", "simples"]:
        return "prisaoSimples", ws[2:]
    return None


def scan(fuel, cur, ws):
    out = []
    while fuel > 0 and ws:
        fuel -= 1
        rc = read_custody(ws)
        if rc:
            c, r = rc
            rr = read_range(c, r)
            if rr:
                out.append(rr[0])
                cur, ws = c, rr[1]
            else:
                cur, ws = c, r
            continue
        if cur is not None and ws[0] == "de":
            rr = read_range(cur, ws)
            if rr:
                out.append(rr[0])
                ws = rr[1]
                continue
        ws = ws[1:]
    return out


def fine_after(ws):
    prev = None
    for w in ws:
        if w == "multa":
            return "alternative" if prev == "ou" else "cumulative"
        prev = w
    return "none"


def read(s):
    ws = toks(s)
    rs = scan(len(ws), None, ws)
    fine = ("only" if ws[:1] == ["multa"] else "none") if not rs else fine_after(ws)
    return {"ranges": rs, "fine": fine}


def hi(s):
    return max([r["hi"] for r in s["ranges"]] or [0])


def lo(s):
    return min([r["lo"] for r in s["ranges"]]) if s["ranges"] else 0


def prescricao(m):
    return 20 if m > 12 * YEAR else 16 if m > 8 * YEAR else 12 if m > 4 * YEAR else 8 if m > 2 * YEAR else 4 if m >= YEAR else 3


# a penalty stated inside a unit's own words: "A pena é de reclusão, de 2 (dois) a 8 (oito) anos", "é pena de
# detenção", "incorre na pena de detenção", "é punido com reclusão", or a "Pena - reclusão" line printed in the same
# paragraph as an inciso (Lei 8.137, art. 3º, II and III)
INLINE = re.compile(r"(?:\bpenas?\s+(?:é|são|será|serão)\s+(?:de\s+)?|\bé\s+pena\s+de\s+|\bpenas?\s+de\s+|\bpunid[oa]s?\s+com\s+|"
                    r"\bPena\s*[-–—]\s*)(?:reclusão|detenção)", re.I)
AMENDING = re.compile(r"passa(?:m)? a (?:ter|vigorar com) a seguinte reda[çc][ãa]o|substituam-se", re.I)


def sanction_lean(s):
    return "{ ranges := [%s], fine := .%s }" % (", ".join(
        "{ custody := .%s, lo := %d, hi := %d }" % (r["custody"], r["lo"], r["hi"]) for r in s["ranges"]), s["fine"])


def dur(d):
    if d % 360 == 0:
        y = d // 360
        return f"{y} ano" + ("s" if y != 1 else "")
    if d % 30 == 0:
        m = d // 30
        return f"{m} {'mês' if m == 1 else 'meses'}"
    return f"{d} dia" + ("s" if d != 1 else "")


def crime_of(a, path):
    """The unit that defines the conduct a penalty punishes: the container of the penalty line."""
    if path.split("/")[-1].startswith("pena"):
        return "/".join(path.split("/")[:-1])
    return path


def main():
    entries = []
    for a in G.ARTS:
        for u in a["units"]:
            if u["status"] != "inForce":
                continue
            if u["kind"] == "pena" or (INLINE.search(u["words"]) and not AMENDING.search(u["words"])):
                s = read(u["words"])
                if u["kind"] != "pena" and not s["ranges"]:
                    continue  # an inline mention with no range of its own ("reduzindo-se a pena e a detenção de 1/3")
                entries.append({"art": a["label"], "path": u["path"], "ins": a["ins"], "words": u["words"], "sanction": s,
                                "inline": u["kind"] != "pena", "rubric": u.get("rubric") or ""})
    # the crime each penalty punishes, and its marginal heading
    for e in entries:
        a = G.ARTS[G.POS[e["art"]]]
        c = crime_of(a, e["path"])
        cu = next((u for u in a["units"] if u["path"] == c), None)
        e["crime"] = c
        e["heading"] = (cu.get("rubric") if cu else "") or e["rubric"] or next((u.get("rubric") for u in a["units"] if u.get("rubric")), "") or ""
    out = ROOT / "BrPenal/Penalties"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("P*.lean"):
        f.unlink()
    CH = 60
    chunks = [entries[i:i + CH] for i in range(0, len(entries), CH)]
    names = []
    for k, ch in enumerate(chunks, 1):
        nm = "P%02d" % k
        names.append(nm)
        body = [G.HEADER.replace("tools/generate.py", "tools/penalties_gen.py"),
                "import BrPenal.Corpus\nimport BrPenal.Kernel.Penalty\n\nnamespace BrPenal.Penalties\n",
                "/-- Penalties %d to %d: the place, and what its words state. -/\ndef part%02d : List (Loc × Sanction) := [\n%s]\n" % (
                    (k - 1) * CH + 1, (k - 1) * CH + len(ch), k,
                    ",\n".join("  (%s,\n   %s)" % (G.loc(e["art"], e["path"])[0], sanction_lean(e["sanction"])) for e in ch)),
                "/-- The kernel reads each penalty's words again and gets what the table says. -/\n"
                "theorem part%02d_read : part%02d.all (fun p => p.1.inForce corpus && Sanction.read (p.1.words corpus) == p.2) = true := by\n"
                "  decide +kernel\n" % (k, k),
                "end BrPenal.Penalties\n"]
        (out / f"{nm}.lean").write_text("\n".join(body), encoding="utf-8")

    def pick(pred):
        return [e for e in entries if pred(e)]

    by_ref = pick(lambda e: not e["sanction"]["ranges"] and e["sanction"]["fine"] == "none")
    fine_only = pick(lambda e: e["sanction"]["fine"] == "only")
    inverted = [e for e in entries if any(r["lo"] > r["hi"] for r in e["sanction"]["ranges"])]
    custodial = [e for e in entries if e["sanction"]["ranges"]]
    counts = {
        "penalties": len(entries), "custodial": len(custodial), "byReference": len(by_ref), "fineOnly": len(fine_only),
        "menorPotencial": sum(hi(e["sanction"]) <= 2 * YEAR for e in custodial),
        "suspensaoProcesso": sum(lo(e["sanction"]) <= YEAR for e in custodial),
        "anpp": sum(lo(e["sanction"]) < 4 * YEAR for e in custodial),
        "preventiva": sum(hi(e["sanction"]) > 4 * YEAR for e in custodial),
    }
    presc = {}
    for e in custodial:
        presc[prescricao(hi(e["sanction"]))] = presc.get(prescricao(hi(e["sanction"])), 0) + 1

    # a crime's forms: the base (the caput's penalty) against its qualified and its negligent forms
    base = {e["art"]: e for e in entries if e["path"] == "pena" and e["sanction"]["ranges"]}

    def heading_has(e, pat):
        return re.search(pat, e["heading"] or "", re.I) is not None

    qual = [e for e in custodial if e["path"] != "pena" and e["art"] in base and heading_has(e, r"qualificad")]
    culp = [e for e in custodial if e["path"] != "pena" and e["art"] in base and heading_has(e, r"culpos")]
    qual_below = [e for e in qual if lo(e["sanction"]) < lo(base[e["art"]]["sanction"]) or hi(e["sanction"]) < hi(base[e["art"]]["sanction"])]
    culp_above = [e for e in culp if hi(e["sanction"]) > hi(base[e["art"]]["sanction"])]

    WC = [ins["id"] for ins in G.INS if ins["role"] == "whiteCollar"] + ["CP"]
    WC_CP = {"168-A", "171", "177", "297", "298", "299", "304", "312", "313", "313-A", "313-B", "316", "317", "319", "321",
             "332", "333", "334", "334-A", "337-A", "337-B", "337-C", "337-E", "337-F", "337-G", "337-H", "337-I", "337-J",
             "337-K", "337-L", "337-M", "337-N", "337-O", "337-P", "359-A", "359-B", "359-C", "359-D", "359-E", "359-F",
             "359-G", "359-H", "288"}
    wc = [e for e in custodial if (e["ins"] != "CP" and e["ins"] in WC) or (e["ins"] == "CP" and e["art"].split(":")[1] in WC_CP)]

    def row(e):
        s = e["sanction"]
        return (e["art"], e["path"], prescricao(hi(s)), hi(s) <= 2 * YEAR, lo(s) <= YEAR, lo(s) < 4 * YEAR, hi(s) > 4 * YEAR)

    def lb(b):
        return "true" if b else "false"

    lean = [G.HEADER.replace("tools/generate.py", "tools/penalties_gen.py"),
            "\n".join("import BrPenal.Penalties.%s" % n for n in names) + "\n",
            "/-!\n# The penalties of the corpus, and what follows from them\n\n"
            "Every penalty the corpus states, read by the kernel from the words of its unit (`Penalties/P*.lean`), and the\n"
            "consequences the statutes attach to its range. Each theorem below is proved by the kernel (`decide`).\n-/\n",
            "namespace BrPenal\n",
            "/-- Every penalty in the corpus: a \"Pena - ...\" line, or a unit that states one inline (\"A pena é de reclusão, de 2 (dois) a\n"
            "8 (oito) anos, e multa, se ...\"). -/\n"
            "def penalties : List (Loc × Sanction) := " + " ++ ".join("Penalties.part%02d" % (k + 1) for k in range(len(chunks))) + "\n",
            "theorem penalties_length : penalties.length = %d := by decide +kernel\n" % len(entries),
            "/-- The custodial ones (a range of reclusão, detenção or prisão simples). -/\n"
            "def custodial : List (Loc × Sanction) := penalties.filter (fun p => !p.2.ranges.isEmpty)\n",
            "theorem custodial_length : custodial.length = %d := by decide +kernel\n" % len(custodial),
            "/-- No range runs backwards: every least is at most its most. -/\n"
            "theorem ranges_ordered : penalties.all (fun p => p.2.ranges.all (fun r => r.lo ≤ r.hi)) = %s := by decide +kernel\n" % lb(not inverted),
            "/-- How many custodial penalties prescribe in each of art. 109's periods (20, 16, 12, 8, 4 and 3 years). -/\n"
            "theorem prescription_census :\n    [20, 16, 12, 8, 4, 3].map (fun y => (custodial.filter (fun p => prescricao p.2.hi == y)).length) = %s := by\n  decide +kernel\n"
            % ("[" + ", ".join(str(presc.get(y, 0)) for y in (20, 16, 12, 8, 4, 3)) + "]"),
            "/-- Lei 9.099, art. 61: custodial penalties of lower offensive potential (maximum not above two years). -/\n"
            "theorem census_menorPotencial : (custodial.filter (fun p => menorPotencial p.2)).length = %d := by decide +kernel\n" % counts["menorPotencial"],
            "/-- Lei 9.099, art. 89: custodial penalties whose minimum allows the process to be suspended. -/\n"
            "theorem census_suspensao : (custodial.filter (fun p => suspensaoProcesso p.2)).length = %d := by decide +kernel\n" % counts["suspensaoProcesso"],
            "/-- CPP art. 28-A: custodial penalties whose minimum is below four years. -/\n"
            "theorem census_anpp : (custodial.filter (fun p => anppPena p.2)).length = %d := by decide +kernel\n" % counts["anpp"],
            "/-- CPP art. 313, I: custodial penalties whose maximum is above four years. -/\n"
            "theorem census_preventiva : (custodial.filter (fun p => preventivaPena p.2)).length = %d := by decide +kernel\n" % counts["preventiva"],
            "/-- The statutes' thresholds, as their words state them: the kernel finds each phrase in the unit cited. -/\n"
            "def thresholds : List (Loc × String) := [\n%s]\n" % ",\n".join("  (%s, %s)" % (G.loc(l, p)[0], lstr(q)) for l, p, q in THRESHOLDS),
            "theorem thresholds_words : thresholds.all (fun t => t.1.inForce corpus && quoted t.2 (t.1.words corpus)) = true := by\n  decide +kernel\n",
            "/-- Qualified forms (marginal heading \"... qualificado\") whose range is milder than the crime's base form, at\n"
            "either end. -/\n"
            "def qualifiedBelowBase : List (String × String) := %s\n" % G.lean_pairs([(e["art"], e["path"]) for e in qual_below]),
            "/-- Negligent forms (heading \"... culposo\") whose maximum is above the base form's. -/\n"
            "def negligentAboveBase : List (String × String) := %s\n" % G.lean_pairs([(e["art"], e["path"]) for e in culp_above]),
            "/-- The base form of each article: its caput's penalty. -/\n"
            "def baseOf (label : String) : Option Sanction :=\n  (penalties.find? (fun p => p.1.label == label && p.1.path == \"pena\")).map (·.2)\n",
            "/-- Every qualified form checked, and the ones milder than their base, proved. -/\n"
            "def qualifiedForms : List (Loc × Sanction) := [%s]\n" % ", ".join(
                "(%s, %s)" % (G.loc(e["art"], e["path"])[0], sanction_lean(e["sanction"])) for e in qual),
            "theorem qualified_checked : qualifiedForms.all (fun q => penalties.contains q) = true := by decide +kernel\n",
            "theorem qualified_below_base :\n    qualifiedForms.filterMap (fun q => match baseOf q.1.label with\n"
            "      | some b => if q.2.lo < b.lo || q.2.hi < b.hi then some (q.1.label, q.1.path) else none\n"
            "      | none => none) = qualifiedBelowBase := by decide +kernel\n",
            "/-- The white-collar, financial and money-laundering crimes: for each penalty, (article, unit, prescription in\n"
            "years, lower offensive potential, suspension of the process, minimum below four years for a non-prosecution\n"
            "agreement, maximum above four years for preventive detention). -/\n"
            "def whiteCollar : List (Loc × Sanction) := [%s]\n" % ",\n  ".join(
                "(%s, %s)" % (G.loc(e["art"], e["path"])[0], sanction_lean(e["sanction"])) for e in wc),
            "theorem whiteCollar_in_corpus : whiteCollar.all (fun q => penalties.contains q) = true := by decide +kernel\n",
            "def whiteCollarTable : List (String × String × Nat × Bool × Bool × Bool × Bool) :=\n    [%s]\n" % ",\n     ".join(
                "(%s, %s, %d, %s, %s, %s, %s)" % (lstr(r[0]), lstr(r[1]), r[2], lb(r[3]), lb(r[4]), lb(r[5]), lb(r[6])) for r in map(row, wc)),
            "theorem whiteCollar_table :\n    (whiteCollar.map (fun p => (p.1.label, p.1.path, prescricao p.2.hi, menorPotencial p.2, suspensaoProcesso p.2,\n"
            "      anppPena p.2, preventivaPena p.2)) == whiteCollarTable) = true := by decide +kernel\n",
            "end BrPenal\n"]
    (ROOT / "BrPenal/Penalties.lean").write_text("\n".join(lean), encoding="utf-8")

    res = {"counts": counts, "prescription": presc, "byReference": [(e["art"], e["path"], e["words"]) for e in by_ref],
           "qualifiedChecked": [(e["art"], e["path"]) for e in qual], "qualifiedBelowBase": [(e["art"], e["path"]) for e in qual_below],
           "negligentChecked": [(e["art"], e["path"]) for e in culp], "negligentAboveBase": [(e["art"], e["path"]) for e in culp_above],
           "whiteCollar": [dict(zip(("art", "path", "prescricao", "menorPotencial", "suspensao", "anpp", "preventiva"), row(e)),
                                heading=e["heading"], words=e["words"]) for e in wc],
           "entries": [{k: e[k] for k in ("art", "path", "heading", "words", "sanction", "inline")} for e in entries]}
    (ROOT / "results/penalties.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(ROOT / "results/penalties.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["article", "unit", "heading", "custody", "min", "max", "fine", "prescription_years", "lower_offensive_potential",
                    "suspension_of_process", "anpp_min_below_4y", "preventive_max_above_4y", "words"])
        for e in entries:
            s = e["sanction"]
            r0 = s["ranges"][0] if s["ranges"] else None
            w.writerow([e["art"], e["path"], e["heading"], r0["custody"] if r0 else "", dur(lo(s)) if r0 else "", dur(hi(s)) if r0 else "",
                        s["fine"], prescricao(hi(s)) if r0 else "", hi(s) <= 2 * YEAR if r0 else "", lo(s) <= YEAR if r0 else "",
                        lo(s) < 4 * YEAR if r0 else "", hi(s) > 4 * YEAR if r0 else "", e["words"]])
    print(json.dumps(counts), "prescription", presc)
    print("by reference:", [(e["art"], e["path"], e["words"][:60]) for e in by_ref])
    print("qualified", len(qual), "below base", [(e["art"], e["path"]) for e in qual_below])
    print("negligent", len(culp), "above base", [(e["art"], e["path"]) for e in culp_above])
    print("white collar", len(wc))


THRESHOLDS = [
    ("CP:109", "I", "em vinte anos, se o máximo da pena é superior a doze"),
    ("CP:109", "II", "em dezesseis anos, se o máximo da pena é superior a oito anos e não excede a doze"),
    ("CP:109", "III", "em doze anos, se o máximo da pena é superior a quatro anos e não excede a oito"),
    ("CP:109", "IV", "em oito anos, se o máximo da pena é superior a dois anos e não excede a quatro"),
    ("CP:109", "V", "em quatro anos, se o máximo da pena é igual a um ano ou, sendo superior, não excede a dois"),
    ("CP:109", "VI", "em 3 (três) anos, se o máximo da pena é inferior a 1 (um) ano"),
    ("L9099:61", "", "pena máxima não superior a 2 (dois) anos"),
    ("L9099:89", "", "pena mínima cominada for igual ou inferior a um ano"),
    ("CPP:28-A", "", "pena mínima inferior a 4 (quatro) anos"),
    ("CPP:313", "I", "pena privativa de liberdade máxima superior a 4 (quatro) anos"),
]

if __name__ == "__main__":
    main()
