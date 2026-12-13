import BrReview.Data
import BrLaw
import BrPenal
import BrConst

/-!
# The cross-check: looking up a unit in any of the three corpora

The Civil Code (`BrLaw.code`, labels as the Code numbers its articles: "1.240"), the criminal laws (`BrPenal.corpus`,
labels qualified by the instrument: "CP:27", "L9613:17-D") and the Constitution with the ADCT and the amendments' own
articles (`BrConst.corpus`: "CF:183", "ADCT:99", "EC103:20"), each from its own project at the revision pinned in
`audit/lake-manifest.json`. A cross-check fault or figure names its units by source, label and path; these functions read
their words and status.
-/

namespace BrCross

def ccUnit? (label path : String) : Option BrLaw.Unit :=
  (BrLaw.code.find? (·.label == label)).bind (fun a => a.units.find? (·.path == path))

def penalUnit? (label path : String) : Option BrPenal.Unit :=
  (BrPenal.corpus.find? (·.label == label)).bind (fun a => a.units.find? (·.path == path))

def constUnit? (label path : String) : Option BrConst.Unit :=
  (BrConst.corpus.find? (·.label == label)).bind (fun a => a.units.find? (·.path == path))

/-- The words of a unit as printed (empty when there is no such unit). -/
def wordsOf : Src → String → String → String
  | .cc, l, p => ((ccUnit? l p).map (·.words)).getD ""
  | .penal, l, p => ((penalUnit? l p).map (·.words)).getD ""
  | .const, l, p => ((constUnit? l p).map (·.words)).getD ""

/-- The unit exists and is in force. -/
def inForceAt : Src → String → String → Bool
  | .cc, l, p => match ccUnit? l p with
    | some u => match u.status with | .inForce => true | _ => false
    | none => false
  | .penal, l, p => match penalUnit? l p with
    | some u => match u.status with | .inForce => true | _ => false
    | none => false
  | .const, l, p => match constUnit? l p with
    | some u => match u.status with | .inForce => true | _ => false
    | none => false

/-- A phrase is printed in a unit in force. -/
def printedIn (src : Src) (label path phrase : String) : Bool :=
  inForceAt src label path && BrConst.quoted phrase (wordsOf src label path)

end BrCross
