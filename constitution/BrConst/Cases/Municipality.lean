import BrConst.Cases.Source
import BrConst.Reasoning
import BrConst.Quantities

/-!
# CF arts. 29 IV and 29-A. Municipal legislatures

Use the existing population brackets, including their literal endpoints.
Read the output of each bracket from the opening figure of that same unit.
For money use whole centavos and the previous year's statutory revenue base.
-/

namespace BrConst.Cases.Municipality

open Reasoning

inductive Reason where
  | gap
  | overlap (paths : List String)
  | unreadable (path : String)
  deriving Repr, DecidableEq

def opening (r : Row) : String :=
  let w := wordsAt corpus r.label r.path
  String.mk (w.data.takeWhile (· != ')') ++ [')'])

def seats (r : Row) := natValue (opening r)
def rate (r : Row) := pctValue (opening r)

/-- No implicit priority between overlapping rows. -/
def select (read : Row → Option Nat) : List Row → Result Reason Nat
  | [] => .review .gap
  | [r] => match read r with
    | some n => .ok n
    | none => .missing (.unreadable r.path)
  | rs => .review (.overlap (rs.map Row.path))

def councillors (population : Nat) : Result Reason Nat :=
  select seats (cf29_councillors.filter (·.has population))

/-- Percentages are in thousandths of a percentage point. -/
def limit (base thousandths : Nat) := base * thousandths / 100000

def spending (population base : Nat) : Result Reason Nat :=
  select (fun r => (rate r).map (limit base)) (cf29A_spending.filter (·.has population))

/-- § 1 has a separate base, the chamber's own revenue. -/
def payroll (chamberRevenue : Nat) := limit chamberRevenue 70000

theorem quotes :
    (cites "CF:29" "IV" "será observado o limite máximo" &&
     cites "CF:29-A" "" "efetivamente realizado no exercício anterior" &&
     cites "CF:29-A" "p1" "não gastará mais de setenta por cento de sua receita com folha de pagamento" &&
     (cf29_councillors ++ cf29A_spending).all
       (fun r => cites r.label r.path (opening r))) = true := by decide +kernel

theorem seats_read :
    cf29_councillors.map seats = (List.range 24).map (fun i => some (9 + 2 * i)) := by
  decide +kernel

theorem rates_read :
    cf29A_spending.map rate =
      [some 7000, some 6000, some 5000, some 4500, some 4000, some 3500] := by decide +kernel

theorem select_iff (read : Row → Option Nat) (rows : List Row) (n : Nat) :
    select read rows = .ok n ↔ ∃ r, rows = [r] ∧ read r = some n := by
  cases rows with
  | nil => simp [select]
  | cons r rest =>
    cases rest with
    | nil => cases h : read r <;> simp [select, h]
    | cons => simp [select]

/-- Rounding down is exact for the integer budget test. -/
theorem within_limit_iff (base pct amount : Nat) :
    amount ≤ limit base pct ↔ amount * 100000 ≤ base * pct := by
  unfold limit
  omega

theorem payroll_iff (revenue amount : Nat) :
    amount ≤ payroll revenue ↔ 10 * amount ≤ 7 * revenue := by
  rw [payroll, within_limit_iff]
  omega

theorem unresolved (base : Nat) :
    councillors 1350000 = .review (.overlap ["IV/n", "IV/o"]) ∧
    spending 100000 base = .review (.overlap ["I", "II"]) ∧
    spending 8000001 base = .review .gap := by
  exact ⟨by decide +kernel, rfl, rfl⟩

end BrConst.Cases.Municipality
