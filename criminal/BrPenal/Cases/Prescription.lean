import BrPenal.Cases.Legality
import BrPenal.Penalties

/-!
# CP arts. 109, 114 and 115. Abstract prescription periods in months

Start with an applicable penalty in the existing table. Select one range
where different circumstances carry different ranges. Assume art. 109
governs, subject to art. 114 for a fine. Dates, interruption, special
regimes and the art. 110 § 1 exception are outside this calculation.
-/

namespace BrPenal.Cases.Prescription

open Reasoning

structure Citation where
  label : String
  path : String := "pena"
  /-- Zero-based range within this unit, in printed order. -/
  rangeIndex : Option Nat := none
  deriving Repr

structure Facts where
  ageAtOffense : Option Nat := none
  /-- The caller assesses the strict "maior de 70" at sentencing. -/
  over70AtSentence : Option Bool := none
  sexualViolenceAgainstWoman : Option Bool := none
  deriving Repr

inductive Reason where
  | citation | penaltyByReference | selectRange | rangeIndex
  | offenseAge | sentenceAge | exception115 | imprescriptible | scope
  deriving Repr, DecidableEq

def baseYears (s : Sanction) (idx : Option Nat) : Result Reason Nat :=
  match s.ranges, idx with
  | [], none => if s.fine == .only then .ok 2 else .missing .penaltyByReference
  | [r], none => .ok (prescricao r.hi)
  | _, some i => match s.ranges[i]? with
    | some r => .ok (prescricao r.hi)
    | none => .blocked .rangeIndex
  | _, none => .review .selectRange

def lookup (src : Citation) : Result Reason Nat :=
  match penalties.find? (fun p => p.1.label == src.label && p.1.path == src.path) with
  | some (_, s) => baseYears s src.rangeIndex
  | none => .missing .citation

def half (c : Facts) : Check Reason :=
  both (either (fact .offenseAge (c.ageAtOffense.map (· < 21)))
    (fact .sentenceAge c.over70AtSentence))
    (absent .exception115 c.sexualViolenceAgainstWoman)

def months (years : Nat) (c : Facts) : Result Reason Nat :=
  match half c with
  | .ok _ => .ok (years * 6)
  | .blocked _ => .ok (years * 12)
  | .missing r => .missing r
  | .review r => .review r

/-- Range arithmetic only. Use `period` to check a case. -/
def calculate (src : Citation) (c : Facts) : Result Reason Nat :=
  match lookup src with
  | .ok years => months years c
  | .blocked r => .blocked r
  | .missing r => .missing r
  | .review r => .review r

def scopeCheck : BrConst.Guarantees.PrescriptionScope → Check Reason
  | .ordinary => .ok ()
  | .art5XLII | .art5XLIV => .blocked .imprescriptible
  | .pending => .review .scope

/-- CF 5 XLII and XLIV, 228. Resolve constitutional bars before returning
any period, even if the selected penalty has a single computable range. -/
def period (src : Citation) (c : Facts) (scope : BrConst.Guarantees.PrescriptionScope) :
    Result Reason Nat :=
  match both (Legality.age .offenseAge c.ageAtOffense) (scopeCheck scope) with
  | .ok _ => calculate src c
  | .blocked r => .blocked r
  | .missing r => .missing r
  | .review r => .review r

theorem quotes :
    [("CP:109", "", "regula-se pelo máximo da pena privativa de liberdade cominada ao crime"),
     ("CP:114", "I", "em 2 (dois) anos, quando a multa for a única cominada ou aplicada"),
     ("CP:114", "II", "quando a multa for alternativa ou cumulativamente cominada"),
     ("CP:115", "", "São reduzidos de metade os prazos de prescrição"),
     ("CP:115", "", "menor de 21 (vinte e um) anos ou, na data da sentença, maior de 70"),
     ("CP:115", "", "salvo se o crime envolver violência sexual contra a mulher")].all
      (fun (l, p, q) => cites l p q) = true := by decide +kernel

theorem half_iff (c : Facts) :
    half c = .ok () ↔
      ((∃ n, c.ageAtOffense = some n ∧ n < 21) ∨ c.over70AtSentence = some true) ∧
        c.sexualViolenceAgainstWoman = some false := by
  cases h : c.ageAtOffense <;> simp [half, h]

/-- Both age conditions together still yield a single reduction. -/
theorem months_options (c : Facts) (y m : Nat) (h : months y c = .ok m) :
    m = y * 6 ∨ m = y * 12 := by
  unfold months at h
  split at h <;> simp_all

theorem exception_overrides (c : Facts) (y : Nat) (h : c.sexualViolenceAgainstWoman = some true) :
    months y c = .ok (y * 12) := by
  unfold months half
  rw [h]
  cases either (fact Reason.offenseAge (c.ageAtOffense.map (· < 21)))
    (fact .sentenceAge c.over70AtSentence) <;> rfl

/-- Every printed range, including alternatives, feeds the existing art. 109 function. -/
theorem selected (s : Sanction) (i : Nat) (r : BrPenal.Range) (h : s.ranges[i]? = some r) :
    baseYears s (some i) = .ok (prescricao r.hi) := by
  simp [baseYears, h]

theorem coverage :
    (penalties.filter (fun p => p.2.ranges.length > 1)).length = 6 ∧
    (penalties.filter (fun p => p.2.ranges.isEmpty)).map (fun p => (p.1.label, baseYears p.2 none)) =
      [("CP:146-A", .ok 2), ("CP:304", .missing .penaltyByReference)] := by decide +kernel

end BrPenal.Cases.Prescription
