import BrConst.Corpus
import BrConst.Kernel.Quantity

/-!
# The Constitution's logic, where the words can be modelled exactly

Short models of provisions whose words set a condition or a figure precisely enough to reason about. Each model is
tied to the official words: the kernel checks every phrase it reads occurs in its unit and reads the figures from the
words itself, so the model cannot drift from the text it models. (The bracket tables of arts. 29 and 29-A are in
`BrConst/Quantities.lean`: `cf29_councillors_boundaries`, `cf29A_spending_boundaries`.)

* **Art. 14, § 8º** (the eligibility of a soldier): "O militar alistável é elegível, atendidas as seguintes condições:
  I - se contar menos de dez anos de serviço, deverá afastar-se da atividade; II - se contar mais de dez anos de
  serviço, será agregado ...". The two incisos are the conditions the caput makes eligibility depend on; a soldier with
  exactly ten years of service meets neither, so the text gives him no rule. Courts read "mais de dez anos" as "dez
  anos ou mais"; the text does not say so. Original text of 1988.
-/

namespace BrConst.Logic

open BrConst

/-! ## Art. 14, § 8º -/

def art14p8_I : Fig := ⟨"CF:14", "p8/I", "se contar menos de dez anos de serviço"⟩
def art14p8_II : Fig := ⟨"CF:14", "p8/II", "se contar mais de dez anos de serviço"⟩

/-- The word before "anos". -/
def beforeAnos : List String → Option String
  | w :: "anos" :: _ => some w
  | _ :: ws => beforeAnos ws
  | [] => none

/-- The number of years each inciso names, read by the kernel from its words. -/
def years (f : Fig) : Nat := ((beforeAnos (splitOn f.words ' ')).bind ptValue).getD 0

theorem art14p8_words : art14p8_I.printed corpus && art14p8_II.printed corpus = true := by decide +kernel
theorem art14p8_years : years art14p8_I = 10 ∧ years art14p8_II = 10 := by decide +kernel

/-- Inciso I covers fewer years than it names; inciso II more. -/
def coveredI (n : Nat) : Bool := n < years art14p8_I
def coveredII (n : Nat) : Bool := n > years art14p8_II

/-- A soldier with exactly the number of years both incisos name is covered by neither. -/
theorem art14p8_gap : coveredI (years art14p8_I) = false ∧ coveredII (years art14p8_I) = false := by decide +kernel

/-- It is the only number of years left out. -/
theorem art14p8_only_gap (n : Nat) : (coveredI n || coveredII n) = false ↔ n = 10 := by
  have h1 : years art14p8_I = 10 := by decide +kernel
  have h2 : years art14p8_II = 10 := by decide +kernel
  simp only [coveredI, coveredII, h1, h2, Bool.or_eq_false_iff, decide_eq_false_iff_not]
  omega

end BrConst.Logic
