import BrLaw.Compatibility
import BrPenal.Compatibility

/-! One actor, act, time and context per comparison. The caller establishes
that scope. Both ordinary codes are considered together and have equal rank.
An inconsistency within that layer cannot be resolved by choosing one code. -/
namespace BrazilLaw.Joint

open BrConst BrConst.Reasoning BrConst.Deontic BrConst.Compatibility

structure Question where
  constitution : List Catalog.Application
  civil : List Catalog.Application
  criminal : List Catalog.Application

structure Report where
  constitution : List (Decision Catalog.Reason)
  civil : List (Decision Catalog.Reason)
  criminal : List (Decision Catalog.Reason)
  findings : List BrCross.XFault
  resolution : Resolution

def flags (q : Question) : List BrCross.XFault :=
  BrReview.findings .cc q.civil ++ BrReview.findings .penal q.criminal

def check (q : Question) : Report :=
  let high := q.constitution.map Catalog.evaluate
  let cc := q.civil.map BrLaw.Catalog.evaluate
  let cp := q.criminal.map BrPenal.Catalog.evaluate
  let hits := flags q
  ⟨high, cc, cp, hits, resolve high (cc ++ cp) (!hits.isEmpty)⟩

variable (q : Question)

/-- A positive result has a joint serial model, both layers contribute
active rules, and no recorded finding from either code matches. -/
theorem compatible_iff :
    (check q).resolution.status = .compatible ↔
      audit (check q).constitution = .ok true ∧ active (check q).constitution ≠ [] ∧
      (check q).findings = [] ∧
      audit ((check q).civil ++ (check q).criminal) = .ok true ∧
      active ((check q).civil ++ (check q).criminal) ≠ [] ∧
      Realizable (active (check q).constitution ++ active ((check q).civil ++ (check q).criminal)) := by
  simp [check, Compatibility.compatible_iff]

theorem flagged (hit : (check q).findings ≠ []) :
    (check q).resolution.status ≠ .compatible :=
  fun h => hit ((compatible_iff q).mp h).2.2.1

theorem priority (h : (check q).resolution.status ≠ .compatible) :
    (check q).resolution.controlling =
      if audit (check q).constitution = .ok true then active (check q).constitution else [] :=
  Compatibility.priority _ _ _ h

end BrazilLaw.Joint
