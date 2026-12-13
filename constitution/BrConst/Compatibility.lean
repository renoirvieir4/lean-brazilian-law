import BrConst.Reasoning

/-!
# Constitutional priority for a single actor, act, time and context

The caller establishes the common issue. Constitutional decisions are
checked first. Only a resolved, nonempty comparison can admit a code
rule. "Displaced" concerns this application, never the text as a whole.
-/

namespace BrConst.Compatibility

open Deontic Reasoning

inductive Status where
  | unresolvedConstitution | noConstitutionalRule | review
  | unresolvedCode | noCodeRule | compatible | displaced
  deriving DecidableEq, Repr

structure Resolution where
  status : Status
  controlling : List Force
  deriving DecidableEq, Repr

variable {ρ σ : Type} [DecidableEq ρ] [DecidableEq σ]

/-- A recorded finding reserves the question for review, even when the
modalities alone agree. An incomplete or internally inconsistent layer
cannot supply automatic authority for a code rule. -/
def resolve (constitution : List (Decision ρ)) (code : List (Decision σ))
    (flagged : Bool) : Resolution :=
  let higher := active constitution
  let lower := active code
  if audit constitution ≠ .ok true then ⟨.unresolvedConstitution, []⟩
  else if higher = [] then ⟨.noConstitutionalRule, []⟩
  else if flagged then ⟨.review, higher⟩
  else if audit code ≠ .ok true then ⟨.unresolvedCode, higher⟩
  else if lower = [] then ⟨.noCodeRule, higher⟩
  else if consistent (higher ++ lower) then ⟨.compatible, higher ++ lower⟩
  else ⟨.displaced, higher⟩

variable (constitution : List (Decision ρ)) (code : List (Decision σ)) (flagged : Bool)

/-- Success characterizes this finite comparison, including its evidence
requirements. It entails a serial model for both layers together. -/
theorem compatible_iff :
    (resolve constitution code flagged).status = .compatible ↔
      audit constitution = .ok true ∧ active constitution ≠ [] ∧ flagged = false ∧
      audit code = .ok true ∧ active code ≠ [] ∧
      Realizable (active constitution ++ active code) := by
  unfold resolve
  simp only [← consistent_iff]
  repeat' split
  all_goals simp_all

/-- No code force enters the result unless the joint check passes. -/
theorem priority (h : (resolve constitution code flagged).status ≠ .compatible) :
    (resolve constitution code flagged).controlling =
      if audit constitution = .ok true then active constitution else [] := by
  dsimp only [resolve] at *
  repeat' split
  all_goals simp_all

theorem conflict (hc : audit constitution = .ok true) (hu : active constitution ≠ [])
    (hl : audit code = .ok true) (hv : active code ≠ [])
    (h : ¬ Realizable (active constitution ++ active code)) :
    resolve constitution code false = ⟨.displaced, active constitution⟩ := by
  simp [resolve, hc, hu, hl, hv, consistent_iff, h]

end BrConst.Compatibility
