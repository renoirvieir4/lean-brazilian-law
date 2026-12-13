import BrLaw.Logic.Basic

/-!
# Marriage below the minimum age after Lei 13.811/2019 (arts. 1.517, 1.520, 1.550, 1.551, 1.553)

Lei 13.811/2019 rewrote art. 1.520: "Não será permitido, em qualquer caso, o casamento de quem não atingiu a idade
núbil". The old art. 1.520 allowed it, by exception, in case of pregnancy. The civil sanction for a marriage below the
minimum age is annulability (art. 1.550, I). Art. 1.551, left as it was, still bars that annulment when the marriage
resulted in pregnancy, and art. 1.553 still lets the minor confirm the marriage on reaching the age.

Proved here, over a model of those words:
* there is a marriage the Code forbids "em qualquer caso" whose only civil sanction, annulment for age, the Code
  itself bars (`forbidden_yet_unannullable`): the pregnancy exception removed from art. 1.520 survives in art. 1.551;
* without pregnancy, every forbidden marriage is annullable for age (`sanction_otherwise`).

This is not a contradiction: both rules can be followed (do not celebrate; if celebrated and a pregnancy resulted,
do not annul). It is a prohibition left without its sanction in the very case the 2019 law meant to close, which the
reform did not carry through to arts. 1.551 and 1.553. Doctrine is divided on whether art. 1.551 survived; the
theorem states only what the words, read together, do.
-/

namespace BrLaw.Logic.Marriage

open BrLaw BrLaw.Logic

structure Case where
  age : Nat
  pregnancy : Bool
  deriving DecidableEq, Repr

/-- The idade núbil is sixteen (art. 1.517: "com dezesseis anos podem casar"). -/
def nubile (c : Case) : Prop := 16 ≤ c.age

/-- Art. 1.520: no marriage below the idade núbil, in any case. -/
def forbidden (c : Case) : Prop := ¬ nubile c

/-- Art. 1.550, I: annullable "de quem não completou a idade mínima para casar"; art. 1.551: "Não se anulará, por
motivo de idade, o casamento de que resultou gravidez." -/
def annullableForAge (c : Case) : Prop := ¬ nubile c ∧ c.pregnancy = false

instance (c : Case) : Decidable (forbidden c) := by unfold forbidden nubile; infer_instance
instance (c : Case) : Decidable (annullableForAge c) := by unfold annullableForAge nubile; infer_instance

theorem quotes :
    (says "1.517" "" "O homem e a mulher com dezesseis anos podem casar" &&
     says "1.520" "" "Não será permitido, em qualquer caso, o casamento de quem não atingiu a idade núbil" &&
     says "1.550" "I" "de quem não completou a idade mínima para casar" &&
     says "1.551" "" "Não se anulará, por motivo de idade, o casamento de que resultou gravidez." &&
     says "1.553" "" "O menor que não atingiu a idade núbil poderá, depois de completá-la, confirmar seu casamento" &&
     inForceAt "1.520" "" && inForceAt "1.551" "" && inForceAt "1.553" "") = true := by decide +kernel

theorem forbidden_yet_unannullable : ∃ c : Case, forbidden c ∧ ¬ annullableForAge c :=
  ⟨⟨15, true⟩, by decide, by decide⟩

theorem sanction_otherwise (c : Case) (h : forbidden c) (hp : c.pregnancy = false) : annullableForAge c :=
  ⟨h, hp⟩

end BrLaw.Logic.Marriage
