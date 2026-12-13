import BrConst.CaseJson
import BrazilLaw

/-! Export the actual Lean values for the Python agent parity test.
Keep declaration order so that catalog ordinals are checked, too. -/

open Lean

namespace BrConst
deriving instance ToJson for Status, NKind
end BrConst
namespace BrLaw
deriving instance ToJson for Status, NKind
end BrLaw
namespace BrPenal
deriving instance ToJson for Status, NKind
end BrPenal

private def emit (row : Array Json) : IO Unit :=
  IO.println (Json.arr row).compress

private def unitRow (label path words printed : String) (status : Json)
    (notes : List String) (rubric : String) : IO Unit :=
  emit #[toJson "unit", toJson label, toJson path, toJson words,
    toJson printed, status, toJson notes, toJson rubric]

private def normRow (label path : String) (kind : Json) (who what : String)
    (cond exc : List String) (time amt scope quote : String) (refs : List (String × String)) : IO Unit :=
  emit #[toJson "norm", toJson label, toJson path, kind, toJson who, toJson what, toJson cond,
    toJson exc, toJson time, toJson amt, toJson scope, toJson quote, toJson refs]

private def catalogRow (label path : String) (force : BrConst.Deontic.Force) (quote : String) : IO Unit :=
  emit #[toJson "entry", toJson label, toJson path, toJson force, toJson quote]

def main : IO Unit := do
  for a in BrConst.corpus do
    for u in a.units do
      unitRow a.label u.path u.words u.printed (toJson u.status) u.notes u.rubric
  for a in BrLaw.code do
    for u in a.units do
      unitRow ("CC:" ++ a.label) u.path u.words u.printed (toJson u.status) u.notes ""
  for a in BrPenal.corpus do
    for u in a.units do
      unitRow a.label u.path u.words u.printed (toJson u.status) u.notes u.rubric
  for it in BrConst.Rules.allItems do
    for n in it.rules do
      normRow it.loc.label it.loc.path (toJson n.kind) n.who n.what n.cond n.exc
        n.when n.amt n.scope n.quote (n.refs.map fun l => (l.label, l.path))
  for it in BrLaw.Rules.allItems do
    for n in it.rules do
      normRow ("CC:" ++ it.loc.label) it.loc.path (toJson n.kind) n.who n.what n.cond n.exc
        n.when n.amt n.scope n.quote (n.refs.map fun l => (l.label, l.path))
  for it in BrPenal.Rules.allItems do
    for n in it.rules do
      normRow it.loc.label it.loc.path (toJson n.kind) n.who n.what n.cond n.exc
        n.when n.amt n.scope n.quote (n.refs.map fun l => (l.label, l.path))
  for e in BrConst.Catalog.entries do
    catalogRow e.loc.label e.loc.path e.force e.norm.quote
  for e in BrLaw.Catalog.entries do
    catalogRow ("CC:" ++ e.loc.label) e.loc.path e.force e.norm.quote
  for e in BrPenal.Catalog.entries do
    catalogRow e.loc.label e.loc.path e.force e.norm.quote
