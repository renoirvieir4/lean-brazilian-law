import BrPenal.Kernel.Basic
import BrPenal.Kernel.Words
import BrPenal.Kernel.Numbering

/-!
# Rules

A `Norm` is one rule stated by one unit of the corpus: its kind, who bears it, what it requires, allows or does (in
our words, in Portuguese), under which conditions and exceptions, when, how much, and where a definition applies. It
cites (`refs`) the provisions it relies on as places, so a rule cannot point at a provision that does not exist;
`quote` is copied from the unit's own words, and the kernel checks it occurs there word for word.

An `Item` holds the rules one unit states (none, for a lead-in that only introduces its incisos, with a note saying
so). The theorems in `BrPenal/Rules/*.lean` prove, per batch of articles: every item sits on a unit that exists and is
in force; every place a rule cites exists; every quote occurs in its unit's words; and every unit in force with
words has its item (`covers`). The rule's content is a reading, made by one reader and checked by a second.
-/

namespace BrPenal

/-- The kind of a rule. The first three are the criminal law's own: a punishable conduct (`crime`, the penalty for
it being in the penalty layer), a change to the penalty (`penaltyChange`: an increase, a decrease, a qualifier stated
as a fraction, an aggravating or mitigating circumstance, a substitution), and the end of punishability
(`extinction`: extinction of punibility, exemption from penalty, judicial pardon). -/
inductive NKind where
  | crime | penaltyChange | extinction
  | duty | prohibition | permission | power | right | exemption | definition | presumption | invalidity
  | effect | procedure | other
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

/-- The units in force with words of the articles at positions `arts`, as (article position, unit position). Penalty
lines ("Pena - ...") are not among them: the penalty layer reads those (`Penalty.lean`). -/
def liveUnits (code : List Art) (arts : List Nat) : List (Nat × Nat) :=
  arts.flatMap fun i =>
    match nth code i with
    | some a => ((a.units.zip (List.range a.units.length)).filter
        (fun p => p.1.status == .inForce && !isPena (lastSeg p.1.path) && !(p.1.words.data.all (fun c => c == ' ' || c == '.' || c == ';' || c == ':' || c == ',')))).map (fun p => (i, p.2))
    | none => []

/-- The items account for every unit in force with words of the articles at `arts`, one each, in order. -/
def covers (code : List Art) (arts : List Nat) (items : List Item) : Bool :=
  items.map (fun it => (it.loc.art, it.loc.idx)) == liveUnits code arts

end BrPenal
