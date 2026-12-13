import BrPenal.Corpus
import BrPenal.Penalties

/-!
# The law's logic, where the words can be modelled exactly

Short models of provisions whose words set a condition or a figure precisely enough to reason about. Each model is
tied to the official words: a theorem checks the quoted phrase occurs in the unit, so the model cannot drift from the
text it models.

* **CP art. 213, § 1º** (rape, qualified form, Lei nº 12.015/2009): "se a vítima é menor de 18 (dezoito) ou maior
  de 14 (catorze) anos". Joined by "ou", the two bounds cover every age: the condition holds for every victim, so as
  written the qualified penalty (8 to 12 years) reaches every rape, and the simple form's (6 to 10 years) is never the
  one that applies when the victim's age decides. The law means "e" (between 14 and 18), as arts. 218-B, § 2º, I,
  227, § 1º and 230, § 1º of the same Code write it. A slip of the law: Lei nº 12.015/2009 printed "ou".
* **CP art. 109** (prescription): the six bands cover every maximum and never overlap (`art109_partition`, in
  `Kernel/Penalty.lean`), and here, with the penalties as read: no crime of the corpus prescribes in less than three
  years, and every penalty's band is the one its maximum falls in.
-/

namespace BrPenal.Logic

open BrPenal

/-! ## CP art. 213, § 1º -/

/-- The words, as the compilation prints them (the kernel checks them against the corpus below). -/
def art213p1 : String :=
  "se a vítima é menor de 18 (dezoito) ou maior de 14 (catorze) anos"

theorem art213p1_words : quoted art213p1 (wordsAt corpus "CP:213" "p1") = true := by decide +kernel

/-- The condition as written: under 18 or over 14 (ages in whole years). -/
def asWritten (age : Nat) : Prop := age < 18 ∨ age > 14

/-- The condition as the Code writes it elsewhere: under 18 and over 14. -/
def asMeant (age : Nat) : Prop := age < 18 ∧ age > 14

/-- As written, every age meets it. -/
theorem asWritten_always (age : Nat) : asWritten age := by
  unfold asWritten; omega

/-- As meant, it singles out ages 15 to 17. -/
theorem asMeant_iff (age : Nat) : asMeant age ↔ 15 ≤ age ∧ age ≤ 17 := by
  unfold asMeant; omega

/-- The two readings part for every victim outside 15 to 17: a victim of 30 meets the condition as written and not
as meant. -/
theorem readings_differ : asWritten 30 ∧ ¬ asMeant 30 := by
  unfold asWritten asMeant; omega

/-- The same Code writes the age band with "e" where it means it (art. 218-B, § 2º, I; art. 227, § 1º; art. 230,
§ 1º): the kernel finds "maior de 14 (catorze) e menor de 18 (dezoito) anos" or "maior de 14 (quatorze) e menor de
18 (dezoito) anos" in at least one of them. -/
theorem elsewhere_e :
    (quoted "maior de 14 (catorze) e menor de 18 (dezoito)" (wordsAt corpus "CP:227" "p1") ||
     quoted "maior de 14 (quatorze) e menor de 18 (dezoito)" (wordsAt corpus "CP:227" "p1") ||
     quoted "maior de 14 (catorze) e menor de 18 (dezoito)" (wordsAt corpus "CP:230" "p1") ||
     quoted "maior de 14 (quatorze) e menor de 18 (dezoito)" (wordsAt corpus "CP:230" "p1")) = true := by
  decide +kernel

/-! ## CP art. 337-P: a floor above the ceiling

Art. 337-P (Lei nº 14.133/2021) says the fine for the procurement crimes "seguirá a metodologia de cálculo prevista
neste Código e não poderá ser inferior a 2% (dois por cento) do valor do contrato". The Code's method caps a fine: at
most 360 dias-multa (art. 49), each worth at most five times the minimum wage (art. 49, § 1º), the whole raised at most
to three times (art. 60, § 1º): 5,400 minimum wages. Two per cent of a contract above 270,000 minimum wages is more
than that. For such a contract the two rules of art. 337-P cannot both be followed, and nothing says which wins. -/

theorem art337P_words :
    (quoted "não poderá ser inferior a 2% (dois por cento) do valor do contrato" (wordsAt corpus "CP:337-P" "") &&
     quoted "seguirá a metodologia de cálculo prevista neste Código" (wordsAt corpus "CP:337-P" "") &&
     quoted "no máximo, de 360 (trezentos e sessenta) dias-multa" (wordsAt corpus "CP:49" "") &&
     quoted "nem superior a 5 (cinco) vezes esse salário" (wordsAt corpus "CP:49" "p1") &&
     quoted "aumentada até o triplo" (wordsAt corpus "CP:60" "p1")) = true := by decide +kernel

/-- The most the Code's method allows, in minimum wages: 360 days × 5 minimum wages × 3. -/
def fineCap : Nat := 360 * 5 * 3

/-- Art. 337-P's floor for a contract of `v` minimum wages, times 100 (two per cent, kept in whole numbers). -/
def floorTimes100 (v : Nat) : Nat := 2 * v

/-- Above 270,000 minimum wages the floor exceeds the cap: no fine meets both. -/
theorem art337P_floor_above_cap (v : Nat) (h : 270000 < v) : fineCap * 100 < floorTimes100 v := by
  unfold fineCap floorTimes100; omega

/-- A contract of 300,000 minimum wages: the floor is 6,000 minimum wages, the cap 5,400. -/
theorem art337P_example : fineCap = 5400 ∧ floorTimes100 300000 = 6000 * 100 := by decide

/-! ## CP arts. 44, 54 and 60: two limits for one substitution

Lei nº 9.714/1998 rewrote art. 44: a custodial penalty is replaced by restrictive penalties when it is "não superior a
quatro anos" (I), and by a fine, or by one restrictive penalty, when it is "igual ou inferior a um ano" (§ 2º). It left
art. 54 (restrictive penalties replace a custodial penalty "fixada em quantidade inferior a 1 (um) ano") and art. 60,
§ 2º (a custodial penalty "não superior a 6 (seis) meses" may be replaced by a fine) as the 1984 reform wrote them,
when art. 44 said the same. Both pairs are printed in force, and neither says which limit governs. Durations in days,
a year as 360 (as in `Kernel/Penalty.lean`). -/

theorem substitution_words :
    (quoted "fixada em quantidade inferior a 1 (um) ano" (wordsAt corpus "CP:54" "") &&
     quoted "em substituição à pena privativa de liberdade" (wordsAt corpus "CP:54" "") &&
     quoted "substituem as privativas de liberdade" (wordsAt corpus "CP:44" "") &&
     quoted "aplicada pena privativa de liberdade não superior a quatro anos" (wordsAt corpus "CP:44" "I") &&
     quoted "Na condenação igual ou inferior a um ano, a substituição pode ser feita por multa" (wordsAt corpus "CP:44" "p2") &&
     quoted "não superior a 6 (seis) meses, pode ser substituída pela de multa" (wordsAt corpus "CP:60" "p2")) = true := by
  decide +kernel

/-- Art. 54: restrictive penalties replace an intentional crime's custodial penalty below one year. -/
def art54 (days : Nat) : Prop := days < 360
/-- Art. 44, I: restrictive penalties replace one not above four years (no violence or grave threat). -/
def art44I (days : Nat) : Prop := days ≤ 4 * 360
/-- Art. 60, § 2º: a fine replaces a custodial penalty not above six months. -/
def art60p2 (days : Nat) : Prop := days ≤ 180
/-- Art. 44, § 2º: a fine replaces one not above one year. -/
def art44p2 (days : Nat) : Prop := days ≤ 360

/-- A two-year penalty: art. 44, I allows the substitution, art. 54 does not; and the two limits part for every
penalty from one to four years. -/
theorem art54_vs_art44 : art44I 720 ∧ ¬ art54 720 ∧ ∀ d, 360 ≤ d → d ≤ 1440 → art44I d ∧ ¬ art54 d := by
  unfold art44I art54; refine ⟨by omega, by omega, fun d h1 h2 => ⟨by omega, by omega⟩⟩

/-- A nine-month penalty: art. 44, § 2º allows a fine, art. 60, § 2º does not; and they part for every penalty above
six months up to a year. -/
theorem art60p2_vs_art44p2 : art44p2 270 ∧ ¬ art60p2 270 ∧ ∀ d, 180 < d → d ≤ 360 → art44p2 d ∧ ¬ art60p2 d := by
  unfold art44p2 art60p2; refine ⟨by omega, by omega, fun d h1 h2 => ⟨by omega, by omega⟩⟩

/-! ## CP art. 226: two increases for one circumstance

Art. 226 raises the penalty of the crimes against sexual dignity "de quarta parte, se o crime é cometido com o concurso
de 2 (duas) ou mais pessoas" (I) and "de 1/3 (um terço) a 2/3 (dois terços), se o crime é praticado: mediante concurso
de 2 (dois) ou mais agentes" (IV, a). Every crime committed by two or more meets both, and the fractions do not
overlap: a quarter is below a third. Nothing says which applies. Fractions in twelfths. -/

theorem art226_words :
    (quoted "de quarta parte, se o crime é cometido com o concurso de 2 (duas) ou mais pessoas" (wordsAt corpus "CP:226" "I") &&
     quoted "de 1/3 (um terço) a 2/3 (dois terços), se o crime é praticado:" (wordsAt corpus "CP:226" "IV") &&
     quoted "mediante concurso de 2 (dois) ou mais agentes" (wordsAt corpus "CP:226" "IV/a")) = true := by decide +kernel

/-- Inciso I's increase, in twelfths: a quarter. -/
def incisoI : Nat := 3
/-- Inciso IV's range, in twelfths: a third to two thirds. -/
def incisoIV (k : Nat) : Prop := 4 ≤ k ∧ k ≤ 8

/-- The quarter of inciso I is outside the range of inciso IV: no increase satisfies both. -/
theorem art226_disjoint : ¬ incisoIV incisoI := by unfold incisoIV incisoI; omega

/-! ## CP art. 109, over the penalties as read -/

/-- Every custodial penalty of the corpus prescribes in one of art. 109's six periods. -/
theorem every_penalty_has_a_period :
    custodial.all (fun p => [20, 16, 12, 8, 4, 3].contains (prescricao p.2.hi)) = true := by decide +kernel

end BrPenal.Logic
