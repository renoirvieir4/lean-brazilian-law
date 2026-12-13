import BrReview.Json
import BrLaw.Cases.Tests

/-! Run `lake exe cases` for samples or pass one JSON query. -/

open Lean BrLaw BrLaw.Cases BrLaw.Reasoning

deriving instance FromJson, ToJson for Penalty.Facts
deriving instance FromJson, ToJson for Notice.PayPeriod
deriving instance FromJson, ToJson for Notice.Facts
deriving instance FromJson, ToJson for Prescription.Claim
deriving instance FromJson, ToJson for Prescription.Clock
deriving instance FromJson, ToJson for Possession.Facts
deriving instance FromJson, ToJson for Possession.Route
deriving instance ToJson for Penalty.Reason
deriving instance ToJson for Notice.Reason
deriving instance ToJson for Notice.Interval
deriving instance ToJson for Prescription.Period
deriving instance ToJson for Prescription.Reason
deriving instance ToJson for Possession.Reason

namespace BrLaw.Run

inductive Query where
  | penalty : Penalty.Facts → Query
  | notice : Notice.Facts → Query
  | prescription : Prescription.Clock → Query
  | possession (facts : Possession.Facts) (route : Possession.Route)
  | catalog (label path : String)
  | compatibility (constitution code : List Catalog.Application)
  | review (label path : String)
  | audit : List Catalog.Application → Query
  | consistent : List Deontic.Force → Query
  deriving FromJson, ToJson

def answer : Query → Json
  | .penalty c => Json.mkObj [("ceiling", toJson (Penalty.ceiling c)),
      ("excess", toJson (Penalty.excess c)), ("reduction", toJson (Penalty.reduction c))]
  | .notice c => toJson (Notice.notice c)
  | .prescription c => toJson (Prescription.period c)
  | .possession c r => toJson (conclude true (Possession.check c r))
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
  [.penalty ⟨500, 600, some false, .pending⟩,
   .notice ⟨.other, some false, .denied, .denied⟩,
   .prescription ⟨some .rent, 2⟩,
   .possession ⟨5, some false, .affirmed⟩ (.urban 250 (some false) (some true) (some false)),
   .catalog "413" "", .audit [⟨"413", "", 0, some .affirmed, some .denied⟩],
   .compatibility [⟨"CF:183", "p3", 0, some .affirmed, some .denied⟩]
     [⟨"102", "", 0, some .affirmed, some .denied⟩],
   .review "1.790" "",
   .consistent [.duty, .prohibition]]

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

end BrLaw.Run

def main (args : List String) : IO UInt32 := BrLaw.Run.cli args
