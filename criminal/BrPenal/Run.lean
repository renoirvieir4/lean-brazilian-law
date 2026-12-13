import BrReview.Json
import BrPenal.Cases.Tests

/-! Run `lake exe cases` for samples or pass one JSON query. -/

open Lean BrPenal BrPenal.Cases BrPenal.Reasoning

deriving instance FromJson, ToJson for Legality.Facts
deriving instance ToJson for Legality.Reason
deriving instance FromJson, ToJson for BrConst.Guarantees.PrescriptionScope
deriving instance FromJson, ToJson for Agreement.Facts
deriving instance FromJson, ToJson for Substitution.Record
deriving instance FromJson, ToJson for Substitution.Facts
deriving instance FromJson, ToJson for Prescription.Citation
deriving instance FromJson, ToJson for Prescription.Facts
deriving instance ToJson for Agreement.Reason
deriving instance ToJson for Substitution.Reason
deriving instance ToJson for Substitution.Forms
deriving instance ToJson for Prescription.Reason

namespace BrPenal.Run

inductive Query where
  | legality : Legality.Facts → Query
  | agreement : Agreement.Facts → Query
  | substitution : Substitution.Facts → Query
  | balance (imposedDays servedDays : Nat)
  | prescription (citation : Prescription.Citation) (facts : Prescription.Facts)
      (scope : BrConst.Guarantees.PrescriptionScope)
  | catalog (label path : String)
  | compatibility (constitution code : List Catalog.Application)
  | review (label path : String)
  | audit : List Catalog.Application → Query
  | consistent : List Deontic.Force → Query
  deriving FromJson, ToJson

def answer : Query → Json
  | .legality c => toJson (conclude true (Legality.screen c))
  | .agreement c => toJson (Agreement.propose c)
  | .substitution c => toJson (Substitution.forms c)
  | .balance n s => toJson (Substitution.balance n s)
  | .prescription src c scope => toJson (Prescription.period src c scope)
  | .catalog label path => Json.arr <| ((Catalog.atUnit label path).map fun e =>
      Json.mkObj [("force", toJson e.force), ("who", toJson e.norm.who),
        ("what", toJson e.norm.what), ("conditions", toJson e.norm.cond),
        ("exceptions", toJson e.norm.exc), ("quote", toJson e.norm.quote)]).toArray
  | .compatibility higher lower => toJson (Compatibility.check higher lower)
  | .review label path => toJson (Compatibility.review label path)
  | .audit applications =>
    let ds := applications.map Catalog.evaluate
    Json.mkObj [("decisions", toJson ds), ("consistent", toJson (audit ds))]
  | .consistent fs => toJson (Deontic.consistent fs)

def samples : List Query :=
  [.legality ⟨some 18, some true, some true, some false, some true, .denied⟩,
   .agreement {
      ageAtOffense := some 25, adjustedMinimumDays := some 1080, shouldArchive := some false,
      formalDetailedConfession := some true, violenceOrGraveThreat := some false,
      necessaryAndSufficient := .pending, transactionAvailable := some false,
      recidivist := some false, habitualRepeatedOrProfessional := .denied,
      priorBenefitWithinFiveYears := some false, domesticOrGenderBar := some false },
   .substitution ⟨360, some false, some false, some .noIntentionalRecidivism, .affirmed, .pending, some 25⟩,
   .balance 360 340,
   .prescription { label := "L9613:1" } ⟨some 20, none, some false⟩ .ordinary,
   .catalog "CPP:28-A" "p2/I", .audit [⟨"CPP:28-A", "p2/I", 0, some .affirmed, some .denied⟩],
   .compatibility [⟨"CF:5", "XL", 0, some .affirmed, some .denied⟩]
     [⟨"CP:1", "", 0, some .affirmed, some .denied⟩],
   .review "CP:181" "II",
   .consistent [.permission, .prohibition]]

/-- Require the full printed shape. Reject unrecognized fields and
ambiguous requests instead of silently discarding input. -/
def run (s : String) : Except String Json := do
  let json ← Json.parse s
  let query : Query ← fromJson? json
  unless toJson query == json do throw "Unexpected fields or values"
  return answer query

def cli (args : List String) : IO UInt32 := do
  match args with
  | [] =>
    for sample in samples do
      let input := toJson sample
      match run input.compress with
      | .ok result =>
        unless result == answer sample do throw (IO.userError "Unexpected sample result")
        IO.println (Json.mkObj [("input", input), ("output", result)]).compress
      | .error msg => throw (IO.userError msg)
    return 0
  | [arg] =>
    let input ← if arg == "-" then (← IO.getStdin).readToEnd else pure arg
    match run input with
    | .ok result => IO.println result.compress; return 0
    | .error msg =>
      IO.eprintln s!"Invalid case ({msg}). Run 'lake exe cases' for sample inputs."
      return 1
  | _ =>
    IO.eprintln "Pass one JSON object or '-' to read from standard input."
    return 1

end BrPenal.Run

def main (args : List String) : IO UInt32 := BrPenal.Run.cli args
