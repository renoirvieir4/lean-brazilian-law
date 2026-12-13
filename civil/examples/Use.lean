-- Examples: run with `lake env lean civil/examples/Use.lean` after `lake build BrLaw`.
import BrLaw
open BrLaw

-- the words of a unit
#eval Logic.wordsAt "1.829" "I"
-- every unit of an article, with its status
#eval ((code.find? (·.label == "1.641")).map (·.units.map (fun u => (u.path, repr u.status, u.words)))).getD []
-- the failing references, as the kernel proved them
#eval badRefs code refs
-- the faults of one kind
#eval (faults.filter (·.kind == .staleName)).map (fun f => (f.site.label, f.site.path, f.words))
-- the rules a unit states
#eval (Rules.B10.items.filter (fun it => it.loc.label == "1.829" && it.loc.path == "I")).flatMap (fun it => it.rules.map (fun n => (repr n.kind, n.what)))
