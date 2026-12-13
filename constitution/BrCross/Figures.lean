import BrCross.Basic

/-!
# Figures the codes share with the Constitution

Where a code and the Constitution set a figure for the same thing, the kernel reads both from the official words
(`BrConst.natValue`: digits, words, or digits with words that must agree) and proves they are equal. Each figure names
its unit, a phrase printed there, and the number inside the phrase.
-/

namespace BrCross

structure XFig where
  src : Src
  label : String
  path : String
  phrase : String
  num : String
  deriving Repr

/-- The phrase is printed in the unit, in force, and the number is inside the phrase. -/
def XFig.ok (f : XFig) : Bool := printedIn f.src f.label f.path f.phrase && BrConst.quoted f.num f.phrase

def XFig.value (f : XFig) : Option Nat := BrConst.natValue f.num

/-- Two figures for the same thing agree: both printed in force, both read, equal. -/
def agree (a b : XFig) : Bool := a.ok && b.ok && a.value.isSome && a.value == b.value

/-- Urban usucapião: the Civil Code's area (art. 1.240) is the Constitution's (art. 183): 250 m². -/
theorem usucapiao_urbana_area :
    agree ⟨.cc, "1.240", "", "área urbana de até duzentos e cinqüenta metros quadrados", "duzentos e cinqüenta"⟩
          ⟨.const, "CF:183", "", "área urbana de até duzentos e cinqüenta metros quadrados", "duzentos e cinqüenta"⟩
      = true := by decide +kernel

/-- Urban usucapião: the same period, five years. -/
theorem usucapiao_urbana_prazo :
    agree ⟨.cc, "1.240", "", "por cinco anos ininterruptamente", "cinco"⟩
          ⟨.const, "CF:183", "", "por cinco anos, ininterruptamente", "cinco"⟩
      = true := by decide +kernel

/-- Rural usucapião: the Civil Code's area (art. 1.239) is the Constitution's (art. 191): 50 hectares. -/
theorem usucapiao_rural_area :
    agree ⟨.cc, "1.239", "", "não superior a cinqüenta hectares", "cinqüenta"⟩
          ⟨.const, "CF:191", "", "não superior a cinqüenta hectares", "cinqüenta"⟩
      = true := by decide +kernel

/-- Rural usucapião: the same period, five years. -/
theorem usucapiao_rural_prazo :
    agree ⟨.cc, "1.239", "", "por cinco anos ininterruptos", "cinco"⟩
          ⟨.const, "CF:191", "", "por cinco anos ininterruptos", "cinco"⟩
      = true := by decide +kernel

/-- Criminal responsibility: the Criminal Code (art. 27) and the Constitution (art. 228) both set it at 18. -/
theorem inimputabilidade_idade :
    agree ⟨.penal, "CP:27", "", "Os menores de 18 (dezoito) anos são penalmente inimputáveis", "18 (dezoito)"⟩
          ⟨.const, "CF:228", "", "São penalmente inimputáveis os menores de dezoito anos", "dezoito"⟩
      = true := by decide +kernel

/-- Emancipation by employment (Civil Code, art. 5º, sole paragraph, V) starts at the age the Constitution allows
work other than apprenticeship (art. 7º, XXXIII): 16. -/
theorem emancipacao_emprego_idade :
    agree ⟨.cc, "5", "pu/V", "o menor com dezesseis anos completos", "dezesseis"⟩
          ⟨.const, "CF:7", "XXXIII", "de qualquer trabalho a menores de dezesseis anos", "dezesseis"⟩
      = true := by decide +kernel

end BrCross
