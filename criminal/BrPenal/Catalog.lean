import BrConst.Catalog
import BrPenal.Reasoning
import BrPenal.Rules

/-!
# The reviewed deontic rules

Only literal duty, permission and prohibition tags are projected. A caller
selects rules on the same issue and supplies the applicability of each.
The Portuguese condition and exception fields retain their original grouping.
-/

namespace BrPenal

open Deontic Reasoning

def NKind.force? : NKind → Option Force
  | .duty => some .duty
  | .permission => some .permission
  | .prohibition => some .prohibition
  | _ => none

namespace Catalog

structure Entry where
  loc : Loc
  norm : Norm
  force : Force
  deriving Repr

def entries : List Entry :=
  Rules.allItems.flatMap fun it =>
    it.rules.filterMap fun n => n.kind.force?.map fun f => ⟨it.loc, n, f⟩

/-- Exact coverage. Every projected entry comes from a reviewed rule
at that location, and every rule with the selected tag is represented. -/
theorem entries_iff (l : Loc) (n : Norm) (f : Force) :
    ⟨l, n, f⟩ ∈ entries ↔
      ∃ it ∈ Rules.allItems, it.loc = l ∧ n ∈ it.rules ∧ n.kind.force? = some f := by
  simp only [entries, List.mem_flatMap, List.mem_filterMap, Option.map_eq_some_iff, Entry.mk.injEq]
  constructor
  · rintro ⟨it, hi, n', hn, f', hf, hl, rfl, rfl⟩
    exact ⟨it, hi, hl, hn, hf⟩
  · rintro ⟨it, hi, hl, hn, hf⟩
    exact ⟨it, hi, n, hn, f, hf, hl, rfl, rfl⟩

def atUnit (label path : String) : List Entry :=
  entries.filter fun e => e.loc.label == label && e.loc.path == path

/-- The reader supplies the scope, condition and exception analysis as
a typed check. No rule fires on the strength of its tag alone. -/
def assess {ρ : Type} (applies : Entry → Check ρ) (e : Entry) : Decision ρ :=
  conclude e.force (applies e)

theorem assess_iff {ρ : Type} (applies : Entry → Check ρ) (e : Entry) (f : Force) :
    assess applies e = .ok f ↔ e.force = f ∧ applies e = .ok () :=
  conclude_ok _ _ _

-- The constitutional and code evaluators use the same premises and reasons.
export BrConst.Catalog (Application Reason premise gate gate_iff)

/-- Index within the deontic entries of the unit, starting at zero.
A missing citation never counts as an inapplicable rule. -/
def evaluate (a : Application) : Decision Reason :=
  match (atUnit a.label a.path)[a.index]? with
  | none => .missing .reference
  | some e => assess (fun _ => gate a) e

theorem evaluate_iff (a : Application) (f : Force) :
    evaluate a = .ok f ↔
      ∃ e, (atUnit a.label a.path)[a.index]? = some e ∧ e.force = f ∧
        a.trigger = some .affirmed ∧ a.exception = some .denied := by
  unfold evaluate
  split <;> rename_i h <;> simp [h, assess_iff, gate_iff]

/-- The number of entries derived from the reviewed batches, by modality. -/
def count (f : Force) := (entries.filter (·.force == f)).length

set_option maxRecDepth 100000 in
theorem counts : (count .duty, count .permission, count .prohibition) = (133, 44, 41) := by
  decide +kernel

end Catalog
end BrPenal
