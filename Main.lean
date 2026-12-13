import BrConst.Run
import BrLaw.Run
import BrPenal.Run
import BrazilLaw.Joint

open Lean BrazilLaw.Joint

deriving instance FromJson, ToJson for Question
deriving instance ToJson for Report

private def compareRules (s : String) : Except String Json := do
  let json ← Json.parse s
  let q : Question ← fromJson? json
  unless toJson q == json do throw "Unexpected fields or values"
  return toJson (check q)

def main (args : List String) : IO UInt32 := do
  match args with
  | "constitution" :: rest => BrConst.Run.cli rest
  | "civil" :: rest => BrLaw.Run.cli rest
  | "criminal" :: rest => BrPenal.Run.cli rest
  | ["compare", arg] =>
    let input ← if arg == "-" then (← IO.getStdin).readToEnd else pure arg
    match compareRules input with
    | .ok answer => IO.println answer.compress; return 0
    | .error message => IO.eprintln message; return 1
  | [] =>
    for (source, run) in [("constitution", BrConst.Run.cli), ("civil", BrLaw.Run.cli),
                          ("criminal", BrPenal.Run.cli)] do
      IO.eprintln s!"Testing {source}"
      let rc ← run []
      if rc != 0 then return rc
    return 0
  | _ =>
    IO.eprintln "Usage: lake exe law (constitution|civil|criminal|compare) [JSON|-]"
    return 1
