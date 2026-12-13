import BrPenal.Cases.Legality
import BrPenal.Kernel.Penalty

/-!
# CPP art. 28-A. Acordo de não persecução penal (ANPP)

The model tests permission to propose at this stage. The adjusted minimum
comes from the caller after the increases and decreases in § 1. Treat the
insignificance proviso in § 2 II as applying to both limbs of that inciso.
-/

namespace BrPenal.Cases.Agreement

open Reasoning

structure Facts where
  ageAtOffense : Option Nat := none
  adjustedMinimumDays : Option Nat := none
  shouldArchive : Option Bool := none
  formalDetailedConfession : Option Bool := none
  violenceOrGraveThreat : Option Bool := none
  necessaryAndSufficient : Judgment := .pending
  transactionAvailable : Option Bool := none
  recidivist : Option Bool := none
  habitualRepeatedOrProfessional : Judgment := .pending
  insignificantPriorOffenses : Judgment := .pending
  priorBenefitWithinFiveYears : Option Bool := none
  domesticOrGenderBar : Option Bool := none
  deriving Repr

inductive Reason where
  | offenseAge | minimum | archive | confession | violence | sufficiency | transaction
  | recidivism | pattern | insignificance | recentBenefit | protectedContext
  deriving Repr, DecidableEq

def minimum (days : Option Nat) : Check Reason :=
  fact .minimum (days.map fun d => decide (d < 4 * year))

def history (c : Facts) : Check Reason :=
  either (both (absent .recidivism c.recidivist)
    (exceptWhen .pattern (judgment .pattern c.habitualRepeatedOrProfessional)))
    (judgment .insignificance c.insignificantPriorOffenses)

def conditions (c : Facts) : List (Check Reason) :=
  [Legality.age .offenseAge c.ageAtOffense, minimum c.adjustedMinimumDays, absent .archive c.shouldArchive,
   fact .confession c.formalDetailedConfession, absent .violence c.violenceOrGraveThreat,
   judgment .sufficiency c.necessaryAndSufficient, absent .transaction c.transactionAvailable,
   history c, absent .recentBenefit c.priorBenefitWithinFiveYears,
   absent .protectedContext c.domesticOrGenderBar]

def propose (c : Facts) : Decision Reason :=
  conclude .permission (requireAll (conditions c))

theorem quotes :
    [("", "Não sendo caso de arquivamento"), ("", "confessado formal e circunstancialmente"),
     ("", "sem violência ou grave ameaça e com pena mínima inferior a 4 (quatro) anos"),
     ("", "poderá propor acordo de não persecução penal, desde que necessário e suficiente"),
     ("p1", "serão consideradas as causas de aumento e diminuição aplicáveis ao caso concreto"),
     ("p2", "não se aplica nas seguintes hipóteses"),
     ("p2/I", "se for cabível transação penal"),
     ("p2/II", "se o investigado for reincidente ou"),
     ("p2/II", "habitual, reiterada ou profissional, exceto se insignificantes as infrações penais pretéritas"),
     ("p2/III", "beneficiado nos 5 (cinco) anos anteriores ao cometimento da infração"),
     ("p2/IV", "violência doméstica ou familiar, ou praticados contra a mulher por razões da condição de sexo feminino")].all
       (fun (p, q) => cites "CPP:28-A" p q) = true := by decide +kernel

theorem history_iff (c : Facts) : history c = .ok () ↔
    (c.recidivist = some false ∧ c.habitualRepeatedOrProfessional = .denied) ∨
      c.insignificantPriorOffenses = .affirmed := by
  cases h : c.habitualRepeatedOrProfessional <;> simp [history, h, judgment] <;>
    cases c.insignificantPriorOffenses <;> simp

/-- Bridge to the existing range-only test, when § 1 changes nothing. -/
theorem unadjusted_iff (s : Sanction) :
    minimum (some s.lo) = .ok () ↔ anppPena s = true := by
  simp [minimum, anppPena]

theorem propose_iff (c : Facts) : propose c = .ok .permission ↔
    BrConst.Guarantees.adult c.ageAtOffense ∧
    (∃ n, c.adjustedMinimumDays = some n ∧ n < 4 * year) ∧
    c.shouldArchive = some false ∧ c.formalDetailedConfession = some true ∧
    c.violenceOrGraveThreat = some false ∧ c.necessaryAndSufficient = .affirmed ∧
    c.transactionAvailable = some false ∧ history c = .ok () ∧
    c.priorBenefitWithinFiveYears = some false ∧ c.domesticOrGenderBar = some false := by
  cases h : c.adjustedMinimumDays <;>
    simp [propose, conditions, requireAll, minimum, Legality.age_iff, h]

theorem recent_benefit_blocks (c : Facts) (h : c.priorBenefitWithinFiveYears = some true) :
    ∃ why, propose c = .blocked why := by
  have hm : .blocked .recentBenefit ∈ conditions c := by
    simp [conditions, h, absent, fact, exceptWhen]
  obtain ⟨r, hr⟩ := blocked_dominates _ _ hm
  exact ⟨r, by rw [propose, hr]; rfl⟩

end BrPenal.Cases.Agreement
