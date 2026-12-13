import BrConst.Cases.Source
import BrConst.Kernel.Quantity
import BrConst.Reasoning

/-!
# Constitutional requirements used in the code projects

These predicates give the constitutional side of the proofs. They make
no reference to a code's implementation or to its numerical constants.
The reader supplies the classification of the facts and the applicable
wording. Conditions on a particular route concern that route alone.
-/

namespace BrConst.Guarantees

open Reasoning

def specialYears := 5
def urbanSquareMetres := 250
def ruralHectares := 50
def criminalAge := 18

/-- Both routes assume legally credited, continuous, unopposed possession.
The selected route specifies the location and whose residence qualifies. -/
def urban (years area : Nat) (publicProperty : Option Bool) (asOwn : Judgment)
    (ownsOther home priorAward : Option Bool) : Prop :=
  publicProperty = some false ∧ asOwn = .affirmed ∧ specialYears ≤ years ∧
  area ≤ urbanSquareMetres ∧ ownsOther = some false ∧ home = some true ∧ priorAward = some false

def rural (years area : Nat) (publicProperty : Option Bool) (asOwn : Judgment)
    (ownsOther home : Option Bool) (productive : Judgment) : Prop :=
  publicProperty = some false ∧ asOwn = .affirmed ∧ specialYears ≤ years ∧
  area ≤ ruralHectares * 10000 ∧ ownsOther = some false ∧ home = some true ∧ productive = .affirmed

/-- CF 228. Clearing the age bar alone does not establish responsibility. -/
def adult (ageAtOffense : Option Nat) : Prop :=
  ∃ n, ageAtOffense = some n ∧ criminalAge ≤ n

/-- CF 5 XXXIX and XL, 228. A later rule may only be applied retroactively
for the defendant's benefit. -/
def penalty (ageAtOffense : Option Nat) (priorDefinition priorPenalty retroactive : Option Bool)
    (beneficial : Judgment) : Prop :=
  adult ageAtOffense ∧ priorDefinition = some true ∧ priorPenalty = some true ∧
    (retroactive = some false ∨ beneficial = .affirmed)

/-- A caller must classify both exceptions in CF 5 XLII and XLIV before
an ordinary criminal prescription period can be used. -/
inductive PrescriptionScope where
  | ordinary | art5XLII | art5XLIV | pending
  deriving Repr, DecidableEq

def ordinaryPeriod (ageAtOffense : Option Nat) (scope : PrescriptionScope) : Prop :=
  adult ageAtOffense ∧ scope = .ordinary

theorem figures :
    natValue "cinco" = some specialYears ∧
    natValue "duzentos e cinqüenta" = some urbanSquareMetres ∧
    natValue "cinqüenta" = some ruralHectares ∧
    natValue "dezoito" = some criminalAge := by decide +kernel

set_option maxRecDepth 100000 in
theorem quotes :
    [("CF:183", "", "possuir como sua área urbana de até duzentos e cinqüenta metros quadrados, por cinco anos, ininterruptamente e sem oposição"),
     ("CF:183", "", "sua moradia ou de sua família, adquirir-lhe-á o domínio, desde que não seja proprietário de outro imóvel"),
     ("CF:183", "p2", "não será reconhecido ao mesmo possuidor mais de uma vez"),
     ("CF:183", "p3", "Os imóveis públicos não serão adquiridos por usucapião"),
     ("CF:191", "", "não sendo proprietário de imóvel rural ou urbano, possua como seu, por cinco anos ininterruptos, sem oposição"),
     ("CF:191", "", "não superior a cinqüenta hectares, tornando-a produtiva por seu trabalho ou de sua família, tendo nela sua moradia"),
     ("CF:191", "pu", "Os imóveis públicos não serão adquiridos por usucapião"),
     ("CF:228", "", "São penalmente inimputáveis os menores de dezoito anos"),
     ("CF:5", "XXXIX", "não há crime sem lei anterior que o defina, nem pena sem prévia cominação legal"),
     ("CF:5", "XL", "a lei penal não retroagirá, salvo para beneficiar o réu"),
     ("CF:5", "XLII", "a prática do racismo constitui crime inafiançável e imprescritível"),
     ("CF:5", "XLIV", "constitui crime inafiançável e imprescritível a ação de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático")].all
      (fun (l, p, q) => Cases.cites l p q) = true := by decide +kernel

end BrConst.Guarantees
