import BrConst.Guarantees
import BrPenal.Cases.Source
import BrPenal.Reasoning

/-!
# CP 1, 2 and 27. Preliminary limits on ordinary criminal punishment

The reader identifies the relevant laws, whether a later law removed
criminality and whether applying a rule to earlier facts benefits the
defendant. A successful screen alone never imposes a penalty.
-/

namespace BrPenal.Cases.Legality

open Reasoning

structure Facts where
  ageAtOffense : Option Nat := none
  priorDefinition : Option Bool := none
  priorPenalty : Option Bool := none
  decriminalized : Option Bool := none
  retroactive : Option Bool := none
  beneficial : Judgment := .pending
  deriving Repr

inductive Reason where
  | offenseAge | definition | penalty | decriminalized | retroactivity | benefit
  deriving Repr, DecidableEq

/-- CP 27. All ordinary criminal case screens use this age test. -/
def age {ρ : Type} (why : ρ) (years : Option Nat) : Check ρ :=
  fact why (years.map fun n => decide (18 ≤ n))

theorem age_iff {ρ : Type} (why : ρ) (years : Option Nat) :
    age why years = .ok () ↔ BrConst.Guarantees.adult years := by
  cases years <;> simp [age, BrConst.Guarantees.adult, BrConst.Guarantees.criminalAge]

def screen (c : Facts) : Check Reason :=
  requireAll [age .offenseAge c.ageAtOffense, fact .definition c.priorDefinition,
    fact .penalty c.priorPenalty, absent .decriminalized c.decriminalized,
    either (absent .retroactivity c.retroactive) (judgment .benefit c.beneficial)]

theorem quotes :
    [("CP:1", "", "Não há crime sem lei anterior que o defina. Não há pena sem prévia cominação legal"),
     ("CP:2", "", "Ninguém pode ser punido por fato que lei posterior deixa de considerar crime"),
     ("CP:2", "pu", "A lei posterior, que de qualquer modo favorecer o agente, aplica-se aos fatos anteriores"),
     ("CP:27", "", "Os menores de 18 (dezoito) anos são penalmente inimputáveis")].all
      (fun (l, p, q) => cites l p q) = true := by decide +kernel

end BrPenal.Cases.Legality
