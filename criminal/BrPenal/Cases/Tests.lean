import BrPenal.Cases

/-! Boundary examples and negative controls checked by `lake test`. -/

namespace BrPenal.Cases.Tests

open Reasoning

private def file : Agreement.Facts := {
  ageAtOffense := some 18
  adjustedMinimumDays := some 1439
  shouldArchive := some false
  formalDetailedConfession := some true
  violenceOrGraveThreat := some false
  necessaryAndSufficient := .affirmed
  transactionAvailable := some false
  recidivist := some false
  habitualRepeatedOrProfessional := .denied
  priorBenefitWithinFiveYears := some false
  domesticOrGenderBar := some false
}

example : Agreement.propose file = .ok .permission := by decide
example : Agreement.propose { file with adjustedMinimumDays := some 1440 } = .blocked .minimum := by decide
example : Agreement.propose { file with necessaryAndSufficient := .pending } = .review .sufficiency := by decide
example : Agreement.propose { file with formalDetailedConfession := none } = .missing .confession := by decide
example : Agreement.propose { file with recidivist := some true } = .review .insignificance := by decide
example : Agreement.propose { file with recidivist := some true, insignificantPriorOffenses := .affirmed } =
    .ok .permission := by decide
example : Agreement.propose { file with recidivist := some true, insignificantPriorOffenses := .denied } =
    .blocked .recidivism := by decide
example : Agreement.propose { priorBenefitWithinFiveYears := some true } = .blocked .recentBenefit := by decide
example : Agreement.propose { file with domesticOrGenderBar := some true } = .blocked .protectedContext := by decide
example : Agreement.propose { file with transactionAvailable := some true } = .blocked .transaction := by decide

private def sentence : Substitution.Facts :=
  ⟨360, some false, some false, some .noIntentionalRecidivism, .affirmed, .pending, some 25⟩

example : Substitution.forms sentence = .ok .fineOrOneRestriction := by decide
example : Substitution.forms { sentence with imposedDays := 361 } =
    .ok .restrictionAndFineOrTwoRestrictions := by decide
example : Substitution.forms { sentence with imposedDays := 1441 } = .blocked .term := by decide
example : Substitution.forms { sentence with imposedDays := 1441, negligent := some true } =
    .ok .restrictionAndFineOrTwoRestrictions := by decide
example : Substitution.forms { sentence with record := some .sameIntentional } = .blocked .sameOffense := by decide
example : Substitution.forms { sentence with record := some .differentIntentional } =
    .review .socialAssessment := by decide
example : Substitution.balance 360 331 = 30 ∧ Substitution.balance 360 329 = 31 := by decide

example : Prescription.months 3 ⟨some 20, some true, some false⟩ = .ok 18 := by decide
example : Prescription.months 3 ⟨some 21, some false, none⟩ = .ok 36 := by decide
example : Prescription.months 3 ⟨some 20, none, none⟩ = .missing .exception115 := by decide
example : Prescription.months 3 ⟨none, none, some true⟩ = .ok 36 := by decide
example : Prescription.period { label := "L9613:1" } ⟨some 20, none, some false⟩ .ordinary = .ok 96 := by decide +kernel
example : Prescription.lookup { label := "CP:251", path := "p3" } = .review .selectRange := by decide +kernel
example : Prescription.lookup ⟨"CP:251", "p3", some 2⟩ = .blocked .rangeIndex := by decide +kernel
example : Prescription.lookup { label := "CP:304" } = .missing .penaltyByReference := by decide +kernel

-- An actual catalog citation and controls on one hypothetical act.
private def cited : Catalog.Application := ⟨"CPP:28-A", "p2/I", 0, some .affirmed, some .denied⟩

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

-- CP 1, 2 and 27 under CF 5 XXXIX and XL, 228.
private def facts : Legality.Facts :=
  ⟨some 18, some true, some true, some false, some false, .pending⟩

example : Legality.screen facts = .ok () := by decide
example : Legality.screen { facts with ageAtOffense := some 17 } = .blocked .offenseAge := by decide
example : Legality.screen { facts with ageAtOffense := none } = .missing .offenseAge := by decide
example : Legality.screen { facts with priorDefinition := some false } = .blocked .definition := by decide
example : Legality.screen { facts with priorPenalty := none } = .missing .penalty := by decide
example : Legality.screen { facts with decriminalized := some true } = .blocked .decriminalized := by decide
example : Legality.screen { facts with retroactive := some true } = .review .benefit := by decide
example : Legality.screen { facts with retroactive := some true, beneficial := .denied } =
    .blocked .retroactivity := by decide
example : Legality.screen { facts with retroactive := some true, beneficial := .affirmed } =
    .ok () := by decide

example : Agreement.propose { file with ageAtOffense := none } = .missing .offenseAge := by decide
example : Agreement.propose { file with ageAtOffense := some 17 } = .blocked .offenseAge := by decide
example : Substitution.forms { sentence with ageAtOffense := none } = .missing .offenseAge := by decide
example : Substitution.forms { sentence with ageAtOffense := some 17 } = .blocked .offenseAge := by decide

private def src : Prescription.Citation := { label := "L9613:1" }
private def periodFacts : Prescription.Facts := ⟨some 18, none, some false⟩

example : Prescription.period src periodFacts .ordinary = .ok 96 := by decide +kernel
example : Prescription.period src { periodFacts with ageAtOffense := some 17 } .ordinary =
    .blocked .offenseAge := by decide
example : Prescription.period src { periodFacts with ageAtOffense := none } .ordinary =
    .missing .offenseAge := by decide
example : Prescription.period src periodFacts .pending = .review .scope := by decide
example : Prescription.period src periodFacts .art5XLII = .blocked .imprescriptible := by decide
example : Prescription.period src periodFacts .art5XLIV = .blocked .imprescriptible := by decide

-- Applying a newly created offense to earlier conduct.
private def higher : Catalog.Application := ⟨"CF:5", "XL", 0, some .affirmed, some .denied⟩
private def lower : Catalog.Application := ⟨"CP:1", "", 0, some .affirmed, some .denied⟩

set_option maxRecDepth 100000 in
example : (Compatibility.check [higher] [lower]).resolution =
    ⟨.compatible, [.prohibition, .prohibition]⟩ := by decide +kernel

set_option maxRecDepth 100000 in
example : (Compatibility.check [{ higher with exception := some .pending }] [lower]).resolution =
    ⟨.unresolvedConstitution, []⟩ := by decide +kernel

-- A ruling on the caput can require review even when a child was selected.
example : (Compatibility.review "CP:181" "II").map (·.kind) =
    [.heldUnconstitutional, .staleName] := by decide +kernel
example : (Compatibility.review "CP:181" "I").map (·.kind) =
    [.heldUnconstitutional] := by decide +kernel
example : (Compatibility.review "CP:112" "II").isEmpty := by decide +kernel

set_option maxRecDepth 100000 in
example : (Compatibility.check [higher] [{ lower with label := "CP:181", path := "II" }]).resolution =
    ⟨.review, [.prohibition]⟩ := by decide +kernel

end BrPenal.Cases.Tests
