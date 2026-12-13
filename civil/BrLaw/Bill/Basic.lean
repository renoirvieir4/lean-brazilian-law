import BrLaw.Kernel.Basic
import BrLaw.Kernel.Words
import BrLaw.Kernel.Numbering

/-!
# A bill that amends the Code, applied in Lean

PL nº 4/2025 rewrites the Civil Code by substitution (LC 95/1998, art. 12, III): its Art. 2 quotes each article
it changes or adds, unit by unit, and its Art. 20 lists the provisions it revokes. Here the bill is data
(`Instr`, one per quoted article; a list of revocations), and `amend` applies it to the Code in force, in Lean.

Semantics, as Brazilian drafting uses the form:
* a dotted line keeps the unit as it is (`Body.keep`); words replace it (`Body.text`); "Revogado" revokes it;
* an instruction that keeps some unit with a dotted line amends the article in part: the units it does not mention
  stay (`isPartial`). One with no dotted line rewrites the article whole: what it does not reproduce is gone (LC
  95/1998, art. 12, III, d: an article reordered by suppression);
* an article printed "Revogado" and nothing else is revoked whole;
* an article the Code lacks is added, in its place in the Code's order (`artLt`).

The lint (`BrLaw/Bill/Lint.lean`) then states, and the kernel proves, the exact list of findings of each check: per
instruction against the Code in force (`instrIssues`), per revocation (`revIssues`), and over the Code as amended
(numbering, and every citation read in its words).
-/

namespace BrLaw.Bill

open BrLaw

/-- What an instruction does to one unit. `text` carries the designation as the bill prints it and the new words. -/
inductive Body where
  | keep
  | text (printed words : String)
  | revoked (printed : String)
  deriving Repr, Inhabited

structure BUnit where
  path : String
  body : Body
  deriving Repr, Inhabited

/-- One quoted article of the bill: its label, number and letters, its designation as printed, and its units. -/
structure Instr where
  label : String
  num : Nat
  suffix : String
  printed : String
  units : List BUnit
  deriving Repr, Inhabited

def noteText : String := "Redação dada pelo PL nº 4/2025"
def noteRev : String := "Revogado pelo PL nº 4/2025"

def Body.isKeep : Body → Bool
  | .keep => true
  | _ => false

def Body.isText : Body → Bool
  | .text _ _ => true
  | _ => false

def unitFrom (bu : BUnit) : Option Unit :=
  match bu.body with
  | .keep => none
  | .text p w => some { path := bu.path, status := .inForce, printed := p, words := w, notes := [noteText] }
  | .revoked p => some { path := bu.path, status := .revoked, printed := p, words := "", notes := [noteRev] }

def isPartial (i : Instr) : Bool := i.units.any (fun u => u.body.isKeep)

def wholeRevocation (i : Instr) : Bool :=
  match i.units with
  | [u] => u.path == "" && (match u.body with | .revoked _ => true | _ => false)
  | _ => false

/-! ## The canonical order of an article's units: the caput and its incisos, then the paragraphs -/

def lexLt : List Nat → List Nat → Bool
  | [], [] => false
  | [], _ :: _ => true
  | _ :: _, [] => false
  | a :: as, b :: bs => a < b || (a == b && lexLt as bs)

def segKey (s : String) : List Nat :=
  match segOf s with
  | .lettered n k => [n, k]
  | .par n | .inciso n | .alinea n | .item n => [n, 0]
  | _ => [0, 0]

/-- The sort key of a path; the caput's is []. -/
def pathKey (p : String) : List Nat :=
  match segs p with
  | [] => []
  | s :: rest =>
    let head := if s == "pu" then [1, 0]
      else match segOf s with
        | .par n => [n, 0]
        | .lettered n k => (match segBase (splitLetter s).1 with | .par _ => [n, k] | _ => [0] ++ [n, k])
        | _ => [0] ++ segKey s
    head ++ rest.flatMap segKey

/-- Insert before the first unit not strictly earlier, so that units of equal key keep their order (a stable sort,
as Python's `sorted`). -/
def insertUnit (u : Unit) : List Unit → List Unit
  | [] => [u]
  | v :: vs => if lexLt (pathKey v.path) (pathKey u.path) then v :: insertUnit u vs else u :: v :: vs

def sortUnits : List Unit → List Unit
  | [] => []
  | u :: us => insertUnit u (sortUnits us)

def artStatus (us : List Unit) : Status := if us.any (·.status == .inForce) then .inForce else .revoked

/-- The units of an article once the instruction is applied. -/
def applyUnits (cur : List Unit) (i : Instr) : List Unit :=
  if wholeRevocation i then cur.map (fun u => { u with status := .revoked, notes := u.notes ++ [noteRev] })
  else
    let given := i.units.filterMap (fun bu => if bu.body.isKeep then cur.find? (·.path == bu.path) else unitFrom bu)
    let kept := if isPartial i then cur.filter (fun u => !i.units.any (·.path == u.path)) else []
    sortUnits (given ++ kept)

def newArt (i : Instr) : Art :=
  let us := sortUnits (i.units.filterMap unitFrom)
  { label := i.label, num := i.num, suffix := i.suffix, ordinal := false, artDot := true, ctx := [],
    status := artStatus us, units := us }

/-! ## The order of articles: by number, then by letters as they run (A..Z before AA..ZZ) -/

def charsLt : List Char → List Char → Bool
  | [], [] => false
  | [], _ :: _ => true
  | _ :: _, [] => false
  | a :: as, b :: bs => a.toNat < b.toNat || (a == b && charsLt as bs)

def suffixLt (a b : String) : Bool :=
  a.data.length < b.data.length || (a.data.length == b.data.length && charsLt a.data b.data)

def artLt (n : Nat) (s : String) (m : Nat) (t : String) : Bool := n < m || (n == m && suffixLt s t)

/-- The Code and the bill's instructions, both in article order, merged: an article the bill quotes is rewritten, one
it adds is inserted in its place. `fuel` bounds the recursion (the two lengths suffice), so the kernel can unfold it. -/
def mergeArts : Nat → List Art → List Instr → List Art
  | 0, _, _ => []
  | _ + 1, [], is => is.map newArt
  | _ + 1, as, [] => as
  | f + 1, a :: as, i :: is =>
    if a.num == i.num && a.suffix == i.suffix then
      let us := applyUnits a.units i
      { a with units := us, status := artStatus us } :: mergeArts f as is
    else if artLt i.num i.suffix a.num a.suffix then newArt i :: mergeArts f (a :: as) is
    else a :: mergeArts f as (i :: is)

def pathWithin (p q : String) : Bool := leads (p ++ "/").data q.data

/-- One provision Art. 20, XI of the bill revokes: its article (number, letters, label) and path ("" the whole
article). The list is in the Code's order, so it is applied by merging, as the instructions are. -/
structure Rev where
  num : Nat
  suffix : String
  label : String
  path : String
  deriving Repr, Inhabited

def revHits (rs : List Rev) (u : Unit) : Bool :=
  rs.any (fun r => r.path == "" || r.path == u.path || pathWithin r.path u.path)

def revokeArt (a : Art) (rs : List Rev) : Art :=
  let us := a.units.map fun u =>
    if u.status == .inForce && revHits rs u then { u with status := .revoked, notes := u.notes ++ [noteRev] } else u
  { a with units := us, status := artStatus us }

/-- The revocations of one article, taken from the front of the list, and the rest. -/
def takeRevs (n : Nat) (s : String) : List Rev → List Rev × List Rev
  | [] => ([], [])
  | r :: rs => if r.num == n && r.suffix == s then let (a, b) := takeRevs n s rs; (r :: a, b) else ([], r :: rs)

/-- Art. 20 of the bill applied: the articles and the revocations, both in the Code's order, merged. -/
def revokeAll : Nat → List Art → List Rev → List Art
  | 0, as, _ => as
  | _, as, [] => as
  | _, [], _ => []
  | f + 1, a :: as, r :: rs =>
    if a.num == r.num && a.suffix == r.suffix then
      let (mine, rest) := takeRevs a.num a.suffix (r :: rs)
      revokeArt a mine :: revokeAll f as rest
    else if artLt r.num r.suffix a.num a.suffix then revokeAll f (a :: as) rs
    else a :: revokeAll f as (r :: rs)

/-- The Code as the bill would leave it. -/
def amend (code : List Art) (instrs : List Instr) (revs : List Rev) : List Art :=
  let merged := mergeArts (code.length + instrs.length + 1) code instrs
  revokeAll (merged.length + revs.length + 1) merged revs

/-! ## Checks of each instruction against the Code in force

`rewriteMissing`: an unlettered article the Code lacks (the bill rewrites an article that does not exist).
`keepMissing`: a dotted line keeps a unit the article lacks (the instruction cannot find its place).
`reusesRevoked`: new words for an article or unit the Code has revoked or vetoed, which LC 95/1998, art. 12, III, c
forbids ("é vedado o aproveitamento do número de dispositivo revogado, vetado ...").
`unmentioned`: a unit of a partly amended article that the instruction neither reproduces, keeps nor revokes. -/

def issuesFor (a? : Option Art) (i : Instr) : List (String × String × String) :=
  match a? with
  | none =>
    (if i.suffix.data.isEmpty then [(i.label, "", "rewriteMissing")] else []) ++
    i.units.filterMap (fun bu => if bu.body.isKeep && bu.path != "…" then some (i.label, bu.path, "keepMissing") else none)
  | some a =>
    let cur := a.units
    let capRev := (cur.find? (·.path == "")).any (·.status != .inForce) &&
      i.units.any (fun bu => bu.path == "" && bu.body.isText)
    let artLevel := if a.status != .inForce && i.units.any (·.body.isText) && !capRev
      then [(i.label, "", "reusesRevoked")] else []
    let perUnit := i.units.flatMap fun bu =>
      let c := cur.find? (·.path == bu.path)
      (if bu.body.isKeep && c.isNone && bu.path != "…" then [(i.label, bu.path, "keepMissing")] else []) ++
      (if bu.body.isText && c.any (·.status != .inForce) then [(i.label, bu.path, "reusesRevoked")] else [])
    let unmentioned := if !wholeRevocation i && isPartial i
      then cur.filterMap (fun u => if !i.units.any (·.path == u.path) && u.status == .inForce
        then some (i.label, u.path, "unmentioned") else none)
      else []
    artLevel ++ perUnit ++ unmentioned

/-- The issues of every instruction, walking the Code and the instructions together in article order. -/
def instrIssues : Nat → List Art → List Instr → List (String × String × String)
  | 0, _, _ => []
  | _ + 1, _, [] => []
  | f + 1, [], i :: is => issuesFor none i ++ instrIssues f [] is
  | f + 1, a :: as, i :: is =>
    if a.num == i.num && a.suffix == i.suffix then issuesFor (some a) i ++ instrIssues f as is
    else if artLt i.num i.suffix a.num a.suffix then issuesFor none i ++ instrIssues f (a :: as) is
    else instrIssues f as (i :: is)

/-! ## Checks of each revocation (Art. 20, XI)

`revokesAbsent`: the Code has no such unit. `revokesInactive`: it is already revoked or vetoed. `revokesRewritten`: the
same bill gives it new words. Both walks merge in the Code's order. -/

def revUnitIssues (a? : Option Art) (r : Rev) : List (String × String × String) :=
  match a?.bind (fun a => a.units.find? (·.path == r.path)) with
  | none => [(r.label, r.path, "revokesAbsent")]
  | some u => if u.status != .inForce then [(r.label, r.path, "revokesInactive")] else []

def revAgainstCode : Nat → List Art → List Rev → List (String × String × String)
  | 0, _, _ => []
  | _, _, [] => []
  | f + 1, [], r :: rs => revUnitIssues none r ++ revAgainstCode f [] rs
  | f + 1, a :: as, r :: rs =>
    if a.num == r.num && a.suffix == r.suffix then revUnitIssues (some a) r ++ revAgainstCode f (a :: as) rs
    else if artLt r.num r.suffix a.num a.suffix then revUnitIssues none r ++ revAgainstCode f (a :: as) rs
    else revAgainstCode f as (r :: rs)

def revAgainstBill : Nat → List Instr → List Rev → List (String × String × String)
  | 0, _, _ => []
  | _, _, [] => []
  | _, [], _ => []
  | f + 1, i :: is, r :: rs =>
    if i.num == r.num && i.suffix == r.suffix then
      (if i.units.any (fun bu => bu.path == r.path && bu.body.isText) then [(r.label, r.path, "revokesRewritten")] else [])
        ++ revAgainstBill f (i :: is) rs
    else if artLt r.num r.suffix i.num i.suffix then revAgainstBill f (i :: is) rs
    else revAgainstBill f is (r :: rs)

def revIssues (code : List Art) (instrs : List Instr) (revs : List Rev) : List (String × String × String) :=
  revAgainstCode (code.length + revs.length + 1) code revs ++ revAgainstBill (instrs.length + revs.length + 1) instrs revs

/-- The designation an instruction prints is one of the Code's forms: "Art. 1.829.", "Art. 4º", "Art. 4º-A.",
"Art. 198" (an article whose caput the bill keeps prints only its number before the dotted line). -/
def designationOk (i : Instr) : Bool :=
  let (b, l) := splitLetter i.label
  let forms := ["Art. " ++ i.label ++ ".", "Art. " ++ i.label ++ "º"] ++
    (if l.data.isEmpty then ["Art. " ++ i.label, "Art. " ++ i.label ++ "º ."] else ["Art. " ++ b ++ "º-" ++ l ++ "."])
  forms.contains i.printed

end BrLaw.Bill
