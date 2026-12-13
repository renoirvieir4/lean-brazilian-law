import BrConst.Kernel.Basic
import BrConst.Kernel.Words

/-!
# Quantities read from the words

The Constitution sets shares of revenue, minimum spending, phase-in schedules, ages, quorums and years. A `Fig` names
the words of one figure as the text prints them, and the unit that prints them; the kernel checks the words occur in
that unit, word for word, and reads their value itself:

* a percentage or a number of percentage points, in digits and words ("21,5% (vinte e um inteiros e cinco décimos por
  cento)", "10 (dez) pontos percentuais"), or in words alone ("vinte e dois inteiros e cinco décimos por cento"), in
  thousandths of a point: 21,5% is 21500. When both digits and words are printed they must agree (`figureAgrees`);
* a fraction ("9/10 (nove décimos)", "três quintos", "dois terços"), as (numerator, denominator);
* a whole number in digits or words: an age ("trinta e cinco anos", "75 (setenta e cinco) anos"), a year ("2029").

The sums and orders stated in `BrConst/Quantities.lean` are then proved by the kernel from these readings.
-/

namespace BrConst

/-- A figure of the law: the unit that prints it (label and path) and its words, exactly as printed. -/
structure Fig where
  label : String
  path : String
  words : String
  deriving Repr, DecidableEq, Inhabited

/-- The words are printed in the unit. -/
def Fig.printed (code : List Art) (f : Fig) : Bool := quoted f.words (wordsAt code f.label f.path)

/-- The digits before the parenthesis and the words inside it: "21,5% (vinte ... por cento)" ↦ ("21,5%", "vinte ...
por cento"); none when the figure is in words alone. -/
def splitParen (s : String) : Option (String × String) :=
  match splitChars '(' s.data with
  | [d, w] => some (String.mk (d.reverse.dropWhile (· == ' ')).reverse, String.mk (w.filter (· != ')')))
  | _ => none

/-- Drop the words that name the unit of a percentage: "por cento", "pontos percentuais", "ponto percentual". -/
def stripPct (ws : List String) : List String :=
  match ws.reverse with
  | "cento" :: "por" :: r => r.reverse
  | "percentuais" :: "pontos" :: r | "percentual" :: "ponto" :: r => r.reverse
  | _ => ws

/-- A percentage or a number of percentage points, in thousandths of a point. In digits and words, the two must agree
and the digits give the value; in words alone, the words give it. -/
def pctValue (s : String) : Option Nat :=
  match splitParen s with
  | some (d, w) =>
    let ws := stripPct (figWords w)
    let wsWords := String.intercalate " " ws
    if figureAgrees d wsWords then decDigits (stripDigitsUnit (d.data.filter (· != ' '))) else none
  | none => decWords (stripPct (figWords s))

/-- A fraction: "9/10 (nove décimos)" (digits and words must agree), or in words alone, "três quintos", "dois
terços", "metade". -/
def fracValue (s : String) : Option (Nat × Nat) :=
  match splitParen s with
  | some (d, w) =>
    if figureAgrees d w then
      match splitChars '/' d.data with
      | [n, m] => (match digitsValue (String.mk n), digitsValue (String.mk m) with
                   | some a, some b => some (a, b)
                   | _, _ => none)
      | _ => none
    else none
  | none =>
    match (figWords s).reverse with
    | ["metade"] => some (1, 2)
    | den :: num => (match ptWordsAux num.reverse 0 0, ptDenominator den with
                     | some a, some b => some (a, b)
                     | _, _ => none)
    | [] => none

/-- A whole number: digits with words ("75 (setenta e cinco)", which must agree), digits alone ("2029"), or words
alone ("trinta e cinco"). -/
def natValue (s : String) : Option Nat :=
  match splitParen s with
  | some (d, w) => if figureAgrees d w then digitsValue d else none
  | none => match digitsValue s with
    | some v => some v
    | none => ptValue s

/-- Read with `pctValue`, and zero when the words do not read (a theorem stating a sum fails then). -/
def Fig.pct (f : Fig) : Nat := (pctValue f.words).getD 0
def Fig.num (f : Fig) : Nat := (natValue f.words).getD 0
def Fig.frac (f : Fig) : Nat × Nat := (fracValue f.words).getD (0, 1)

/-- Every figure of a list is printed where it says, and reads. -/
def figsRead (code : List Art) (fs : List Fig) (read : String → Bool) : Bool :=
  fs.all fun f => f.printed code && read f.words

/-- a/b < c/d, for fractions with positive denominators. -/
def fracLt (x y : Nat × Nat) : Bool := x.1 * y.2 < y.1 * x.2

def sumPct (fs : List Fig) : Nat := (fs.map Fig.pct).foldl (· + ·) 0

def strictlyDecreasing : List Nat → Bool
  | a :: b :: r => a > b && strictlyDecreasing (b :: r)
  | _ => true

def strictlyIncreasing : List Nat → Bool
  | a :: b :: r => a < b && strictlyIncreasing (b :: r)
  | _ => true


/-! ## Bracket tables

Sibling units that split one quantity into ranges ("até 100.000 (cem mil) habitantes", "entre 100.000 (cem mil) e
300.000 (trezentos mil)", "de mais de 1.200.000 ... e de até 1.350.000 ...", "acima de 8.000.001 ..."). Each bound is
its connector and its figure as printed; the kernel checks both occur together in the unit's words, reads the figure,
and takes the connector's meaning: a lower bound ("mais de", "acima de", "de", "entre") or an upper one ("até", "e" of
"entre ... e"), inclusive ("até", "entre", "e", "de") or strict ("mais de", "acima de"). `boundaryFaults` lists every
value at or beside a bound that falls in two rows of the table, or in none. -/

structure Bound where
  conn : String
  fig : String
  deriving Repr, DecidableEq, Inhabited

structure Row where
  label : String
  path : String
  bounds : List Bound
  deriving Repr, DecidableEq, Inhabited

def Bound.value (b : Bound) : Nat := (natValue b.fig).getD 0
def Bound.isLower (b : Bound) : Bool :=
  ["mais de", "de mais de", "com mais de", "acima de", "superior a", "entre", "de"].contains b.conn
def Bound.inclusive (b : Bound) : Bool := ["até", "de até", "entre", "e", "de"].contains b.conn

/-- The row's bounds are printed in its unit, each figure reads, and each connector is one the table knows. -/
def Row.printed (code : List Art) (r : Row) : Bool :=
  r.bounds.all fun b => quoted (b.conn ++ " " ++ b.fig) (wordsAt code r.label r.path) && (natValue b.fig).isSome &&
    ["mais de", "de mais de", "com mais de", "acima de", "superior a", "entre", "de", "até", "de até", "e"].contains b.conn

/-- The row covers the value `n`. -/
def Row.has (r : Row) (n : Nat) : Bool :=
  r.bounds.all fun b =>
    if b.isLower then (if b.inclusive then n ≥ b.value else n > b.value)
    else (if b.inclusive then n ≤ b.value else n < b.value)

/-- Every bound of the table, and the values beside it. -/
def boundaryPoints (t : List Row) : List Nat :=
  ((t.flatMap (fun r => r.bounds.flatMap (fun b => [b.value - 1, b.value, b.value + 1]))).filter (· ≥ 1)).eraseDups

/-- Insertion into a sorted list, and insertion sort (structural, so the kernel reduces it). -/
def insertSorted (n : Nat) : List Nat → List Nat
  | [] => [n]
  | m :: ms => if n ≤ m then n :: m :: ms else m :: insertSorted n ms

def isort : List Nat → List Nat
  | [] => []
  | n :: ns => insertSorted n (isort ns)

/-- The values at or beside a bound that fall in two rows or more, or in none: (value, the rows that cover it). -/
def boundaryFaults (t : List Row) : List (Nat × List String) :=
  (isort (boundaryPoints t)).filterMap fun n =>
    let k := (t.filter (·.has n)).map (·.path)
    if k.length == 1 then none else some (n, k)

end BrConst
