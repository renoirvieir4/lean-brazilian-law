import BrLaw.Logic.Basic

/-!
# Capacity by age (arts. 3, 4, 5) and the age of sixteen across the Code

The Code sorts persons by age into three classes: absolutely incapable (art. 3, as rewritten by Lei 13.146/2015),
relatively incapable (art. 4, I) and capable (art. 5). Age is counted in completed years, as the Code itself says
("dezoito anos completos", art. 5; "dezesseis anos completos", art. 5, parágrafo único, I).

Proved here:
* the three classes cover every age, and no age is in two of them (`capacity_partition`);
* read strictly, "maiores de dezesseis" (more than sixteen completed years) would leave a person of sixteen in no
  class (`strict_reading_gap`); the Code's own counting in completed years, under which "maior de dezesseis" is a
  person who has completed sixteen, closes it. This is the reading doctrine and practice use; the theorem shows the
  words need it.
* the age of sixteen is one figure across the Code: arts. 3, 4 I, 5 p.u. I, 1.517, 1.552 and 1.560 § 1 all name it,
  in digits or words, and the kernel reads each as 16 (`sixteen_everywhere`).
-/

namespace BrLaw.Logic.Capacity

open BrLaw BrLaw.Logic

/-- Art. 3: "São absolutamente incapazes ... os menores de 16 (dezesseis) anos." -/
def absIncapable (age : Nat) : Prop := age < 16
/-- Art. 4, I: relatively incapable are "os maiores de dezesseis e menores de dezoito anos" (in completed years:
sixteen completed, eighteen not). -/
def relIncapable (age : Nat) : Prop := 16 ≤ age ∧ age < 18
/-- Art. 5: "A menoridade cessa aos dezoito anos completos". -/
def capable (age : Nat) : Prop := 18 ≤ age

theorem quotes :
    (says "3" "" "os menores de 16 (dezesseis) anos" &&
     says "4" "I" "os maiores de dezesseis e menores de dezoito anos" &&
     says "5" "" "A menoridade cessa aos dezoito anos completos" &&
     says "5" "pu/I" "se o menor tiver dezesseis anos completos") = true := by decide +kernel

theorem capacity_partition (age : Nat) :
    (absIncapable age ∨ relIncapable age ∨ capable age) ∧
    ¬(absIncapable age ∧ relIncapable age) ∧ ¬(absIncapable age ∧ capable age) ∧
    ¬(relIncapable age ∧ capable age) := by
  unfold absIncapable relIncapable capable; omega

/-- "maiores de dezesseis" read as strictly more than sixteen completed years. -/
def relIncapableStrict (age : Nat) : Prop := 16 < age ∧ age < 18

theorem strict_reading_gap : ¬(absIncapable 16 ∨ relIncapableStrict 16 ∨ capable 16) := by
  unfold absIncapable relIncapableStrict capable; omega

/-- Emancipation by the parents' grant (art. 5, p.u., I) needs sixteen completed years, so it reaches exactly the
relatively incapable minors, never the absolutely incapable. -/
def emancipableByGrant (age : Nat) : Prop := 16 ≤ age ∧ age < 18

theorem emancipation_fits (age : Nat) : emancipableByGrant age ↔ relIncapable age := Iff.rfl

theorem emancipation_not_absolute (age : Nat) (h : absIncapable age) : ¬ emancipableByGrant age := by
  unfold absIncapable at h; unfold emancipableByGrant; omega

/-- Where the Code names the age of sixteen, and the words or digits it names it with. -/
def sixteen : List (String × String × String × String) :=
  [("3", "", "menores de 16 (dezesseis) anos", "dezesseis"),
   ("4", "I", "os maiores de dezesseis e menores de dezoito anos", "dezesseis"),
   ("5", "pu/I", "se o menor tiver dezesseis anos completos", "dezesseis"),
   ("1.517", "", "O homem e a mulher com dezesseis anos podem casar", "dezesseis"),
   ("1.552", "", "A anulação do casamento dos menores de dezesseis anos", "dezesseis"),
   ("1.560", "p1", "o direito de anular o casamento dos menores de dezesseis anos", "dezesseis")]

theorem sixteen_everywhere :
    sixteen.all (fun (l, p, q, w) => says l p q && quoted w q && ptValue w == some 16 && inForceAt l p) = true := by
  decide +kernel

end BrLaw.Logic.Capacity
