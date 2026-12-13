import BrCross.Basic

/-!
# The codes' citations of the Constitution

Every place the words of the Civil Code or the criminal laws cite the Constitution (found by searching every unit's
words for "Constituição"; the Civil Code cites it nowhere), with the units it names. The kernel proves each citation is
printed where it says and every unit it names exists in the Constitution and is in force.
-/

namespace BrCross

structure XRef where
  site : Src × String × String
  words : String
  targets : List (String × String)
  deriving Repr

def XRef.ok (r : XRef) : Bool :=
  printedIn r.site.1 r.site.2.1 r.site.2.2 r.words && r.targets.all (fun t => inForceAt .const t.1 t.2)

def constCitations : List XRef :=
  [⟨(.penal, "CP:121", "p2/VII/a"), "arts. 142 e 144 da Constituição Federal", [("CF:142", ""), ("CF:144", "")]⟩,
   ⟨(.penal, "CP:121", "p2/VII/b"), "arts. 131 e 132 da Constituição Federal", [("CF:131", ""), ("CF:132", "")]⟩,
   ⟨(.penal, "CP:129", "p12/I/a"), "arts. 142 e 144 da Constituição Federal", [("CF:142", ""), ("CF:144", "")]⟩,
   ⟨(.penal, "CP:129", "p12/I/b"), "arts. 131 e 132 da Constituição Federal", [("CF:131", ""), ("CF:132", "")]⟩,
   ⟨(.penal, "L8137:12", "IV"), "inciso VI do caput do art. 150 da Constituição Federal", [("CF:150", "VI")]⟩]

/-- Every citation of the Constitution in the codes lands on units in force. -/
theorem constCitations_ok : constCitations.all XRef.ok = true := by decide +kernel

end BrCross
