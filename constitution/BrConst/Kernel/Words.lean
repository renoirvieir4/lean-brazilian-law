import BrConst.Kernel.Basic

/-!
# Words: what the printed text shows

The kernel reads the Code's words as characters (`String.data`). These functions are what it reads them with:
whether some words occur in others, the value of a Roman numeral, the value of a number written in Portuguese words
("cento e oitenta", "dezesseis", "um terço"), and the order of dates.
-/

namespace BrConst

/-- `p` begins `l`. -/
def leads : List Char → List Char → Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: as, b :: bs => a == b && leads as bs

/-- `p` occurs in `l`. -/
def occurs (p : List Char) : List Char → Bool
  | [] => p.isEmpty
  | c :: cs => leads p (c :: cs) || occurs p cs

/-- The words `q` occur, word for word, in the words `w`. -/
def quoted (q w : String) : Bool := occurs q.data w.data

/-- Split characters on a separator, by structural recursion (the kernel unfolds it, which it does not do for
`String.splitOn`). -/
def splitChars (sep : Char) : List Char → List (List Char)
  | [] => [[]]
  | c :: cs =>
    match splitChars sep cs with
    | [] => [[c]]
    | w :: ws => if c == sep then [] :: w :: ws else (c :: w) :: ws

/-- Split a string on a separator character. -/
def splitOn (s : String) (sep : Char) : List String := (splitChars sep s.data).map String.mk

/-! ## Roman numerals (incisos) -/

def romanDigit : Char → Option Nat
  | 'I' => some 1 | 'V' => some 5 | 'X' => some 10 | 'L' => some 50 | 'C' => some 100 | _ => none

/-- The value of a Roman numeral, read right to left (a smaller digit before a larger one subtracts). -/
def romanAux : List Char → Nat → Nat → Option Nat
  | [], _, acc => some acc
  | c :: cs, prev, acc =>
    match romanDigit c with
    | some v => if v < prev then (if v ≤ acc then romanAux cs prev (acc - v) else none) else romanAux cs v (acc + v)
    | none => none

def roman (s : String) : Option Nat := if s.data.isEmpty then none else romanAux s.data.reverse 0 0

/-- The Roman numeral for `n` (1 to 399), in the standard form. -/
def toRoman (n : Nat) : String :=
  let h := ["", "C", "CC", "CCC"]
  let t := ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
  let u := ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
  (h.getD (n / 100) "") ++ (t.getD (n / 10 % 10) "") ++ (u.getD (n % 10) "")

/-- A numeral is in standard form: it is the Roman numeral of its own value. -/
def romanStandard (s : String) : Bool :=
  match roman s with
  | some n => n < 400 && toRoman n == s
  | none => false

/-! ## Numbers in Portuguese words

The Code writes figures in digits and words ("16 (dezesseis) anos", "2% (dois por cento)"); `ptValue` reads the
words. It knows the cardinals up to the hundreds of thousands, both genders ("um", "uma", "dois", "duas"), the
spellings the Code's era uses ("cinqüenta", "catorze"/"quatorze"), and "e" between parts. -/

def ptUnit : String → Option Nat
  | "zero" => some 0
  | "um" | "uma" => some 1 | "dois" | "duas" => some 2 | "três" => some 3 | "quatro" => some 4
  | "cinco" => some 5 | "seis" => some 6 | "sete" => some 7 | "oito" => some 8 | "nove" => some 9
  | "dez" => some 10 | "onze" => some 11 | "doze" => some 12 | "treze" => some 13
  | "quatorze" | "catorze" => some 14 | "quinze" => some 15 | "dezesseis" => some 16
  | "dezessete" => some 17 | "dezoito" => some 18 | "dezenove" => some 19
  | "vinte" => some 20 | "trinta" => some 30 | "quarenta" => some 40
  | "cinquenta" | "cinqüenta" => some 50 | "sessenta" => some 60 | "setenta" => some 70
  | "oitenta" => some 80 | "noventa" => some 90
  | "cem" | "cento" => some 100 | "duzentos" | "duzentas" => some 200
  | "trezentos" | "trezentas" => some 300 | "quatrocentos" | "quatrocentas" => some 400
  | "quinhentos" | "quinhentas" => some 500 | "seiscentos" | "seiscentas" => some 600
  | "setecentos" | "setecentas" => some 700 | "oitocentos" | "oitocentas" => some 800
  | "novecentos" | "novecentas" => some 900
  | _ => none

/-- Words of a figure, split on spaces; "e" joins parts and adds nothing; a comma between groups ("um mil,
quinhentos") is dropped. -/
def ptWordsAux : List String → Nat → Nat → Option Nat
  | [], acc, cur => some (acc + cur)
  | "e" :: ws, acc, cur => ptWordsAux ws acc cur
  | "mil" :: ws, acc, cur => ptWordsAux ws (acc + (if cur == 0 then 1 else cur) * 1000) 0
  | "milhão" :: ws, acc, cur | "milhões" :: ws, acc, cur =>
    ptWordsAux ws (acc + (if cur == 0 then 1 else cur) * 1000000) 0
  | "bilhão" :: ws, acc, cur | "bilhões" :: ws, acc, cur =>
    ptWordsAux ws (acc + (if cur == 0 then 1 else cur) * 1000000000) 0
  | w :: ws, acc, cur =>
    match ptUnit w with
    | some v => ptWordsAux ws acc (cur + v)
    | none => none

/-- A word with the comma after it removed ("mil," ↦ "mil"). -/
def dropComma (w : String) : String := String.mk (w.data.filter (· != ','))

/-- The words of a figure, split on spaces, commas dropped. -/
def figWords (s : String) : List String :=
  ((splitOn s ' ').map dropComma).filter (fun w => !w.data.isEmpty)

/-- The value of a number written in Portuguese words, or `none` if a word is not a number word. -/
def ptValue (s : String) : Option Nat :=
  ptWordsAux (figWords s) 0 0

/-- The figure's digits (with the thousands point, "1.000") read as a number. -/
def digitsValue (s : String) : Option Nat :=
  let ds := s.data.filter (· != '.')
  if ds.isEmpty || !ds.all Char.isDigit then none
  else some (ds.foldl (fun n c => 10 * n + (c.toNat - '0'.toNat)) 0)

/-- The denominator a fraction word names: "terço" 3, "quinto" 5, in either number. -/
def ptDenominator : String → Option Nat
  | "meio" | "meia" => some 2 | "terço" | "terços" => some 3 | "quarto" | "quartos" => some 4
  | "quinto" | "quintos" => some 5 | "sexto" | "sextos" => some 6 | "sétimo" | "sétimos" => some 7
  | "oitavo" | "oitavos" => some 8 | "nono" | "nonos" => some 9 | "décimo" | "décimos" => some 10
  | _ => none

/-- Drop a unit word the figure's words end with ("por cento", "reais", "de reais"), and the matching mark of its
digits ("%", ",00"). -/
def stripUnit (ws : List String) : List String :=
  match ws.reverse with
  | "cento" :: "por" :: r => r.reverse
  | "reais" :: "de" :: r | "real" :: "de" :: r => r.reverse
  | "reais" :: r | "real" :: r => r.reverse
  | _ => ws

def stripDigitsUnit (cs : List Char) : List Char :=
  match cs.reverse with
  | '%' :: r => r.reverse
  | '0' :: '0' :: ',' :: r => r.reverse
  | _ => cs

/-- Digits with a decimal comma ("21,5", "6,25", "0,75") in thousandths: 21500, 6250, 750. -/
def decDigits (cs : List Char) : Option Nat :=
  match splitChars ',' (cs.filter (· != '.')) with
  | [i] => (digitsValue (String.mk i)).map (· * 1000)
  | [i, f] =>
    if f.isEmpty || f.length > 3 then none else
    match digitsValue (String.mk i), digitsValue (String.mk (f ++ List.replicate (3 - f.length) '0')) with
    | some a, some b => some (a * 1000 + b)
    | _, _ => none
  | _ => none

/-- How many thousandths one unit of a decimal word is: "décimos" 100, "centésimos" 10, "milésimos" 1. -/
def decScale : String → Option Nat
  | "décimo" | "décimos" => some 100 | "centésimo" | "centésimos" => some 10 | "milésimo" | "milésimos" => some 1
  | _ => none

/-- The words before and after "inteiro(s)": "vinte e um inteiros e cinco" ↦ (["vinte","e","um"], ["cinco"]). -/
def splitInteiros : List String → List String → Option (List String × List String)
  | [], _ => none
  | w :: ws, acc =>
    if w == "inteiro" || w == "inteiros" then
      some (acc.reverse, match ws with | "e" :: r => r | r => r)
    else splitInteiros ws (w :: acc)

/-- A decimal in words, in thousandths: "vinte e um inteiros e cinco décimos" 21500, "setenta e cinco centésimos" 750,
"um e meio" 1500, "doze" 12000. -/
def decWords (ws : List String) : Option Nat :=
  match ws.reverse with
  | "meio" :: "e" :: r | "meia" :: "e" :: r => (ptWordsAux r.reverse 0 0).map (fun a => a * 1000 + 500)
  | last :: r =>
    match decScale last with
    | some sc =>
      (match splitInteiros r.reverse [] with
       | some (ip, fp) => (match ptWordsAux ip 0 0, ptWordsAux fp 0 0 with
                           | some a, some b => some (a * 1000 + b * sc)
                           | _, _ => none)
       | none => (ptWordsAux r.reverse 0 0).map (· * sc))
    | none =>
      if last == "inteiro" || last == "inteiros" then (ptWordsAux r.reverse 0 0).map (· * 1000)
      else (ptWordsAux ws 0 0).map (· * 1000)
  | [] => none

/-- A fraction in "avos" ("um doze avos" for 1/12): some split of the words reads as the numerator, then the
denominator. -/
def avosAgree (n d : Nat) : List String → List String → Bool
  | _, [] => false
  | pre, w :: post =>
    (ptWordsAux (pre ++ [w]) 0 0 == some n && ptWordsAux post 0 0 == some d) || avosAgree n d (pre ++ [w]) post

/-- Money in reais and centavos ("R$ 2.000,01 (dois mil reais e um centavo)"), in centavos. -/
def moneyWords (ws : List String) : Option Nat :=
  let rec go : List String → List String → Option Nat
    | [], _ => none
    | w :: rest, acc =>
      if w == "reais" || w == "real" then
        match ptWordsAux acc.reverse 0 0 with
        | some r =>
          (match rest with
           | [] => some (r * 100)
           | "e" :: cs => (match cs.reverse with
                           | "centavos" :: c | "centavo" :: c => (ptWordsAux c.reverse 0 0).map (fun x => r * 100 + x)
                           | _ => none)
           | _ => none)
        | none => none
      else go rest (w :: acc)
  go ws []

def moneyDigits (cs : List Char) : Option Nat :=
  match splitChars ',' (cs.filter (· != '.')) with
  | [i, f] => if f.length == 2 then (match digitsValue (String.mk i), digitsValue (String.mk f) with
                                     | some a, some b => some (a * 100 + b)
                                     | _, _ => none) else none
  | _ => none

/-- A figure printed as digits and words agrees with itself: "16 (dezesseis)", "2% (dois por cento)",
"21,5% (vinte e um inteiros e cinco décimos por cento)", "R$ 200,00 (duzentos reais)", "2/3 (dois terços)",
"1/12 (um doze avos)", "R$ 46,54 (quarenta e seis reais e cinquenta e quatro centavos)". -/
def figureAgrees (digits words : String) : Bool :=
  let raw := figWords words
  let ws := stripUnit raw
  let ds0 := (digits.data.filter (fun c => c != 'R' && c != '$' && c != ' '))
  let ds := stripDigitsUnit ds0
  match splitChars '/' ds with
  | [n, d] =>
    (match digitsValue (String.mk n), digitsValue (String.mk d) with
     | some a, some b =>
       (match ws.reverse with
        | "avos" :: r => avosAgree a b [] r.reverse
        | den :: num => ptWordsAux num.reverse 0 0 == some a && ptDenominator den == some b
        | [] => false)
     | _, _ => false)
  | _ =>
    if raw.contains "centavo" || raw.contains "centavos" then moneyDigits ds0 == moneyWords raw && (moneyDigits ds0).isSome
    else match decDigits ds, decWords ws with
      | some a, some b => a == b
      | _, _ => false

/-! ## Dates -/

/-- A date, compared as (year, month, day). -/
structure Date where
  y : Nat
  m : Nat
  d : Nat
  deriving DecidableEq, Repr, Inhabited

def Date.before (a b : Date) : Bool :=
  a.y < b.y || (a.y == b.y && (a.m < b.m || (a.m == b.m && a.d < b.d)))

def ptMonth : String → Option Nat
  | "janeiro" => some 1 | "fevereiro" => some 2 | "março" => some 3 | "abril" => some 4
  | "maio" => some 5 | "junho" => some 6 | "julho" => some 7 | "agosto" => some 8
  | "setembro" => some 9 | "outubro" => some 10 | "novembro" => some 11 | "dezembro" => some 12
  | _ => none

end BrConst
