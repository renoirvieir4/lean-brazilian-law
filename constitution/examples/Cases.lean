-- Run after lake build with lake env lean examples/Cases.lean
import BrConst.Cases

open BrConst BrConst.Cases

def proposal : Legislation.Proposal := {
  chamber := ⟨513, some 308, some 308⟩
  senate := ⟨81, some 49, some 49⟩
  sponsor := .president
  interventionDefenseOrSiege := some false
  renewedSameSession := some false
}

#eval Legislation.screen proposal
#eval Legislation.screen { proposal with tendsToAbolish := .denied }
#eval Legislation.screen { proposal with senate := ⟨81, some 49, some 48⟩ }
#eval Elections.screen { office := .senator, age := 34 }
#eval Elections.military 10
#eval Municipality.councillors 1350000
#eval Municipality.spending 500001 1000000
#eval Municipality.spending 8000001 1000000
#eval Municipality.payroll 50000

#check Legislation.passes_iff
#check Municipality.within_limit_iff

-- Hypothetical rules about one actor and one act.
#eval Reasoning.audit (ρ := String) [.ok .permission, .review "exception"]
#eval Reasoning.audit (ρ := String) [.ok .duty, .ok .prohibition]
#check Deontic.consistent_iff

-- Two hypothetical layers on the same issue. Only the prohibition controls.
#eval Compatibility.resolve (ρ := String) (σ := String) [.ok .prohibition] [.ok .permission] false
#check Compatibility.priority
#check Compatibility.compatible_iff
#check Guarantees.figures
