namespace BrCross

/-- Which corpus a unit is in. -/
inductive Src where
  | cc | penal | const
  deriving Repr, DecidableEq, Inhabited

end BrCross
