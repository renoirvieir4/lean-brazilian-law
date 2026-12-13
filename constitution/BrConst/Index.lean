import BrConst.Corpus
import BrConst.Refs
import BrConst.Faults
import BrConst.Rules
import BrConst.Quantities
import BrConst.Figures

/-!
# Index and search, in Lean

Everything the project holds about one article, looked up by its label, and a search over the words of the whole
corpus that ignores case and accents ("precatorio", "imposto sobre bens e servicos"). Use with `#eval`, after
`lake build BrConst`:

```lean
import BrConst
open BrConst.Index
#eval search "precatorio"                 -- (article, unit, words) of every unit that says it
#eval searchIn "EC103" "aposentadoria"    -- within one instrument
#eval show! "CF:5"                        -- the article: heading, units, status and notes
#eval figuresOf "ADCT:60"                 -- its figures in digits and words, each checked by the kernel
#eval citedBy "CF:100"                    -- the units that cite art. 100
#eval rulesOf "CF:14"                     -- its typed rules
#eval faultsOf "CF:29"                    -- its faults, with evidence and origin
```

The functions read the same data the kernel checks (`corpus`, `refs`, `faults`, `Rules.allItems`, `figures`); they
are for reading and are evaluated, not proved.
-/

namespace BrConst.Index

open BrConst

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

/-- The article with this label ("CF:5", "ADCT:107-A", "EC103:20"). -/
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

/-- Search within one instrument ("CF", "ADCT", "EC103", ...). -/
def searchIn (ins q : String) : List (String × String × String) :=
  (search q).filter fun (l, _, _) => ((art? l).map (·.ins == ins)).getD false

/-- Search within the units of one heading: those whose article's context mentions `heading` (e.g. "PODER
JUDICIÁRIO"). -/
def searchUnder (heading q : String) : List (String × String × String) :=
  let h := foldStr heading
  (search q).filter fun (l, _, _) => ((art? l).map (fun a => a.ctx.any (fun c => occurs h (foldStr c)))).getD false

/-- The article as one record: heading, status, and every unit with its marginal heading, status and notes. -/
def show! (label : String) : String :=
  match art? label with
  | none => label ++ ": no such article (write it as \"CF:5\", \"ADCT:107-A\")"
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

/-- Every rule of a kind, across the corpus: (article, unit, what). `rulesOfKind .allocation` lists every allocation of public money. -/
def rulesOfKind (k : NKind) : List (String × String × String) :=
  Rules.allItems.flatMap fun it =>
    it.rules.filterMap (fun n => if n.kind == k then some (it.loc.label, it.loc.path, n.what) else none)

/-- The faults found in the article: (unit, kind, words, origin). -/
def faultsOf (label : String) : List (String × String × String × String) :=
  faults.filterMap fun f =>
    if f.site.label == label then some (f.site.path, reprStr f.kind, f.words, reprStr f.origin) else none

/-- The figures printed in digits and words in the article, each checked by the kernel: (unit, digits, words). -/
def figuresOf (label : String) : List (String × String × String) :=
  figures.filterMap fun f => if f.1.label == label then some (f.1.path, f.2.1, f.2.2) else none

end BrConst.Index
