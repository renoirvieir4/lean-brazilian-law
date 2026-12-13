import BrLaw.Logic.Basic

/-!
# Prescription periods (arts. 205 and 206)

Art. 205 sets the general period, ten years, "quando a lei não lhe haja fixado prazo menor"; art. 206 sets the
special ones, a paragraph per period. Proved here: § n of art. 206 states a period of n years (its words read as the
number n), and every special period is shorter than the general one, as art. 205 requires of a special period.
-/

namespace BrLaw.Logic.Prescription

open BrLaw BrLaw.Logic

/-- Art. 206, § n: the paragraph, its opening words, and the number word in them. -/
def special : List (String × String × String × Nat) :=
  [("p1", "Em um ano", "um", 1), ("p2", "Em dois anos", "dois", 2), ("p3", "Em três anos", "três", 3),
   ("p4", "Em quatro anos", "quatro", 4), ("p5", "Em cinco anos", "cinco", 5)]

theorem general_period :
    (says "205" "" "A prescrição ocorre em dez anos, quando a lei não lhe haja fixado prazo menor." &&
     ptValue "dez" == some 10) = true := by decide +kernel

theorem paragraph_n_is_n_years :
    special.all (fun (p, q, w, n) => says "206" p q && quoted w q && ptValue w == some n &&
      parNum p == some n && inForceAt "206" p) = true := by decide +kernel

theorem special_shorter : special.all (fun (_, _, _, n) => decide (n < 10)) = true := by decide

end BrLaw.Logic.Prescription
