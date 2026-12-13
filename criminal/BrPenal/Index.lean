import BrPenal.Corpus
import BrPenal.Refs
import BrPenal.Faults
import BrPenal.Rules
import BrPenal.Penalties

/-!
# Index and search, in Lean

Everything the project holds about one article, looked up by its label, and a search over the words of the whole
corpus that ignores case and accents ("lavagem de dinheiro", "instituicao financeira"). Use with `#eval`, after
`lake build BrPenal`:

```lean
import BrPenal
open BrPenal.Index
#eval search "instituicao financeira"     -- (article, unit, words) of every unit that says it
#eval searchIn "L9613" "ocultar"          -- within one instrument
#eval show! "L9613:1"                     -- the article: heading, units, status and notes
#eval penaltyOf "L7492:4"                 -- each penalty: range, fine, prescription and thresholds
#eval citedBy "CP:44"                     -- the units that cite art. 44 of the Criminal Code
#eval rulesOf "L9613:1"                   -- its typed rules
#eval faultsOf "L8137:9"                  -- its faults, with evidence and origin
```

The functions read the same data the kernel checks (`corpus`, `refs`, `faults`, `Rules.allItems`, `penalties`); they
are for reading and are evaluated, not proved.
-/

namespace BrPenal.Index

open BrPenal

/-- Lower case, accents removed: the Portuguese letters, so a search ignores both. -/
def fold (c : Char) : Char :=
  match c with
  | 'á' | 'à' | 'â' | 'ã' | 'ä' | 'Á' | 'À' | 'Â' | 'Ã' | 'Ä' => 'a'
  | 'é' | 'ê' | 'è' | 'É' | 'Ê' | 'È' => 'e'
  | 'í' | 'î' | 'ì' | 'Í' | 'Î' | 'Ì' => 'i'
  | 'ó' | 'ô' | 'õ' | 'ò' | 'ö' | 'Ó' | 'Ô' | 'Õ' | 'Ò' | 'Ö' => 'o'
  | 'ú' | 'û' | 'ù' | 'ü' | 'Ú' | 'Û' | 'Ù' | 'Ü' => 'u'
  | 'ç' | 'Ç' => 'c'
  | c => c.toLower

def foldStr (s : String) : List Char := s.data.map fold

/-- The article with this label ("CP:121", "L9613:1"). -/
def art? (label : String) : Option Art := corpus.find? (·.label == label)

/-- The words of one unit ("" when there is none). -/
def wordsOf (label path : String) : String :=
  ((art? label).bind (fun a => a.units.find? (·.path == path))).map (·.words) |>.getD ""

/-- Every unit of the corpus whose words or marginal heading contain `q`, ignoring case and accents:
(article, unit, words). -/
def search (q : String) : List (String × String × String) :=
  let p := foldStr q
  corpus.flatMap fun a => a.units.filterMap fun u =>
    if occurs p (foldStr u.words) || occurs p (foldStr u.rubric) then some (a.label, u.path, u.words) else none

/-- Search within one instrument ("CP", "L7492", "L9613", "L8137", ...). -/
def searchIn (ins q : String) : List (String × String × String) :=
  (search q).filter fun (l, _, _) => ((art? l).map (·.ins == ins)).getD false

/-- Search within the units of one heading: those whose article's context mentions `heading` (e.g. "ADMINISTRAÇÃO
PÚBLICA"). -/
def searchUnder (heading q : String) : List (String × String × String) :=
  let h := foldStr heading
  (search q).filter fun (l, _, _) => ((art? l).map (fun a => a.ctx.any (fun c => occurs h (foldStr c)))).getD false

/-- The article as one record: heading, status, and every unit with its marginal heading, status and notes. -/
def show! (label : String) : String :=
  match art? label with
  | none => label ++ ": no such article (write it as \"CP:121\", \"L9613:1\")"
  | some a =>
    let head := " › ".intercalate a.ctx
    let units := a.units.map fun u =>
      (if u.rubric.isEmpty then "" else "[" ++ u.rubric ++ "] ") ++
      (if u.path.isEmpty then "Art. " ++ a.short else u.path) ++ " (" ++ (reprStr u.status) ++ ") " ++ u.words ++
        (if u.notes.isEmpty then "" else "  {" ++ "; ".intercalate u.notes ++ "}")
    head ++ "\n" ++ "\n".intercalate units

/-- The units that cite this article: (citing article, unit, the citation's words). -/
def citedBy (label : String) : List (String × String × String) :=
  refs.filterMap fun r => if r.dst.label == label then some (r.site.label, r.site.path, r.words) else none

/-- What this article cites: (cited article, unit, the citation's words). -/
def cites (label : String) : List (String × String × String) :=
  refs.filterMap fun r => if r.site.label == label then some (r.dst.label, r.dst.path, r.words) else none

/-- The typed rules of the article's units: (unit, kind, what). -/
def rulesOf (label : String) : List (String × String × String) :=
  Rules.allItems.flatMap fun it =>
    if it.loc.label == label then it.rules.map (fun n => (it.loc.path, reprStr n.kind, n.what)) else []

/-- Every rule of a kind, across the corpus: (article, unit, what). `rulesOfKind .crime` lists every crime. -/
def rulesOfKind (k : NKind) : List (String × String × String) :=
  Rules.allItems.flatMap fun it =>
    it.rules.filterMap (fun n => if n.kind == k then some (it.loc.label, it.loc.path, n.what) else none)

/-- The faults found in the article: (unit, kind, words, origin). -/
def faultsOf (label : String) : List (String × String × String × String) :=
  faults.filterMap fun f =>
    if f.site.label == label then some (f.site.path, reprStr f.kind, f.words, reprStr f.origin) else none

/-- A duration in days, as years, months or days. -/
def showDays (d : Nat) : String :=
  if d % 360 == 0 then toString (d / 360) ++ "a" else if d % 30 == 0 then toString (d / 30) ++ "m" else toString d ++ "d"

/-- The article's penalties: (unit, ranges, fine, prescription in years, lower offensive potential, suspension of the
process, minimum below four years for a non-prosecution agreement, maximum above four years for preventive
detention). -/
def penaltyOf (label : String) :
    List (String × List (String × String × String) × String × Nat × Bool × Bool × Bool × Bool) :=
  penalties.filterMap fun p =>
    if p.1.label == label then
      some (p.1.path, p.2.ranges.map (fun r => (reprStr r.custody, showDays r.lo, showDays r.hi)), reprStr p.2.fine,
        prescricao p.2.hi, menorPotencial p.2, suspensaoProcesso p.2, anppPena p.2, preventivaPena p.2)
    else none

end BrPenal.Index
