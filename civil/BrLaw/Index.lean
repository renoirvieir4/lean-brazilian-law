import BrLaw.Code
import BrLaw.Refs
import BrLaw.Faults
import BrLaw.Rules
import BrLaw.Bill.Data

/-!
# Index and search, in Lean

Everything the project holds about one article, looked up by its label, and a search over the words of the whole
Code that ignores case and accents ("usucapiao" finds "usucapião"). Use with `#eval`, after `lake build BrLaw`:

```lean
import BrLaw
open BrLaw.Index
#eval search "usucapiao"                 -- (article, unit, words) of every unit that says it
#eval show! "1.829"                      -- the article: heading, units, status and notes
#eval citedBy "1.641"                    -- the units that cite art. 1.641
#eval rulesOf "1.829"                    -- its typed rules
#eval faultsOf "1.829"                   -- its faults, with evidence and origin
#eval billOf "1.829"                     -- the wording PL nº 4/2025 (as filed) gives it
```

The functions read the same data the kernel checks (`code`, `refs`, `faults`, `Rules.allItems`, `Bill.Data.instrs`);
they are for reading and are evaluated, not proved.
-/

namespace BrLaw.Index

open BrLaw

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

/-- The article with this label. -/
def art? (label : String) : Option Art := code.find? (·.label == label)

/-- The words of one unit ("" when there is none). -/
def wordsOf (label path : String) : String :=
  ((art? label).bind (fun a => a.units.find? (·.path == path))).map (·.words) |>.getD ""

/-- Every unit of the Code whose words contain `q`, ignoring case and accents: (article, unit, words). -/
def search (q : String) : List (String × String × String) :=
  let p := foldStr q
  code.flatMap fun a => a.units.filterMap fun u =>
    if occurs p (foldStr u.words) then some (a.label, u.path, u.words) else none

/-- Search within the units of one heading: those whose article's context mentions `heading` (e.g. "LIVRO V"). -/
def searchIn (heading q : String) : List (String × String × String) :=
  let h := foldStr heading
  (search q).filter fun (l, _, _) => ((art? l).map (fun a => a.ctx.any (fun c => occurs h (foldStr c)))).getD false

/-- The article as one record: heading, status, and every unit with its status and notes. -/
def show! (label : String) : String :=
  match art? label with
  | none => "Art. " ++ label ++ ": no such article"
  | some a =>
    let head := " › ".intercalate a.ctx
    let units := a.units.map fun u =>
      (if u.path.isEmpty then "Art. " ++ a.label else u.path) ++ " [" ++ (reprStr u.status) ++ "] " ++ u.words ++
        (if u.notes.isEmpty then "" else "  (" ++ "; ".intercalate u.notes ++ ")")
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

/-- Every rule of a kind, across the Code: (article, unit, what). -/
def rulesOfKind (k : NKind) : List (String × String × String) :=
  Rules.allItems.flatMap fun it =>
    it.rules.filterMap (fun n => if n.kind == k then some (it.loc.label, it.loc.path, n.what) else none)

/-- The faults found in the article: (unit, kind, words, origin). -/
def faultsOf (label : String) : List (String × String × String × String) :=
  faults.filterMap fun f =>
    if f.site.label == label then some (f.site.path, reprStr f.kind, f.words, reprStr f.origin) else none

/-- The wording PL nº 4/2025 (as filed) gives the article: (unit, "keep" / "revoked" / the new words). -/
def billOf (label : String) : List (String × String) :=
  match Bill.Data.instrs.find? (·.label == label) with
  | none => []
  | some i => i.units.map fun bu => (bu.path, match bu.body with
      | .keep => "keep"
      | .revoked _ => "revoked"
      | .text _ w => w)

end BrLaw.Index
