import BrLaw.Logic.Basic
import BrLaw.Reasoning

/-!
# Acquisition by possession (usucapião)

Check one statutory route at a time. Years are legally creditable years of
continuous, unopposed possession after applying art. 1.244. A public asset
bars every route. Other facts are specific to the route being tested.
-/

namespace BrLaw.Cases.Possession

open Logic Reasoning

structure Facts where
  creditedYears : Nat
  publicProperty : Option Bool := none
  possessedAsOwn : Judgment := .pending
  deriving Repr

inductive Route where
  /-- Art. 1.238. Habitual residence or productive works or services. -/
  | extraordinary (habitualHome : Option Bool) (productiveWorks : Judgment)
  /-- Art. 1.239. Productive through the possessor's or family's work. -/
  | rural (squareMetres : Nat) (ownsOther home : Option Bool) (productive : Judgment)
  /-- Art. 1.240. The home may also be that of the family. -/
  | urban (squareMetres : Nat) (ownsOther home priorAward : Option Bool)
  /-- Art. 1.242. The shortened route requires an onerous acquisition based
  on a subsequently cancelled registration, plus housing or qualifying investment. -/
  | ordinary (justTitle goodFaith : Judgment) (registeredPurchase home : Option Bool)
      (socialEconomicInvestment : Judgment)
  deriving Repr

inductive Reason where
  | publicProperty | possession | duration | home | productive | area | otherProperty
  | repeatAward | title | goodFaith | purchase | investment
  deriving Repr, DecidableEq

def duration (years threshold : Nat) : Check Reason :=
  fact .duration (some (threshold ≤ years))

def special (years area limit : Nat) (other home : Option Bool) (extra : Check Reason) :=
  requireAll [duration years 5, fact .area (some (area ≤ limit)),
    absent .otherProperty other, fact .home home, extra]

def conditions (years : Nat) : Route → Check Reason
  | .extraordinary home works =>
    either (duration years 15) (both (duration years 10)
      (either (fact .home home) (judgment .productive works)))
  | .rural area other home productive =>
    special years area (50 * 10000) other home (judgment .productive productive)
  | .urban area other home prior =>
    special years area 250 other home (absent .repeatAward prior)
  | .ordinary title faith purchase home investment =>
    requireAll [judgment .title title, judgment .goodFaith faith,
      either (duration years 10) (requireAll [duration years 5, fact .purchase purchase,
        either (fact .home home) (judgment .investment investment)])]

def check (c : Facts) (r : Route) : Check Reason :=
  requireAll [absent .publicProperty c.publicProperty,
    judgment .possession c.possessedAsOwn, conditions c.creditedYears r]

set_option maxRecDepth 4000 in
theorem quotes :
    [("102", "", "Os bens públicos não estão sujeitos a usucapião"),
     ("1.238", "", "por quinze anos, sem interrupção, nem oposição, possuir como seu"),
     ("1.238", "pu", "dez anos se o possuidor houver estabelecido no imóvel a sua moradia habitual, ou"),
     ("1.239", "", "por cinco anos ininterruptos, sem oposição, área de terra em zona rural não superior a cinqüenta hectares"),
     ("1.239", "", "produtiva por seu trabalho ou de sua família, tendo nela sua moradia"),
     ("1.240", "", "até duzentos e cinqüenta metros quadrados, por cinco anos ininterruptamente e sem oposição"),
     ("1.240", "", "para sua moradia ou de sua família, adquirir-lhe-á o domínio, desde que não seja proprietário de outro imóvel"),
     ("1.240", "p2", "não será reconhecido ao mesmo possuidor mais de uma vez"),
     ("1.242", "", "com justo título e boa-fé, o possuir por dez anos"),
     ("1.242", "pu", "cinco anos o prazo previsto neste artigo se o imóvel houver sido adquirido, onerosamente"),
     ("1.242", "pu", "sua moradia, ou realizado investimentos de interesse social e econômico"),
     ("1.244", "", "obstam, suspendem ou interrompem a prescrição")].all
       (fun (l, p, q) => inForceAt l p && says l p q) = true := by decide +kernel

theorem public_bar (c : Facts) (r : Route) (h : c.publicProperty = some true) :
    check c r = .blocked .publicProperty := by
  unfold check requireAll
  rw [h]
  cases c.possessedAsOwn <;> cases conditions c.creditedYears r <;> rfl

theorem extraordinary_iff (years : Nat) (home : Option Bool) (works : Judgment) :
    conditions years (.extraordinary home works) = .ok () ↔
      15 ≤ years ∨ (10 ≤ years ∧ (home = some true ∨ works = .affirmed)) := by
  simp [conditions, duration]

theorem urban_iff (years area : Nat) (other home prior : Option Bool) :
    conditions years (.urban area other home prior) = .ok () ↔
      5 ≤ years ∧ area ≤ 250 ∧ other = some false ∧ home = some true ∧ prior = some false := by
  simp [conditions, special, requireAll, duration]

end BrLaw.Cases.Possession
