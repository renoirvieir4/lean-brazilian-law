import BrPenal.Cases.Agreement
import BrPenal.Cases.Substitution
import BrConst.Guarantees
import BrReview
import BrPenal.Catalog
import BrPenal.Cases.Prescription

/-! The code is subordinate to the pinned Constitution. The reader groups
citations on the same actor, act, time and context. -/

namespace BrPenal.Compatibility

open Cases Reasoning

def review := BrReview.forUnit .penal

def check := BrReview.check .penal Catalog.evaluate

/-- A review entry cannot produce a positive finding for this code. -/
theorem compatible_clear (higher lower : List Catalog.Application)
    (h : (check higher lower).resolution.status = .compatible) :
    BrReview.findings .penal lower = [] :=
  BrReview.compatible_clear .penal Catalog.evaluate higher lower h

-- The code build checks the words and status at each recorded location.
set_option maxRecDepth 100000 in
theorem review_sources :
    (BrReview.forCode .penal).length = 12 ∧
    (BrReview.forCode .penal).all (fun f => Cases.cites f.label f.path f.words) = true := by
  decide +kernel

/-- CP 1, 2 and 27 must satisfy CF 5 XXXIX and XL and CF 228.
CP 2 also excludes conduct subsequently decriminalized. -/
theorem legality_iff (c : Legality.Facts) :
    Legality.screen c = .ok () ↔
      BrConst.Guarantees.penalty c.ageAtOffense c.priorDefinition c.priorPenalty
        c.retroactive c.beneficial ∧ c.decriminalized = some false := by
  simp [Legality.screen, requireAll, Legality.age_iff, BrConst.Guarantees.penalty,
    and_assoc, and_left_comm, and_comm]

theorem agreement_adult (c : Agreement.Facts) (h : Agreement.propose c = .ok .permission) :
    BrConst.Guarantees.adult c.ageAtOffense :=
  ((Agreement.propose_iff c).mp h).1

theorem substitution_adult (c : Substitution.Facts) (form : Substitution.Forms)
    (h : Substitution.forms c = .ok form) : BrConst.Guarantees.adult c.ageAtOffense := by
  simp [Substitution.forms, Substitution.eligible, requireAll, Legality.age_iff] at h
  exact h.2.1

theorem period_iff (src : Prescription.Citation) (c : Prescription.Facts)
    (scope : BrConst.Guarantees.PrescriptionScope) (m : Nat) :
    Prescription.period src c scope = .ok m ↔
      BrConst.Guarantees.ordinaryPeriod c.ageAtOffense scope ∧ Prescription.calculate src c = .ok m := by
  have hs : Prescription.scopeCheck scope = .ok () ↔ scope = .ordinary := by
    cases scope <;> decide
  rw [BrConst.Guarantees.ordinaryPeriod, ← hs, ← Legality.age_iff Prescription.Reason.offenseAge,
    ← both_ok]
  unfold Prescription.period
  cases both (Legality.age Prescription.Reason.offenseAge c.ageAtOffense)
    (Prescription.scopeCheck scope) <;> simp

end BrPenal.Compatibility
