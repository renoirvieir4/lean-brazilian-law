import BrPenal.Kernel.Basic
import BrPenal.Kernel.Words

/-!
# Penalties, read by the kernel from the law's words

Every crime in the corpus carries its penalty in words: "Pena - reclusão, de 1 (um) a 6 (seis) anos, e multa.",
"Pena - detenção, de seis meses a dois anos, ou multa.", or inline, "A pena é de reclusão, de 2 (dois) a 8 (oito)
anos, e multa, se ...". `Sanction.read` reads those words: the kind of custody, the least and the most, in days,
and how a fine goes with it. The tables in `BrPenal/Penalties/*.lean` list what was read for every penalty, and the
kernel proves each entry by reading the unit's words again, so nothing in the table rests on the program that wrote
it.

Durations are counted in days, a month as 30 and a year as 360: every threshold the statutes set is a whole number of
months or years, so the comparisons below come out as the law's.

From the range follow the consequences the statutes attach to it:

* prescription before final judgment (CP art. 109): by the maximum, in six bands;
* infraction of lower offensive potential (Lei nº 9.099/1995, art. 61): maximum not above two years;
* conditional suspension of the process (Lei nº 9.099/1995, art. 89): minimum not above one year;
* non-prosecution agreement (CPP art. 28-A): minimum below four years (the article's other conditions, among them
  no violence or grave threat, are not in the range and are not decided here);
* preventive detention (CPP art. 313, I): maximum above four years, for intentional crimes.
-/

namespace BrPenal

/-- The kind of custody a penalty imposes. -/
inductive Custody where
  | reclusao | detencao | prisaoSimples | reclusaoOuDetencao
  deriving DecidableEq, Repr, Inhabited

/-- One range of custody: its kind, the least and the most, in days. -/
structure Range where
  custody : Custody
  lo : Nat
  hi : Nat
  deriving DecidableEq, Repr, Inhabited

/-- How a fine goes with the custody: none, as well ("e multa"), instead ("ou multa"), or a fine alone. -/
inductive FineMode where
  | none | cumulative | alternative | only
  deriving DecidableEq, Repr, Inhabited

/-- A penalty as the words state it: the ranges (more than one when the words give one per case, "se o documento é
público ... se o documento é particular"), and the fine. No range and no fine: the words give the penalty by
reference ("a cominada à falsificação"). -/
structure Sanction where
  ranges : List Range
  fine : FineMode
  deriving DecidableEq, Repr, Inhabited

/-! ## Reading the words -/

/-- Drop the punctuation around a word: "(um)", "anos,", "multa.", "(quarenta", "anos)." -/
def trimWord (w : List Char) : List Char :=
  let isP := fun c => c == '(' || c == ')' || c == ',' || c == '.' || c == ';' || c == ':' || c == '"' || c == '“' || c == '”'
  ((w.dropWhile isP).reverse.dropWhile isP).reverse

/-- The words of a unit, lower case, punctuation dropped. -/
def toks (s : String) : List String :=
  ((splitChars ' ' s.data).map (fun w => String.mk ((trimWord w).map Char.toLower))).filter (fun w => !w.data.isEmpty)

def isNumWord (w : String) : Bool := (ptUnit w).isSome || w == "mil" || w == "milhão" || w == "milhões"

/-- Number words at the head, joined by "e": "vinte e quatro", "seis". -/
def takeNum : List String → List String × List String
  | w :: "e" :: v :: r =>
    if isNumWord w && isNumWord v then
      let (a, b) := takeNum (v :: r)
      (w :: "e" :: a, b)
    else if isNumWord w then ([w], "e" :: v :: r) else ([], w :: "e" :: v :: r)
  | w :: r => if isNumWord w then
      let (a, b) := takeNum r
      (w :: a, b)
    else ([], w :: r)
  | [] => ([], [])

/-- A number at the head: digits (the words that spell them out are skipped; `Figures.lean` checks they agree),
or number words. -/
def readNum : List String → Option (Nat × List String)
  | w :: ws =>
    match digitsValue w with
    | some n => some (n, (takeNum ws).2)
    | none =>
      let (nw, rest) := takeNum (w :: ws)
      if nw.isEmpty then none else (ptWordsAux nw 0 0).map (fun v => (v, rest))
  | [] => none

/-- A unit of time, in days. -/
def unitDays : String → Option Nat
  | "ano" | "anos" => some 360
  | "mês" | "meses" => some 30
  | "dia" | "dias" => some 1
  | _ => none

/-- "de N [unidade] a M unidade": the least and the most, in days. -/
def readRange (c : Custody) (ws : List String) : Option (Range × List String) :=
  let ws := match ws with | "de" :: r => r | r => r
  match readNum ws with
  | none => none
  | some (n1, r1) =>
    let (u1, r2) := match r1 with
      | w :: r => match unitDays w with | some d => (some d, r) | none => (none, w :: r)
      | [] => (none, [])
    match r2 with
    | sep :: r3 =>
      if sep == "a" || sep == "até" then
        match readNum r3 with
        | some (n2, w :: r4) =>
          match unitDays w with
          | some d2 => some ({ custody := c, lo := n1 * u1.getD d2, hi := n2 * d2 }, r4)
          | none => none
        | _ => none
      else none
    | [] => none

def readCustody : List String → Option (Custody × List String)
  | "reclusão" :: "ou" :: "detenção" :: r => some (.reclusaoOuDetencao, r)
  | "reclusão" :: r => some (.reclusao, r)
  | "detenção" :: r => some (.detencao, r)
  | "prisão" :: "simples" :: r => some (.prisaoSimples, r)
  | _ => none

/-- Every range in the words, in order. A range with no custody word before it ("; e de um a três anos") takes the
last one named. -/
def scanRanges : Nat → Option Custody → List String → List Range
  | 0, _, _ => []
  | _, _, [] => []
  | f + 1, cur, w :: rest =>
    match readCustody (w :: rest) with
    | some (c, r) =>
      match readRange c r with
      | some (rg, r2) => rg :: scanRanges f (some c) r2
      | none => scanRanges f (some c) r
    | none =>
      match cur with
      | some c =>
        if w == "de" then
          match readRange c (w :: rest) with
          | some (rg, r2) => rg :: scanRanges f cur r2
          | none => scanRanges f cur rest
        else scanRanges f cur rest
      | none => scanRanges f cur rest

/-- The word before the first "multa": "ou" makes the fine an alternative; anything else ("e", "além da"), cumulative. -/
def fineAfter : List String → Option String → FineMode
  | [], _ => .none
  | "multa" :: _, prev => if prev == some "ou" then .alternative else .cumulative
  | w :: r, _ => fineAfter r (some w)

/-- The penalty the words state. -/
def Sanction.read (s : String) : Sanction :=
  let ws := toks s
  let rs := scanRanges ws.length none ws
  { ranges := rs,
    fine := if rs.isEmpty then (if ws.head? == some "multa" then .only else .none) else fineAfter ws none }

/-! ## What follows from the range -/

def year : Nat := 360

/-- The most and the least of a penalty: over its ranges (the most of the highest, the least of the lowest). -/
def Sanction.hi (s : Sanction) : Nat := s.ranges.foldl (fun m r => max m r.hi) 0
def Sanction.lo (s : Sanction) : Nat :=
  match s.ranges with
  | [] => 0
  | r :: rs => rs.foldl (fun m x => min m x.lo) r.lo

/-- CP art. 109, the six bands, as its incisos word them ("se o máximo da pena é superior a doze", "superior a oito
anos e não excede a doze", ..., "igual a um ano ou, sendo superior, não excede a dois", "inferior a 1 (um) ano"). -/
def band1 (m : Nat) : Prop := m > 12 * year
def band2 (m : Nat) : Prop := m > 8 * year ∧ m ≤ 12 * year
def band3 (m : Nat) : Prop := m > 4 * year ∧ m ≤ 8 * year
def band4 (m : Nat) : Prop := m > 2 * year ∧ m ≤ 4 * year
def band5 (m : Nat) : Prop := m = year ∨ (m > year ∧ m ≤ 2 * year)
def band6 (m : Nat) : Prop := m < year

/-- CP art. 109: prescription before final judgment, in years, by the maximum of the penalty. -/
def prescricao (m : Nat) : Nat :=
  if m > 12 * year then 20 else if m > 8 * year then 16 else if m > 4 * year then 12
  else if m > 2 * year then 8 else if m ≥ year then 4 else 3

/-- Art. 109's six bands leave no maximum out and never overlap: every maximum falls in exactly one. -/
theorem art109_partition (m : Nat) :
    (band1 m ∨ band2 m ∨ band3 m ∨ band4 m ∨ band5 m ∨ band6 m) ∧
    ¬(band1 m ∧ band2 m) ∧ ¬(band2 m ∧ band3 m) ∧ ¬(band3 m ∧ band4 m) ∧ ¬(band4 m ∧ band5 m) ∧
    ¬(band5 m ∧ band6 m) ∧ ¬(band1 m ∧ band6 m) ∧ ¬(band1 m ∧ band5 m) ∧ ¬(band2 m ∧ band6 m) := by
  unfold band1 band2 band3 band4 band5 band6 year
  omega

/-- `prescricao` is the band's period: 20, 16, 12, 8, 4 and 3 years. -/
theorem prescricao_bands (m : Nat) :
    (band1 m → prescricao m = 20) ∧ (band2 m → prescricao m = 16) ∧ (band3 m → prescricao m = 12) ∧
    (band4 m → prescricao m = 8) ∧ (band5 m → prescricao m = 4) ∧ (band6 m → prescricao m = 3) := by
  unfold band1 band2 band3 band4 band5 band6 prescricao year
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> intro h <;> split <;> (try split) <;> (try split) <;> (try split) <;> (try split) <;> omega

/-- A longer maximum never prescribes sooner. -/
theorem prescricao_mono {m n : Nat} (h : m ≤ n) : prescricao m ≤ prescricao n := by
  unfold prescricao year
  split <;> split <;> (try split) <;> (try split) <;> (try split) <;> (try split) <;> (try split) <;> (try split) <;>
    (try split) <;> (try split) <;> omega

/-- Lei nº 9.099/1995, art. 61: lower offensive potential, a maximum not above two years. -/
def menorPotencial (s : Sanction) : Bool := s.hi ≤ 2 * year

/-- Lei nº 9.099/1995, art. 89: the process may be suspended when the minimum is not above one year. -/
def suspensaoProcesso (s : Sanction) : Bool := s.lo ≤ year

/-- CPP art. 28-A: a non-prosecution agreement may be offered when the minimum is below four years (and the other
conditions hold, which the range does not show). -/
def anppPena (s : Sanction) : Bool := s.lo < 4 * year

/-- CPP art. 313, I: preventive detention for intentional crimes with a maximum above four years. -/
def preventivaPena (s : Sanction) : Bool := s.hi > 4 * year

end BrPenal
