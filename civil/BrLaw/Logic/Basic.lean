import BrLaw.Code
import BrLaw.Kernel.Words
import BrLaw.Kernel.Numbering

/-!
# Models of provisions, tied to their words

The modules under `BrLaw/Logic/` model a few provisions as Lean definitions and prove how they fit together: whether
classes the Code draws cover every case once, whether one figure is used consistently, whether a prohibition keeps a
sanction, whether two regimes treat like cases alike. A model is a reading. What ties it to the Code is that every
definition cites the words it models, and a theorem proves those words occur, word for word, at that place in the
official text (`says`). The theorems about the model are then ordinary proofs.
-/

namespace BrLaw.Logic

open BrLaw

/-- The words of the unit `path` of the article `label` ("" when there is none). -/
def wordsAt (label path : String) : String :=
  match code.find? (fun a => a.label == label) with
  | some a => ((a.units.find? (fun u => u.path == path)).map Unit.words).getD ""
  | none => ""

/-- The words `q` occur, word for word, in the unit `path` of the article `label`. -/
def says (label path q : String) : Bool := quoted q (wordsAt label path)

/-- The unit is in force. -/
def inForceAt (label path : String) : Bool :=
  match code.find? (fun a => a.label == label) with
  | some a => ((a.units.find? (fun u => u.path == path)).map (fun u => u.status == .inForce)).getD false
  | none => false

end BrLaw.Logic
