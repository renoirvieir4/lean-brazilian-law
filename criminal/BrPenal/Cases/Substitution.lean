import BrPenal.Cases.Legality
import BrPenal.Kernel.Penalty

/-!
# CP art. 44 considered on its own

Use the imposed custodial term, in the same comparison units as the
penalty table. This screen does not resolve the different limits in arts.
54 and 60 § 2, choose a sanction or exercise the discretion in § 3.
-/

namespace BrPenal.Cases.Substitution

open Reasoning

inductive Record where
  | noIntentionalRecidivism | differentIntentional | sameIntentional
  deriving Repr, DecidableEq

structure Facts where
  imposedDays : Nat
  negligent : Option Bool := none
  violenceOrGraveThreat : Option Bool := none
  record : Option Record := none
  sufficient : Judgment := .pending
  sociallyRecommended : Judgment := .pending
  ageAtOffense : Option Nat := none
  deriving Repr

inductive Reason where
  | offenseAge | negligence | term | violence | record | sameOffense | socialAssessment | sufficiency
  deriving Repr, DecidableEq

inductive Forms where
  | fineOrOneRestriction
  | restrictionAndFineOrTwoRestrictions
  deriving Repr, DecidableEq

def offense (c : Facts) : Check Reason :=
  either (both (fact .term (some (c.imposedDays ≤ 4 * year)))
    (absent .violence c.violenceOrGraveThreat)) (fact .negligence c.negligent)

def history (c : Facts) : Check Reason :=
  match c.record with
  | none => .missing .record
  | some .noIntentionalRecidivism => .ok ()
  | some .sameIntentional => .blocked .sameOffense
  | some .differentIntentional => judgment .socialAssessment c.sociallyRecommended

def eligible (c : Facts) : Check Reason :=
  requireAll [Legality.age .offenseAge c.ageAtOffense, offense c, history c,
    judgment .sufficiency c.sufficient]

def forms (c : Facts) : Result Reason Forms :=
  conclude (if c.imposedDays ≤ year then .fineOrOneRestriction
    else .restrictionAndFineOrTwoRestrictions) (eligible c)

/-- § 4. Balance after an established unjustified breach and conversion.
The credit cannot take the custodial balance below the statutory floor. -/
def balance (imposed served : Nat) := max 30 (imposed - served)

theorem quotes :
    [("I", "não superior a quatro anos e o crime não for cometido com violência ou grave ameaça à pessoa"),
     ("I", "qualquer que seja a pena aplicada, se o crime for culposo"),
     ("II", "o réu não for reincidente em crime doloso"),
     ("III", "indicarem que essa substituição seja suficiente"),
     ("p2", "igual ou inferior a um ano, a substituição pode ser feita por multa ou por uma pena restritiva"),
     ("p2", "uma pena restritiva de direitos e multa ou por duas restritivas de direitos"),
     ("p3", "socialmente recomendável e a reincidência não se tenha operado em virtude da prática do mesmo crime"),
     ("p4", "descumprimento injustificado"), ("p4", "será deduzido o tempo cumprido"),
     ("p4", "saldo mínimo de trinta dias")].all
       (fun (p, q) => cites "CP:44" p q) = true := by decide +kernel

theorem offense_iff (c : Facts) : offense c = .ok () ↔
    c.negligent = some true ∨ (c.imposedDays ≤ 4 * year ∧ c.violenceOrGraveThreat = some false) := by
  simp [offense, or_comm]

theorem history_iff (c : Facts) : history c = .ok () ↔
    c.record = some .noIntentionalRecidivism ∨
      (c.record = some .differentIntentional ∧ c.sociallyRecommended = .affirmed) := by
  cases h : c.record with
  | none => simp [history, h]
  | some r => cases r <;> simp [history, h]

theorem fine_alone_iff (c : Facts) :
    forms c = .ok .fineOrOneRestriction ↔
      c.imposedDays ≤ year ∧ BrConst.Guarantees.adult c.ageAtOffense ∧
      offense c = .ok () ∧ history c = .ok () ∧ c.sufficient = .affirmed := by
  by_cases h : c.imposedDays ≤ year <;> simp [forms, h, eligible, requireAll, Legality.age_iff]

theorem credit_floor_iff (imposed served : Nat) :
    balance imposed served = 30 ↔ imposed ≤ served + 30 := by
  unfold balance
  omega

theorem credit_monotone (imposed a b : Nat) (h : a ≤ b) :
    balance imposed b ≤ balance imposed a := by
  unfold balance
  omega

end BrPenal.Cases.Substitution
