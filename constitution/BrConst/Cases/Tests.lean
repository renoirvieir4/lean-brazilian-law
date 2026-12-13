import BrConst.Cases

/-! Boundary examples and negative controls checked by `lake test`. -/

namespace BrConst.Cases.Tests

open Reasoning

private def proposal : Legislation.Proposal :=
  ⟨⟨513, some 308, some 308⟩, ⟨81, some 49, some 49⟩, .deputies 171, some false, .denied, some false⟩

example : Legislation.passes .complementary 100 50 = false ∧
    Legislation.passes .complementary 100 51 = true := by decide +kernel
example : Legislation.passes .accusation 513 342 = true ∧
    Legislation.passes .accusation 513 341 = false := by decide +kernel
example : Legislation.passes .amendment 0 0 = false ∧
    Legislation.passes .amendment 81 82 = false := by decide +kernel
example : Legislation.screen proposal = .ok () := by decide +kernel
example : Legislation.screen { proposal with sponsor := .deputies 170 } = .blocked .initiative := by decide +kernel
example : Legislation.screen { proposal with sponsor := .assemblies 26 13 } = .blocked .initiative := by decide +kernel
example : Legislation.screen { proposal with senate := ⟨81, some 49, some 48⟩ } =
    .blocked .senateSecond := by decide +kernel
example : Legislation.screen { proposal with chamber := ⟨513, none, some 308⟩ } =
    .missing .chamberFirst := by decide +kernel
example : Legislation.screen { proposal with tendsToAbolish := .pending } =
    .review .protectedMatter := by decide +kernel
example : Legislation.screen { proposal with tendsToAbolish := .affirmed } =
    .blocked .protectedMatter := by decide +kernel
example : Legislation.screen { proposal with renewedSameSession := some true } =
    .blocked .renewal := by decide +kernel

private def candidate : Elections.Candidate := {
  office := .senator
  age := 35
  brazilian := some true
  conscript := some false
  politicalRights := some true
  registered := some true
  electoralDomicile := some true
  partyMember := some true
  literate := some true
  withinKinshipBar := .denied
}

example : Elections.screen candidate = .ok () := by decide +kernel
example : Elections.screen { candidate with age := 34 } = .blocked .age := by decide +kernel
example : Elections.screen { candidate with office := .president } = .missing .nativeBorn := by decide +kernel
example : Elections.screen { candidate with
    withinKinshipBar := .affirmed,
    incumbentSeekingReelection := some true } = .ok () := by decide +kernel
example : Elections.military 9 = .ok .leaveActiveDuty ∧ Elections.military 10 = .review .serviceGap ∧
    Elections.military 11 = .ok .attachedBySuperior := by decide +kernel

example : Municipality.councillors 15000 = .ok 9 ∧ Municipality.councillors 15001 = .ok 11 := by decide +kernel
example : Municipality.spending 99999 10000 = .ok 700 ∧
    Municipality.spending 100001 10000 = .ok 600 := by decide +kernel
example : Municipality.spending 8000000 10001 = .ok 400 ∧
    Municipality.spending 8000002 10001 = .ok 350 := by decide +kernel
example : Municipality.payroll 101 = 70 := by decide

-- An actual catalog citation and controls on one hypothetical act.
private def cited : Catalog.Application := ⟨"CF:60", "p1", 0, some .affirmed, some .denied⟩

set_option maxRecDepth 100000 in
example : Catalog.evaluate cited = .ok .prohibition := by decide +kernel

example : Catalog.gate { cited with exception := none } = .missing .exception := by decide
example : Catalog.gate { cited with trigger := none, exception := some .affirmed } =
    .blocked .exception := by decide
example : audit (ρ := String) [.ok .duty, .ok .permission] = .ok true := by decide
example : audit (ρ := String) [.ok .duty, .ok .prohibition] = .ok false := by decide
example : audit [.missing "scope", .ok .permission, .ok .prohibition] = .ok false := by decide
example : audit [.review "scope", .ok .permission] = .review "scope" := by decide
example : audit [.blocked "exception", .ok .prohibition] = .ok true := by decide

-- One issue at a time. Contradictions in either layer leave no path
-- for the lower rule to override a constitutional decision.
private def compareLayers := Compatibility.resolve (ρ := String) (σ := String)

example : compareLayers [.ok .prohibition] [.ok .permission] false =
    ⟨.displaced, [.prohibition]⟩ := by decide
example : compareLayers [.ok .permission] [.ok .prohibition] false =
    ⟨.displaced, [.permission]⟩ := by decide
example : compareLayers [.ok .duty] [.ok .permission] false =
    ⟨.compatible, [.duty, .permission]⟩ := by decide
example : compareLayers [.ok .duty] [.ok .duty] true = ⟨.review, [.duty]⟩ := by decide
example : compareLayers [.blocked "scope"] [.ok .permission] false =
    ⟨.noConstitutionalRule, []⟩ := by decide
example : compareLayers [.ok .permission] [] false =
    ⟨.noCodeRule, [.permission]⟩ := by decide
example : compareLayers [.missing "evidence"] [.ok .permission] false =
    ⟨.unresolvedConstitution, []⟩ := by decide
example : compareLayers [.ok .duty, .ok .prohibition] [.ok .duty] false =
    ⟨.unresolvedConstitution, []⟩ := by decide
example : compareLayers [.ok .permission] [.review "scope"] false =
    ⟨.unresolvedCode, [.permission]⟩ := by decide
example : compareLayers [.ok .permission] [.ok .prohibition, .ok .permission] false =
    ⟨.unresolvedCode, [.permission]⟩ := by decide

end BrConst.Cases.Tests
