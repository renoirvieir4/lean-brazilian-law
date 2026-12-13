import BrConst.Guarantees
import BrReview
import BrLaw.Catalog
import BrLaw.Cases.Possession

/-! The code is subordinate to the pinned Constitution. The reader groups
citations on the same actor, act, time and context. -/

namespace BrLaw.Compatibility

open Cases Reasoning

def review := BrReview.forUnit .cc

def check := BrReview.check .cc Catalog.evaluate

/-- A review entry cannot produce a positive finding for this code. -/
theorem compatible_clear (higher lower : List Catalog.Application)
    (h : (check higher lower).resolution.status = .compatible) :
    BrReview.findings .cc lower = [] :=
  BrReview.compatible_clear .cc Catalog.evaluate higher lower h

-- The code build checks the words and status at each recorded location.
set_option maxRecDepth 100000 in
theorem review_sources :
    (BrReview.forCode .cc).length = 12 ∧
    (BrReview.forCode .cc).all (fun f => Logic.inForceAt f.label f.path && Logic.says f.label f.path f.words) = true := by
  decide +kernel

/-- CF 183 § 3 and 191 sole paragraph. Every successful route positively
establishes a nonpublic asset, even when some evidence is partial. -/
theorem nonpublic (c : Possession.Facts) (r : Possession.Route) (h : Possession.check c r = .ok ()) :
    c.publicProperty = some false := by
  simp [Possession.check, requireAll] at h
  exact h.1

/-- CC 1.240 and CF 183, on the stated urban route. -/
theorem urban_iff (c : Possession.Facts) (area : Nat) (other home prior : Option Bool) :
    Possession.check c (.urban area other home prior) = .ok () ↔
      BrConst.Guarantees.urban c.creditedYears area c.publicProperty c.possessedAsOwn other home prior := by
  simp [Possession.check, requireAll, Possession.urban_iff, BrConst.Guarantees.urban,
    BrConst.Guarantees.specialYears, BrConst.Guarantees.urbanSquareMetres]

/-- CC 1.239 and CF 191, converting the constitutional hectares to square metres. -/
theorem rural_iff (c : Possession.Facts) (area : Nat) (other home : Option Bool)
    (productive : Judgment) :
    Possession.check c (.rural area other home productive) = .ok () ↔
      BrConst.Guarantees.rural c.creditedYears area c.publicProperty c.possessedAsOwn other home productive := by
  simp [Possession.check, Possession.conditions, Possession.special, Possession.duration, requireAll,
    BrConst.Guarantees.rural, BrConst.Guarantees.specialYears, BrConst.Guarantees.ruralHectares]

end BrLaw.Compatibility
