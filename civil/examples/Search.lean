-- Search examples: run with `lake env lean civil/examples/Search.lean` after `lake build BrLaw`.
import BrLaw
open BrLaw BrLaw.Index

#eval (search "usucapiao").length               -- units that say "usucapião", ignoring case and accents
#eval (search "separação judicial").map (fun (l, p, _) => (l, p))
#eval searchIn "LIVRO V" "companheiro" |>.map (fun (l, p, _) => (l, p))
#eval show! "1.829"
#eval citedBy "1.641"
#eval cites "1.829"
#eval rulesOf "1.641"
#eval (rulesOfKind .prohibition).length
#eval faultsOf "1.829"
#eval billOf "1.641"
