import BrConst.Kernel.Basic
import BrConst.Kernel.Words

/-!
# Numbering, and the drafting rules of Lei Complementar nº 95/1998

Brazilian law states how a law must be numbered. LC 95/1998, art. 10:

* I: the article is designated "Art.", followed by ordinal numbering up to the ninth ("Art. 9º") and cardinal from
  the tenth on ("Art. 10.");
* III: paragraphs are designated "§", ordinal up to the ninth and cardinal from the tenth; where there is only one,
  it is written out "parágrafo único";
* IV: incisos by Roman numerals, alíneas by lowercase letters, itens by Arabic numerals.

And art. 12, III, b: an article added to a law takes the number of the article before it followed by capital
letters in alphabetical order ("Art. 1.358-A", "Art. 1.358-B"), never a renumbering.

These checks read the structure (`Art`, `Unit`) and the designations as printed. Each returns the exact list of
places that fail; the theorems in `BrConst/Checks.lean` state those lists and the kernel proves them.
-/

namespace BrConst

/-! ## Article sequence -/

/-- The letter after a suffix, as LC 95/1998, art. 12, III, b counts them: "" ↦ "A", "A" ↦ "B", ..., "Z" ↦ "AA",
"AZ" ↦ "BA". -/
def nextSuffix (s : String) : String :=
  match s.data with
  | [] => "A"
  | [c] => if c == 'Z' then "AA" else String.mk [Char.ofNat (c.toNat + 1)]
  | [a, b] => if b == 'Z' then String.mk [Char.ofNat (a.toNat + 1), 'A'] else String.mk [a, Char.ofNat (b.toNat + 1)]
  | _ => ""

/-- The suffix after a sub-lettered one: "M-A" ↦ "M-B". -/
def nextSub (s : String) : String :=
  match s.data.reverse with
  | c :: '-' :: r => String.mk ((Char.ofNat (c.toNat + 1) :: '-' :: r).reverse)
  | _ => ""

/-- The letters before the sub-letter: "M-A" ↦ "M". -/
def subBase (s : String) : String :=
  match s.data.reverse with
  | _ :: '-' :: r => String.mk r.reverse
  | _ => s

/-- `b` may follow `a`: the next number with no suffix, or the same number with the next letter. A sub-lettered
article ("359-M-A", inserted between 359-M and 359-N) is accepted in sequence here and listed by `subLettered`. -/
def follows (a b : Art) : Bool :=
  (b.num == a.num + 1 && b.suffix == "") || (b.num == a.num && b.suffix == nextSuffix a.suffix) ||
  (b.num == a.num && (b.suffix == a.suffix ++ "-A" || (b.suffix != "" && b.suffix == nextSub a.suffix) ||
    (a.suffix != subBase a.suffix && b.suffix == nextSuffix (subBase a.suffix))))

/-- Articles whose designation carries a second letter after a second hyphen ("Art. 359-M-A"): LC 95/1998, art. 12,
III, b adds capital letters after the number of the article before ("359-MA"), with no second hyphen. -/
def subLettered (code : List Art) : List String :=
  code.filterMap fun a => if a.suffix != subBase a.suffix then some a.label else none

/-- Consecutive articles that do not follow one another (a number skipped, repeated, or out of order). -/
def seqFaults : List Art → List (String × String)
  | a :: b :: t => (if follows a b then [] else [(a.label, b.label)]) ++ seqFaults (b :: t)
  | _ => []

/-! ## Units inside an article -/

/-- The segments of a path: "p2/I/a" ↦ ["p2", "I", "a"]. -/
def segs (p : String) : List String := if p.data.isEmpty then [] else splitOn p '/'

def parentOf (p : String) : String := "/".intercalate (segs p).dropLast

def lastSeg (p : String) : String := (segs p).getLast?.getD ""

/-- A paragraph segment "p12" ↦ 12. -/
def parNum (s : String) : Option Nat :=
  match s.data with
  | 'p' :: ds => if !ds.isEmpty && ds.all Char.isDigit then some (ds.foldl (fun n c => 10 * n + (c.toNat - 48)) 0) else none
  | _ => none

/-- The kind and value of a designation segment: paragraph, inciso (Roman), alínea (letter), item (digits). -/
inductive Seg where
  | par (n : Nat) | unique | inciso (n : Nat) | alinea (n : Nat) | item (n : Nat) | pena | bad
  /-- a unit added between two others, lettered after the one before it ("IV-A", "p2-A"): its base's value and the
  letter's place (A = 1) -/
  | lettered (base : Nat) (k : Nat)
  deriving DecidableEq, Repr

/-- A designation split at its letter: "IV-A" ↦ ("IV", "A"); one with no letter ↦ itself and "". -/
def splitLetter (s : String) : String × String :=
  match (splitChars '-' s.data) with
  | [b, [l]] => if l.isUpper then (String.mk b, String.mk [l]) else (s, "")
  | _ => (s, "")

/-- A penalty line: "pena", or "pena2" for a second one printed in the same unit. -/
def isPena (s : String) : Bool :=
  match s.data with
  | 'p' :: 'e' :: 'n' :: 'a' :: ds => ds.all Char.isDigit
  | _ => false

def segBase (s : String) : Seg :=
  if s == "pu" then .unique
  else if isPena s then .pena
  else match parNum s with
  | some n => .par n
  | none =>
    match s.data with
    | [c] => if c.isLower then .alinea (c.toNat - 96) else
             match roman s with | some n => .inciso n | none => .bad
    | cs => if !cs.isEmpty && cs.all Char.isDigit then .item (cs.foldl (fun n c => 10 * n + (c.toNat - 48)) 0)
            else match roman s with | some n => .inciso n | none => .bad

def segOf (s : String) : Seg :=
  let (b, l) := splitLetter s
  if l.data.isEmpty then segBase s
  else match segBase b with
    | .par n | .inciso n => Seg.lettered n ((l.data.headD (Char.ofNat 65)).toNat - 64)
    | _ => .bad

/-- The segment that must come before `s` in the same container, if any: for a lettered unit, its base or the
letter before. -/
def predSeg (s : String) : Option String :=
  match segOf s with
  | .lettered _ k =>
    let (b, _) := splitLetter s
    if k ≤ 1 then some b else some (b ++ "-" ++ String.mk [Char.ofNat (64 + k - 1)])
  | .par n => if n ≤ 1 then none else some ("p" ++ toString (n - 1))
  | .inciso n => if n ≤ 1 then none else some (toRoman (n - 1))
  | .alinea n => if n ≤ 1 then none else some (String.mk [Char.ofNat (96 + n - 1)])
  | .item n => if n ≤ 1 then none else some (toString (n - 1))
  | _ => none

def joinPath (parent seg : String) : String := if parent.isEmpty then seg else parent ++ "/" ++ seg

/-- Designations that skip one: the unit's predecessor (§ 1º before § 2º, II before III, a before b) is not among
the units printed before it in the same article. Alínea l may follow j: the Portuguese alphabet the Code was written
in (until the orthographic agreement of 1990, in force from 2009) had no k. -/
def gapsIn (a : Art) : List (String × String) :=
  let rec go : List Unit → List String → List (String × String)
    | [], _ => []
    | u :: us, seen =>
      let rest := go us (u.path :: seen)
      if u.path.data.isEmpty then rest else
      match predSeg (lastSeg u.path) with
      | some p => if seen.contains (joinPath (parentOf u.path) p) ||
          (lastSeg u.path == "l" && seen.contains (joinPath (parentOf u.path) "j")) then rest else (a.label, u.path) :: rest
      | none => rest
  go a.units []

/-- Designations printed twice in one article. -/
def dupsIn (a : Art) : List (String × String) :=
  let rec go : List Unit → List String → List (String × String)
    | [], _ => []
    | u :: us, seen => (if seen.contains u.path then [(a.label, u.path)] else []) ++ go us (u.path :: seen)
  go a.units []

/-- Segments that are not a well-formed designation (a Roman numeral not in standard form, an unknown form). -/
def badSegsIn (a : Art) : List (String × String) :=
  a.units.filterMap fun u =>
    if u.path.data.isEmpty then none
    else
      let ok := (segs u.path).all fun s =>
        match segOf s with
        | .bad => false
        | .inciso _ => romanStandard s
        | .lettered _ _ => (match segBase (splitLetter s).1 with
            | .inciso _ => romanStandard (splitLetter s).1
            | .par _ => true
            | _ => false)
        | _ => true
      if ok then none else some (a.label, u.path)

/-! ## LC 95/1998, art. 10 -/

/-- A designation as printed ends in an ordinal mark: "Art. 1 o", "§ 2º", "§ 3°" (a point after it is allowed). -/
def printedOrdinal (s : String) : Bool :=
  match (s.data.reverse.dropWhile (fun c => c == '.' || c == ' ')) with
  | c :: d :: _ => c == 'º' || c == '°' || c == 'ª' || (c == 'o' && (d.isDigit || d == ' '))
  | _ => false

/-- Art. 10, I: an article's designation is ordinal up to the ninth and cardinal from the tenth on. A lettered
article takes the form of its number ("Art. 4º-A", "Art. 10-A"). An amendment of one article prints "Artigo
único", with no number. -/
def artOrdinalFaults (code : List Art) : List String :=
  code.filterMap fun a => if a.ordinal == decide (a.num < 10) || a.short == "único" then none else some a.label

/-- Art. 10, III: a paragraph's designation is ordinal up to the ninth and cardinal from the tenth on. -/
def parOrdinalFaults (code : List Art) : List (String × String) :=
  code.flatMap fun a => a.units.filterMap fun u =>
    match segOf u.path with
    | .par n => if printedOrdinal u.printed == decide (n < 10) then none else some (a.label, u.path)
    | _ => none

/-- Art. 10, III: one paragraph alone is written "parágrafo único", so an article with § 1º has a § 2º. -/
def loneParagraphs (code : List Art) : List String :=
  code.filterMap fun a =>
    if a.units.any (·.path == "p1") && !a.units.any (·.path == "p2") then some a.label else none

/-- Art. 10, III: "parágrafo único" means the only paragraph, so it is never printed beside a numbered one. -/
def uniqueBesideNumbered (code : List Art) : List String :=
  code.filterMap fun a =>
    if a.units.any (·.path == "pu") && a.units.any (fun u => (parNum u.path).isSome) then some a.label else none

/-- The designation "Art." is printed with its point. -/
def artDotFaults (code : List Art) : List String :=
  code.filterMap fun a => if a.artDot || a.short == "único" then none else some a.label

/-- A designation with its ordinal mark removed: "Art. 4º-A" ↦ "Art. 4-A", "Art. 4o-A" ↦ "Art. 4-A". -/
def dropOrdinal : List Char → List Char
  | d :: c :: r => if d.isDigit && (c == 'º' || c == '°' || c == 'o') then d :: dropOrdinal r else d :: dropOrdinal (c :: r)
  | r => r

/-- An article's printed designation shows its own number, as the law numbers it ("Art. 10-A", not "Art. 10A"). -/
def printedLabelFaults (code : List Art) : List String :=
  code.filterMap fun a =>
    match a.units with
    | u :: _ => if occurs a.short.data (dropOrdinal u.printed.data) then none else some a.label
    | [] => some a.label

/-- A numbered paragraph printed without its sign ("1º São convalidados ...", not "§ 1º São convalidados ..."). -/
def parSignFaults (code : List Art) : List (String × String) :=
  code.flatMap fun a => a.units.filterMap fun u =>
    match segOf (lastSeg u.path) with
    | .par _ => if u.printed.data.head? == some '§' then none else some (a.label, u.path)
    | _ => none


/-- The kind of a list item's last segment: 1 an inciso ("IV", "IV-A"), 2 an alínea ("b"), 3 an item ("2"), 0 anything
else (the caput, a paragraph). -/
def listKind (s : String) : Nat :=
  match s.data with
  | [] => 0
  | c :: rest =>
    if c.isLower && (rest.isEmpty || (rest.length == 2 && rest.head? == some '-')) then 2
    else if c.isDigit && s.data.all Char.isDigit then 3
    else if "IVXLC".data.contains c && s.data.all (fun d => "IVXLC-ABCDEFGHJKMNOPQRSTUWYZ".data.contains d) then 1
    else 0

/-- The first `n` segments of a path, joined ("p2/I/a", 2 ↦ "p2/I"). -/
def pathPrefix (p : String) (n : Nat) : String := "/".intercalate ((splitOn p '/').take n)

def pathDepth (p : String) : Nat := (splitOn p '/').length

/-- The next item of the same list as `u`: the first later unit at the same depth, under the same parent, of the same
kind; none once the units leave that parent. -/
def nextItem (u : Unit) : List Unit → Option Unit
  | [] => none
  | v :: vs =>
    let d := pathDepth u.path
    if pathDepth v.path == d && pathPrefix v.path (d - 1) == pathPrefix u.path (d - 1) &&
        listKind (lastSeg v.path) == listKind (lastSeg u.path) then some v
    else if pathDepth v.path ≤ d && pathPrefix v.path (d - 1) != pathPrefix u.path (d - 1) then none
    else nextItem u vs

/-- Ends with a full stop. -/
def endsStop (w : String) : Bool :=
  match (w.data.reverse.dropWhile (· == ' ')) with
  | '.' :: _ => true
  | _ => false

/-- A list item that closes with a full stop although another item of the same list, in force, follows it: an inciso
or alínea that ended its list until an amendment added items after it and left its full stop. -/
def listStopFaultsAux : List Unit → List String
  | [] => []
  | u :: us =>
    (if u.status == .inForce && !u.path.isEmpty && listKind (lastSeg u.path) != 0 && endsStop u.words &&
        ((nextItem u us).map (·.status == .inForce)).getD false then [u.path] else []) ++ listStopFaultsAux us

def listStopFaults (code : List Art) : List (String × String) :=
  code.flatMap fun a => (listStopFaultsAux a.units).map (fun p => (a.label, p))

end BrConst
