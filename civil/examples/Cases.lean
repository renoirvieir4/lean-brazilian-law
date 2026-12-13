-- Run after lake build with lake env lean civil/examples/Cases.lean
import BrLaw.Cases

open BrLaw BrLaw.Cases

#eval Prescription.period ⟨some .rent, 2⟩
#eval Notice.notice ⟨.other, some false, .denied, .denied⟩

def penalty : Penalty.Facts :=
  { principal := 500, stipulated := 600, performedInPart := some false }

#eval Penalty.ceiling penalty
#eval Penalty.reduction penalty
#eval Penalty.reduction { penalty with performedInPart := some true }

def parcel : Possession.Facts :=
  { creditedYears := 5, publicProperty := some false, possessedAsOwn := .affirmed }

#eval Possession.check parcel (.urban 250 (some false) (some true) (some false))
#eval Possession.check parcel (.urban 251 (some false) (some true) (some false))
#eval Possession.check parcel (.rural 500000 (some false) (some true) .pending)

#check Penalty.reduction_iff
#check Prescription.covers_live_leaves

-- Hypothetical rules about one actor and one act.
#eval Reasoning.audit (ρ := String) [.ok .permission, .review "exception"]
#eval Reasoning.audit (ρ := String) [.ok .duty, .ok .prohibition]
#check Deontic.consistent_iff

-- Acquiring urban public real estate by possession.
#eval (Compatibility.check [⟨"CF:183", "p3", 0, some .affirmed, some .denied⟩]
  [⟨"102", "", 0, some .affirmed, some .denied⟩]).resolution
#eval (Compatibility.review "1.790" "").map (fun f => (f.id, f.kind, f.ruling))
#check Compatibility.urban_iff
#check Compatibility.rural_iff
#check Compatibility.nonpublic
