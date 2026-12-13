#!/usr/bin/env python3
"""Write BrConst/Quantities.lean: shares, schedules, ages and quorums of the Constitution, read by the kernel from the
words, and the sums and orders they must satisfy.

Each figure is named by its unit and its exact words; the kernel checks the words are printed there and reads their
value (`BrConst/Kernel/Quantity.lean`). This program only chooses which figures to put side by side; it checks the
words occur (so a change in the text stops the build here first), and the kernel proves the rest.

Output: BrConst/Quantities.lean, results/quantities.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate as G  # noqa: E402

ROOT = G.ROOT


def F(label, path, words):
    u = G.unit_at(label, path)
    if u is None or words not in u["words"]:
        raise SystemExit(f"figure not printed: {label} {path!r}: {words!r}")
    return (label, path, words)


def lean_fig(f):
    return "⟨%s, %s, %s⟩" % (G.lstr(f[0]), G.lstr(f[1]), G.lstr(f[2]))


def lean_figs(fs):
    return "[" + ",\n   ".join(lean_fig(f) for f in fs) + "]"


GROUPS = []


def group(name, doc, defs, theorems):
    GROUPS.append((name, doc, defs, theorems))


# A. CF art. 159, I: the shares of the income tax and IPI
s159 = [F("CF:159", "I/a", "vinte e um inteiros e cinco décimos por cento"),
        F("CF:159", "I/b", "vinte e dois inteiros e cinco décimos por cento"),
        F("CF:159", "I/c", "três por cento"),
        F("CF:159", "I/d", "um por cento"),
        F("CF:159", "I/e", "1% (um por cento)"),
        F("CF:159", "I/f", "1% (um por cento)")]
t159 = F("CF:159", "I", "50% (cinquenta por cento)")
group("revenueSharing",
      "Art. 159, I: the Union hands over 50% of the income tax, the IPI and the tax of art. 153, VIII, \"da seguinte forma\": "
      "alíneas a to f. The six shares, four printed in words alone and two in digits and words, add up to the 50% of the caput.",
      [("cf159_shares", s159), ("cf159_total", [t159])],
      ["theorem cf159_read : figsRead corpus (cf159_shares ++ cf159_total) (fun w => (pctValue w).isSome) = true := by decide +kernel",
       "theorem cf159_values : cf159_shares.map Fig.pct = [21500, 22500, 3000, 1000, 1000, 1000] := by decide +kernel",
       "/-- The shares of art. 159, I, a to f add up to the total of its caput. -/\n"
       "theorem cf159_shares_sum : sumPct cf159_shares = sumPct cf159_total := by decide +kernel"])

# B. CF art. 212-A, V: the Union's complement to FUNDEB
s212a = [F("CF:212-A", "V/a", "10 (dez) pontos percentuais"),
         F("CF:212-A", "V/b", "10,5 (dez inteiros e cinco décimos) pontos percentuais"),
         F("CF:212-A", "V/c", "2,5 (dois inteiros e cinco décimos) pontos percentuais")]
t212a = F("CF:212-A", "V", "23% (vinte e três por cento)")
group("fundeb",
      "Art. 212-A, V: the Union's complement to the education funds (FUNDEB) is at least 23%, \"distribuída da seguinte "
      "forma\": 10, 10,5 and 2,5 percentage points.",
      [("cf212A_parts", s212a), ("cf212A_total", [t212a])],
      ["theorem cf212A_read : figsRead corpus (cf212A_parts ++ cf212A_total) (fun w => (pctValue w).isSome) = true := by decide +kernel",
       "/-- The three parts of art. 212-A, V add up to its 23%. -/\n"
       "theorem cf212A_sum : sumPct cf212A_parts = sumPct cf212A_total := by decide +kernel"])

# C. ADCT art. 60: the phase-in of the complement, 2021 to 2026
tot60 = [F("ADCT:60", "I", "12% (doze por cento)"), F("ADCT:60", "II", "15% (quinze por cento)"),
         F("ADCT:60", "III", "17% (dezessete por cento)"), F("ADCT:60", "IV", "19% (dezenove por cento)"),
         F("ADCT:60", "V", "21% (vinte e um por cento)"), F("ADCT:60", "VI", "23% (vinte e três por cento)")]
b60 = [F("ADCT:60", "p1/I", "2 (dois) pontos percentuais"), F("ADCT:60", "p1/II", "5 (cinco) pontos percentuais"),
       F("ADCT:60", "p1/III", "6,25 (seis inteiros e vinte e cinco centésimos) pontos percentuais"),
       F("ADCT:60", "p1/IV", "7,5 (sete inteiros e cinco décimos) pontos percentuais"),
       F("ADCT:60", "p1/V", "9 (nove) pontos percentuais"),
       F("ADCT:60", "p1/VI", "10,5 (dez inteiros e cinco décimos) pontos percentuais")]
c60 = [F("ADCT:60", "p2/I", "0,75 (setenta e cinco centésimos) ponto percentual"),
       F("ADCT:60", "p2/II", "1,5 (um inteiro e cinco décimos) ponto percentual"),
       F("ADCT:60", "p2/III", "2 (dois) pontos percentuais"),
       F("ADCT:60", "p2/IV", "2,5 (dois inteiros e cinco décimos) pontos percentuais")]
group("fundebPhaseIn",
      "ADCT art. 60 phases the complement of art. 212-A, V in over six years: the total by year (incisos I to VI), the part "
      "of alínea b by year (§ 1º, I to VI) and the part of alínea c from the third year (§ 2º, I to IV). The part of alínea a "
      "is the fixed 10 points of art. 212-A, V, a. Each year's total is the sum of its parts, the totals rise every year, and "
      "the last year meets the permanent text: 23% in all, 10,5 points for alínea b and 2,5 for alínea c.",
      [("adct60_total", tot60), ("adct60_b", b60), ("adct60_c", c60)],
      ["theorem adct60_read : figsRead corpus (adct60_total ++ adct60_b ++ adct60_c) (fun w => (pctValue w).isSome) = true := by decide +kernel",
       "/-- Year by year, the total is the 10 points of alínea a plus the parts of alíneas b and c (c from the third year). -/\n"
       "theorem adct60_years : (List.range 6).all (fun k =>\n"
       "    ((adct60_total[k]?).map Fig.pct).getD 0 ==\n"
       "      (cf212A_parts[0]?.map Fig.pct).getD 0 + ((adct60_b[k]?).map Fig.pct).getD 0 +\n"
       "        (if k < 2 then 0 else ((adct60_c[k - 2]?).map Fig.pct).getD 0)) = true := by decide +kernel",
       "theorem adct60_rising : strictlyIncreasing (adct60_total.map Fig.pct) = true := by decide +kernel",
       "/-- The schedule ends where the permanent text stands. -/\n"
       "theorem adct60_meets_212A : (adct60_total.getLast?.map Fig.pct) = (cf212A_total.head?.map Fig.pct) ∧\n"
       "    (adct60_b.getLast?.map Fig.pct) = (cf212A_parts[1]?.map Fig.pct) ∧\n"
       "    (adct60_c.getLast?.map Fig.pct) = (cf212A_parts[2]?.map Fig.pct) := by decide +kernel"])

# D. ADCT art. 128: ICMS and ISS rates phased down, 2029 to 2032
f128 = [F("ADCT:128", "I", "9/10 (nove décimos)"), F("ADCT:128", "II", "8/10 (oito décimos)"),
        F("ADCT:128", "III", "7/10 (sete décimos)"), F("ADCT:128", "IV", "6/10 (seis décimos)")]
y128 = [F("ADCT:128", "I", "2029"), F("ADCT:128", "II", "2030"), F("ADCT:128", "III", "2031"), F("ADCT:128", "IV", "2032")]
p128 = [F("ADCT:128", "", "2029"), F("ADCT:128", "", "2032")]
group("icmsIssPhaseDown",
      "ADCT art. 128 (EC 132/2023): \"De 2029 a 2032\" the ICMS and ISS rates are fixed at falling proportions of the rates "
      "in force: 9/10, 8/10, 7/10, 6/10, one per year. The proportions fall every year, the years are consecutive, and they "
      "cover the caput's period exactly.",
      [("adct128_fractions", f128), ("adct128_years", y128), ("adct128_period", p128)],
      ["theorem adct128_read : figsRead corpus adct128_fractions (fun w => (fracValue w).isSome) = true ∧\n"
       "    figsRead corpus (adct128_years ++ adct128_period) (fun w => (natValue w).isSome) = true := by decide +kernel",
       "theorem adct128_falling : strictlyDecreasing (adct128_fractions.map (fun f => f.frac.1 * 10 / f.frac.2)) = true := by decide +kernel",
       "theorem adct128_years_consecutive : adct128_years.map Fig.num = [2029, 2030, 2031, 2032] ∧\n"
       "    adct128_period.map Fig.num = [2029, 2032] := by decide +kernel"])

# E. ADCT art. 131: the retention of the IBS, 2029 to 2077
p131 = [F("ADCT:131", "", "2029"), F("ADCT:131", "", "2077")]
r131 = [F("ADCT:131", "p1/I", "80% (oitenta por cento)"), F("ADCT:131", "p1/II", "90% (noventa por cento)")]
y131 = [F("ADCT:131", "p1/I", "2029"), F("ADCT:131", "p1/I", "2032"), F("ADCT:131", "p1/II", "2033"),
        F("ADCT:131", "p1/III", "2034"), F("ADCT:131", "p1/III", "2077")]
k131 = [F("ADCT:131", "p1/III", "1/45 (um quarenta e cinco avos)")]
group("ibsRetention",
      "ADCT art. 131 (EC 132/2023): \"De 2029 a 2077\" part of the IBS is retained and shared out by past revenue: 80% from "
      "2029 to 2032, 90% in 2033, and from 2034 to 2077 the 2033 percentage reduced by 1/45 a year. The steps cover the "
      "caput's period without gap or overlap, and the reduction leaves a positive share in 2077 and none in 2078, the first "
      "year after the period: 44 reductions of 1/45 from 2034 to 2077, the 45th would fall in 2078.",
      [("adct131_period", p131), ("adct131_rates", r131), ("adct131_years", y131), ("adct131_step", k131)],
      ["theorem adct131_read : figsRead corpus (adct131_period ++ adct131_years) (fun w => (natValue w).isSome) = true ∧\n"
       "    figsRead corpus adct131_rates (fun w => (pctValue w).isSome) = true ∧\n"
       "    figsRead corpus adct131_step (fun w => (fracValue w).isSome) = true := by decide +kernel",
       "theorem adct131_steps_cover : adct131_years.map Fig.num = [2029, 2032, 2033, 2034, 2077] ∧\n"
       "    adct131_period.map Fig.num = [2029, 2077] := by decide +kernel",
       "/-- From 2034 to 2077 there are fewer reductions than the 45 that would bring the share to nothing: the share is still\n"
       "positive in the last year of the period, and the next reduction, in the first year after it, ends it. -/\n"
       "theorem adct131_reduction_ends_with_period :\n"
       "    (match adct131_years[3]?, adct131_years[4]?, adct131_step.head?, adct131_period[1]? with\n"
       "     | some a, some b, some s, some e => b.num - a.num + 1 < s.frac.2 && a.num + s.frac.2 == e.num + 2 && s.frac.1 == 1\n"
       "     | _, _, _, _ => false) = true := by decide +kernel"])

# F. Appointment ages and compulsory retirement
wins = [("CF:73", "p1/I", "trinta e cinco", "setenta"), ("CF:101", "", "trinta e cinco", "setenta"),
        ("CF:104", "pu", "trinta e cinco", "setenta"), ("CF:107", "", "trinta", "setenta"),
        ("CF:111-A", "", "trinta e cinco", "setenta"), ("CF:115", "", "trinta", "setenta"),
        ("CF:123", "pu", "trinta e cinco", "setenta")]
lo = [F(l, p, "mais de " + a + " e menos de") for l, p, a, b in wins]
hi = [F(l, p, "menos de " + b + " anos") for l, p, a, b in wins]
ret = [F("CF:40", "p1/II", "75 (setenta e cinco)")]
group("appointmentAges",
      "The courts and the TCU whose members must be \"mais de trinta e cinco (or trinta) e menos de setenta anos\" when "
      "appointed (arts. 73, § 1º, I; 101; 104; 107; 111-A; 115; 123): every window is open (its lower age below its upper "
      "age), every upper age is 70 (EC 122/2022 raised it from 65, and reached all seven), and every window closes at least "
      "five years before the compulsory retirement age of 75 (art. 40, § 1º, II).",
      [("windowLow", lo), ("windowHigh", hi), ("retirement", ret)],
      ["def lowAge (f : Fig) : Nat := (natValue ((String.mk ((f.words.drop 8).data.reverse.drop 11).reverse))).getD 0",
       "def highAge (f : Fig) : Nat := (natValue ((String.mk ((f.words.drop 9).data.reverse.drop 5).reverse))).getD 0",
       "theorem windows_read : windowLow.all (fun f => f.printed corpus && lowAge f > 0) &&\n"
       "    windowHigh.all (fun f => f.printed corpus && highAge f > 0) && figsRead corpus retirement (fun w => (natValue w).isSome) = true := by decide +kernel",
       "theorem windows_values : windowLow.map lowAge = [35, 35, 35, 30, 35, 30, 35] ∧ windowHigh.map highAge = [70, 70, 70, 70, 70, 70, 70] := by decide +kernel",
       "theorem windows_open : (windowLow.zip windowHigh).all (fun p => lowAge p.1 < highAge p.2) = true := by decide +kernel",
       "/-- Every appointee can serve at least five years before compulsory retirement. -/\n"
       "theorem windows_before_retirement : windowHigh.all (fun f => highAge f + 5 ≤ (retirement.head?.map Fig.num).getD 0) = true := by decide +kernel"])

# G. Eligibility ages
elig = [F("CF:14", "p3/VI/a", "trinta e cinco"), F("CF:14", "p3/VI/b", "trinta"), F("CF:14", "p3/VI/c", "vinte e um"),
        F("CF:14", "p3/VI/d", "dezoito")]
vote = [F("CF:14", "p1/I", "dezoito")]
group("eligibilityAges",
      "Art. 14, § 3º, VI: the minimum ages to be elected fall from the highest office to the lowest (35, 30, 21, 18), and the "
      "lowest is the age at which voting becomes compulsory (art. 14, § 1º, I: \"maiores de dezoito anos\").",
      [("eligibility", elig), ("votingAge", vote)],
      ["theorem eligibility_read : figsRead corpus (eligibility ++ votingAge) (fun w => (natValue w).isSome) = true := by decide +kernel",
       "theorem eligibility_values : eligibility.map Fig.num = [35, 30, 21, 18] := by decide +kernel",
       "theorem eligibility_falling : strictlyDecreasing (eligibility.map Fig.num) = true := by decide +kernel",
       "theorem eligibility_floor_is_voting_age : eligibility.getLast?.map Fig.num = votingAge.head?.map Fig.num := by decide +kernel"])

# H. Quorums
q = [F("CF:69", "", "maioria absoluta"), F("CF:60", "p2", "três quintos"), F("CF:86", "", "dois terços")]
group("quorums",
      "The ladder of quorums: complementary laws by absolute majority (art. 69), constitutional amendments by three fifths "
      "(art. 60, § 2º), the admission of a charge against the President by two thirds (art. 86). An absolute majority is read "
      "as one half, which the votes must exceed.",
      [("quorums", q)],
      ["def quorumOf (f : Fig) : Nat × Nat := if f.words == \"maioria absoluta\" then (1, 2) else f.frac",
       "theorem quorums_read : quorums.all (fun f => f.printed corpus && (f.words == \"maioria absoluta\" || (fracValue f.words).isSome)) = true := by decide +kernel",
       "theorem quorums_values : quorums.map quorumOf = [(1, 2), (3, 5), (2, 3)] := by decide +kernel",
       "theorem quorums_ladder : (match quorums.map quorumOf with\n"
       "    | [a, b, c] => fracLt a b && fracLt b c\n"
       "    | _ => false) = true := by decide +kernel"])

# I. Minimum spending and other shares, read
mins = [F("CF:198", "p2/I", "15% (quinze por cento)"), F("CF:212", "", "vinte e cinco por cento"),
        F("CF:166", "p9", "2% (dois por cento)"), F("CF:166", "p12", "1% (um por cento)"),
        F("CF:212-A", "XI", "70% (setenta por cento)"), F("CF:159", "II", "10% (dez por cento)"),
        F("CF:159", "III", "29% (vinte e nove por cento)"), F("CF:159", "p3", "25% (vinte e cinco por cento)"),
        F("CF:159", "p4", "vinte e cinco por cento")]
group("minimums",
      "Other shares and minimums, read by the kernel: health (art. 198, § 2º, I), education (art. 212), budget amendments "
      "(art. 166, §§ 9º and 12), teachers' pay (art. 212-A, XI), the IPI-export and CIDE shares and their onward shares to "
      "the Municipalities (art. 159, II, III, §§ 3º and 4º).",
      [("minimums", mins)],
      ["theorem minimums_read : figsRead corpus minimums (fun w => (pctValue w).isSome) = true := by decide +kernel",
       "theorem minimums_values : minimums.map Fig.pct = [15000, 25000, 2000, 1000, 70000, 10000, 29000, 25000, 25000] := by decide +kernel"])


# J. Bracket tables (tools/brackets.py finds them; the kernel reads every bound and finds the faults itself)
import brackets as BR  # noqa: E402

BRACKETS = []


def lean_row(path, label, bs):
    return "⟨%s, %s, [%s]⟩" % (G.lstr(label), G.lstr(path), ", ".join("⟨%s, %s⟩" % (G.lstr(c), G.lstr(f)) for _, _, _, c, f in bs))


def brackets():
    corpus = json.loads((ROOT / "data/corpus.json").read_text(encoding="utf-8"))
    names = {"CF:29": ("cf29_councillors", "Art. 29, IV: the number of municipal councillors by population, 24 brackets (EC 58/2009)"),
             "CF:29-A": ("cf29A_spending", "Art. 29-A: the ceiling on a municipal legislature's spending, as a share of revenue, by population, 6 brackets (EC 58/2009)")}
    for t in BR.tables(corpus):
        if t["unit"] != "habitantes":
            continue
        name, doc = names.get(t["art"], ("brackets_" + G.ident(t["art"])[4:], t["art"]))
        for path, bs in t["rows"]:
            u = G.unit_at(t["art"], path)
            for _, _, _, c, f in bs:
                if (c + " " + f) not in u["words"]:
                    raise SystemExit(f"bound not printed: {t['art']} {path} {c} {f}")
        BRACKETS.append({"name": name, "doc": doc, "art": t["art"], "rows": t["rows"], "faults": BR.faults(t)})


def bracket_lean():
    out = []
    for b in BRACKETS:
        out.append("/-- %s. -/\ndef %s : List Row := [\n  %s]\n" % (b["doc"], b["name"], ",\n  ".join(lean_row(p, b["art"], bs) for p, bs in b["rows"])))
        out.append("theorem %s_read : %s.all (Row.printed corpus) = true := by decide +kernel\n" % (b["name"], b["name"]))
        fl = "[" + ", ".join("(%d, [%s])" % (n, ", ".join(G.lstr(x) for x in k)) for n, k in b["faults"]) + "]"
        out.append("/-- The values at or beside a bound that fall in two brackets, or in none. -/\n"
                   "theorem %s_boundaries : boundaryFaults %s = %s := by decide +kernel\n" % (b["name"], b["name"], fl))
    return out


def main():
    brackets()
    out = [G.HEADER, "import BrConst.Corpus\nimport BrConst.Kernel.Quantity\n",
           "/-!\n# Quantities\n\nShares of revenue, minimum spending, phase-in schedules, ages and quorums, each read by the kernel from the "
           "words of\nthe unit that prints it (`BrConst/Kernel/Quantity.lean`), and the sums and orders they satisfy. A figure "
           "printed in\ndigits and words is read only when the two agree.\n-/\n", "set_option maxRecDepth 4000\n", "namespace BrConst\n"]
    res = []
    for name, doc, defs, ths in GROUPS:
        out.append("/-! ## %s\n\n%s\n-/\n" % (name, doc))
        for dn, fs in defs:
            out.append("def %s : List Fig :=\n  %s\n" % (dn, lean_figs(fs)))
        out += [t + "\n" for t in ths]
        res.append({"group": name, "doc": doc, "figures": {dn: [list(f) for f in fs] for dn, fs in defs},
                    "theorems": [t.split(":")[0].split()[-1] if t.startswith("theorem") else "" for t in ths]})
    out.append("/-! ## Bracket tables\n\nSibling units that split the population of a Município into ranges (`Row`, `boundaryFaults` in "
               "`BrConst/Kernel/Quantity.lean`). The kernel reads every bound from the words and lists the values at or beside a bound "
               "that fall in two brackets (two figures for one case) or in none (a gap).\n-/\n")
    out += bracket_lean()
    out.append("end BrConst\n")
    (ROOT / "BrConst/Quantities.lean").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/quantities.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "results/brackets.json").write_text(json.dumps([{k: v for k, v in b.items()} for b in BRACKETS], ensure_ascii=False, indent=1),
                                                encoding="utf-8")
    print("quantity groups", len(GROUPS), "figures", sum(len(fs) for _, _, d, _ in GROUPS for _, fs in d))


if __name__ == "__main__":
    main()
