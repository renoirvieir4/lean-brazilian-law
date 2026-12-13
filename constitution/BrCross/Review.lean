import BrCross.Faults

/-!
# Findings in the two code evaluators

An audit entry has to reach both the unit lookup and the compatibility
query of the right project. This includes units without a deontic tag.
-/

namespace BrCross

open BrConst.Catalog

def returned (f : XFault) : Bool :=
  let selected : Application := ⟨f.label, f.path, 0, none, none⟩
  let containsId := fun (fs : List XFault) => fs.any (fun row => row.id == f.id)
  match f.src with
  | .cc => containsId (BrLaw.Compatibility.review f.label f.path) &&
      containsId (BrLaw.Compatibility.check [] [selected]).findings
  | .penal => containsId (BrPenal.Compatibility.review f.label f.path) &&
      containsId (BrPenal.Compatibility.check [] [selected]).findings
  | .const => false

set_option maxRecDepth 100000 in
theorem review_complete : crossFaults.all returned = true := by decide +kernel

/-- A matching review entry precludes automatic approval for any selection
of constitutional rules and any supplied judgments. -/
theorem review_blocks (src : Src) (evaluateCode : Application → BrConst.Reasoning.Decision Reason)
    (higher lower : List Application) (f : XFault) (hf : f ∈ BrReview.forCode src)
    (a : Application) (ha : a ∈ lower) (hm : BrReview.covers f a.label a.path = true) :
    (BrReview.check src evaluateCode higher lower).resolution.status ≠ .compatible := by
  intro h
  have hmem : f ∈ BrReview.findings src lower :=
    List.mem_filter.mpr ⟨hf, List.any_eq_true.mpr ⟨a, ha, hm⟩⟩
  rw [BrReview.compatible_clear src evaluateCode higher lower h] at hmem
  exact List.not_mem_nil hmem

end BrCross
