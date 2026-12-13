import BrLaw.Logic.Basic
import BrLaw.Reasoning

namespace BrLaw.Cases

open Logic Reasoning

/-! ## CC arts. 412–413. Amounts in the same smallest monetary unit.
The mechanical cap and the duty of equitable reduction answer different
questions. The amount of any equitable reduction is for the judge. -/
namespace Penalty

structure Facts where
  principal : Nat
  stipulated : Nat
  performedInPart : Option Bool := none
  manifestlyExcessive : Judgment := .pending
  deriving Repr

inductive Reason where
  | withinPrincipal | partialPerformance | excess
  deriving Repr, DecidableEq

def ceiling (c : Facts) := min c.principal c.stipulated

/-- Art. 412, imposing the stipulated amount above the principal. -/
def excess (c : Facts) : Decision Reason :=
  conclude .prohibition (fact .withinPrincipal (some (c.principal < c.stipulated)))

/-- Art. 413, the judge's duty to reduce equitably. -/
def reduction (c : Facts) : Decision Reason :=
  conclude .duty (either (fact .partialPerformance c.performedInPart)
    (judgment .excess c.manifestlyExcessive))

theorem quotes :
    (inForceAt "412" "" && says "412" "" "não pode exceder o da obrigação principal" &&
     inForceAt "413" "" && says "413" "" "deve ser reduzida eqüitativamente pelo juiz" &&
     says "413" "" "cumprida em parte, ou se o montante da penalidade for manifestamente excessivo") =
     true := by decide +kernel

theorem ceiling_iff (c : Facts) (amount : Nat) :
    amount ≤ ceiling c ↔ amount ≤ c.principal ∧ amount ≤ c.stipulated := by
  unfold ceiling
  omega

theorem capped_iff (c : Facts) :
    excess c = .ok .prohibition ↔ ceiling c < c.stipulated := by
  simp [excess, ceiling]
  omega

theorem reduction_iff (c : Facts) :
    reduction c = .ok .duty ↔
      c.performedInPart = some true ∨ c.manifestlyExcessive = .affirmed := by
  simp [reduction]

end Penalty

/-! ## CC art. 599. Incisos I and II use the wage period. For III the
reader assesses "contratado por menos de sete dias" separately. Keep all
matching clauses, including the possibility that the text gives no period. -/
namespace Notice

inductive PayPeriod where
  | monthOrMore | week | fortnight | other
  deriving Repr, DecidableEq

inductive Interval where
  | eightDays | fourDays | eve
  deriving Repr, DecidableEq

structure Facts where
  pay : PayPeriod
  stipulatedTerm : Option Bool := none
  inferableTerm : Judgment := .pending
  lessThanSevenDays : Judgment := .pending
  deriving Repr

inductive Reason where
  | stipulated | inferable | shortContract | gap | overlap
  deriving Repr, DecidableEq

def branches (pay : PayPeriod) (short : Bool) : List Interval :=
  let wage := match pay with
    | .monthOrMore => [.eightDays]
    | .week | .fortnight => [.fourDays]
    | .other => []
  wage ++ (if short then [.eve] else [])

def notice (c : Facts) : Result Reason Interval :=
  let scope := both (absent .stipulated c.stipulatedTerm)
    (exceptWhen .inferable (judgment .inferable c.inferableTerm))
  match scope with
  | .blocked r => .blocked r
  | .missing r => .missing r
  | .review r => .review r
  | .ok _ =>
    if c.lessThanSevenDays == .pending then .review .shortContract
    else match branches c.pay (c.lessThanSevenDays == .affirmed) with
      | [] => .review .gap
      | [i] => .ok i
      | _ => .review .overlap

theorem quotes :
    [("", "Não havendo prazo estipulado, nem se podendo inferir da natureza do contrato, ou do costume do lugar"),
     ("pu/I", "oito dias, se o salário se houver fixado por tempo de um mês, ou mais"),
     ("pu/II", "quatro dias, se o salário se tiver ajustado por semana, ou quinzena"),
     ("pu/III", "de véspera, quando se tenha contratado por menos de sete dias")].all
       (fun (p, q) => inForceAt "599" p && says "599" p q) = true := by decide +kernel

theorem gap_iff (p : PayPeriod) (s : Bool) :
    branches p s = [] ↔ p = .other ∧ s = false := by
  cases p <;> cases s <;> decide

theorem overlap_iff (p : PayPeriod) (s : Bool) :
    1 < (branches p s).length ↔ p ≠ .other ∧ s = true := by
  cases p <;> cases s <;> decide

end Notice
end BrLaw.Cases
