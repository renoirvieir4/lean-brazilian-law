import BrConst.Kernel.Basic
import BrConst.Kernel.Words
import BrConst.Kernel.Numbering

/-!
# Rules

A `Norm` is one rule stated by one unit of the corpus: its kind, who bears it, what it requires, allows or does (in
our words, in Portuguese), under which conditions and exceptions, when, how much, and where a definition applies. It
cites (`refs`) the provisions it relies on as places, so a rule cannot point at a provision that does not exist;
`quote` is copied from the unit's own words, and the kernel checks it occurs there word for word.

An `Item` holds the rules one unit states (none, for a lead-in that only introduces its incisos, with a note saying
so). The theorems in `BrConst/Rules/*.lean` prove, per batch of articles: every item sits on a unit that exists and is
in force; every place a rule cites exists; every quote occurs in its unit's words; and every unit in force with
words has its item (`covers`). The rule's content is a reading, made by one reader and checked by a second.
-/

namespace BrConst

/-- The kind of a rule (review/rules/SPEC.md): a right, a duty, a prohibition, a permission, a competence (`power`),
the composition of an organ (`organization`), a procedure or quorum, a definition or requirement, a principle or
objective, an immunity or exemption, an allocation of public money (`allocation`: revenue sharing, earmarked minimums,
limits on spending), a transitional rule, a legal effect, an invalidity, or anything else. -/
inductive NKind where
  | right | duty | prohibition | permission | power | organization | procedure | definition | principle
  | immunity | allocation | transitional | effect | invalidity | other
  deriving DecidableEq, Repr, Inhabited

structure Norm where
  kind : NKind
  who : String
  what : String
  cond : List String := []
  exc : List String := []
  when : String := ""
  amt : String := ""
  scope : String := ""
  refs : List Loc := []
  quote : String
  deriving Repr, Inhabited

structure Item where
  loc : Loc
  rules : List Norm
  note : String := ""
  deriving Repr, Inhabited

/-- The item sits on a unit in force, every quote occurs in that unit's words, every cited place exists, and an
item with no rules says why. -/
def Item.ok (code : List Art) (it : Item) : Bool :=
  it.loc.inForce code &&
  (let w := it.loc.words code
   it.rules.all (fun n => n.quote != "" && quoted n.quote w && n.refs.all (Loc.valid code))) &&
  (!it.rules.isEmpty || it.note != "")

/-- The units in force with words of the articles at positions `arts`, as (article position, unit position). An
amendment's articles that only write text into the Constitution are not among them: that text is read where it
stands. -/
def liveUnits (code : List Art) (arts : List Nat) : List (Nat × Nat) :=
  arts.flatMap fun i =>
    match nth code i with
    | some a => ((a.units.zip (List.range a.units.length)).filter
        (fun p => p.1.status == .inForce && !p.1.amending && !(p.1.words.data.all (fun c => c == ' ' || c == '.' || c == ';' || c == ':' || c == ',')))).map (fun p => (i, p.2))
    | none => []

/-- The items account for every unit in force with words of the articles at `arts`, one each, in order. -/
def covers (code : List Art) (arts : List Nat) (items : List Item) : Bool :=
  items.map (fun it => (it.loc.art, it.loc.idx)) == liveUnits code arts

end BrConst
