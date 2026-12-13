import BrConst.CaseJson
import BrConst.Cases.Tests

/-! Run `lake exe cases` for samples or pass one JSON query. -/

open Lean BrConst BrConst.Cases BrConst.Reasoning

deriving instance FromJson, ToJson for Legislation.Quorum
deriving instance FromJson, ToJson for Legislation.House
deriving instance FromJson, ToJson for Legislation.Sponsor
deriving instance FromJson, ToJson for Legislation.Proposal
deriving instance FromJson, ToJson for Elections.Office
deriving instance FromJson, ToJson for Elections.Candidate
deriving instance ToJson for Legislation.Reason
deriving instance ToJson for Elections.Reason
deriving instance ToJson for Elections.Service
deriving instance ToJson for Municipality.Reason

namespace BrConst.Run

inductive Query where
  | vote (quorum : Legislation.Quorum) (members yes : Nat)
  | amendment : Legislation.Proposal → Query
  | candidate : Elections.Candidate → Query
  | military : Nat → Query
  | municipality (population priorBase chamberRevenue : Nat)
  | catalog (label path : String)
  | audit : List Catalog.Application → Query
  | priority (constitution code : List Deontic.Force)
  | consistent : List Deontic.Force → Query
  deriving FromJson, ToJson

def answer : Query → Json
  | .vote q n y => Json.mkObj [("needed", toJson (Legislation.needed q n)),
      ("passes", toJson (Legislation.passes q n y))]
  | .amendment p => Json.mkObj [("screen", toJson (conclude true (Legislation.screen p))),
      ("deliberationBar", toJson (Legislation.deliberationBar p))]
  | .candidate c => Json.mkObj [("minimumAge", toJson (Elections.minimumAge c.office)),
      ("screen", toJson (conclude true (Elections.screen c)))]
  | .military n => toJson (Elections.military n)
  | .municipality n b r => Json.mkObj [("seats", toJson (Municipality.councillors n)),
      ("spending", toJson (Municipality.spending n b)), ("payroll", toJson (Municipality.payroll r))]
  | .catalog label path => Json.arr <| ((Catalog.atUnit label path).map fun e =>
      Json.mkObj [("force", toJson e.force), ("who", toJson e.norm.who),
        ("what", toJson e.norm.what), ("conditions", toJson e.norm.cond),
        ("exceptions", toJson e.norm.exc), ("quote", toJson e.norm.quote)]).toArray
  | .audit applications =>
    let ds := applications.map Catalog.evaluate
    Json.mkObj [("decisions", toJson ds), ("consistent", toJson (audit ds))]
  | .priority higher lower =>
    toJson (Compatibility.resolve (ρ := String) (σ := String) (higher.map .ok) (lower.map .ok) false)
  | .consistent fs => toJson (Deontic.consistent fs)

def samples : List Query :=
  [.vote .amendment 81 49,
   .amendment ⟨⟨513, some 308, some 308⟩, ⟨81, some 49, some 49⟩, .president, some false, .pending, some false⟩,
   .candidate {
      office := .councillor, age := 18, brazilian := some true, conscript := some false,
      politicalRights := some true, registered := some true, electoralDomicile := some true,
      partyMember := some true, literate := some true, withinKinshipBar := .denied },
   .military 10, .municipality 100000 1000000 50000,
   .catalog "CF:60" "p1", .audit [⟨"CF:60", "p1", 0, some .affirmed, some .denied⟩],
   .priority [.prohibition] [.permission],
   .consistent [.duty, .permission]]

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

end BrConst.Run

def main (args : List String) : IO UInt32 := BrConst.Run.cli args
