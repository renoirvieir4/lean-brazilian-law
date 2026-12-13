import BrLaw.Logic.Basic

/-!
# The companion's succession (art. 1.790) against the spouse's (arts. 1.829, 1.838) and art. 1.844

Art. 1.790 gives the surviving companion a part in the succession only "quanto aos bens adquiridos onerosamente na
vigência da união estável", and, concurring with "outros parentes sucessíveis" (collaterals up to the fourth degree),
"um terço da herança". A surviving spouse with no descendants or ascendants takes the whole estate (art. 1.838),
ahead of collaterals (art. 1.829).

Proved here, over a model of those words (an estate of `o` in goods acquired onerously during the union and `p` in
all other goods):
* with collaterals surviving, the companion always takes less than a spouse would in the same estate
  (`companion_less_than_spouse`): the difference the Supreme Federal Court held unconstitutional in RE 878.694
  (Tema 809, 2017);
* read as its caput says (the companion's part confined to goods acquired onerously), art. 1.790 together with
  art. 1.844 leaves the other goods of a companion who dies with no relatives to no one: art. 1.844 gives the estate
  to the Municipality only when no companion survives, and art. 1.790, IV gives the companion "a totalidade da
  herança" while its caput confines the companion to the onerous goods (`caput_reading_leaves_goods_to_no_one`).
  Read with IV over the caput, the companion takes all (`fourth_reading_closes_gap`). The text does not say which
  reading holds: a conflict inside the article, debated in doctrine until the Court set the article aside.
-/

namespace BrLaw.Logic.Succession

open BrLaw BrLaw.Logic

/-- An estate: `o` in goods acquired onerously during the union, `p` in every other good. -/
structure Estate where
  o : Nat
  p : Nat
  deriving Repr

/-- Art. 1.838: a spouse with no descendants or ascendants takes the whole estate. -/
def spouseShare (e : Estate) : Nat := e.o + e.p

/-- Art. 1.790, caput and III: the companion concurring with collaterals takes a third, of the onerous goods only.
Counted in thirds to stay in whole numbers: three times the share. -/
def companionShare3 (e : Estate) : Nat := e.o

theorem quotes :
    (says "1.790" "" "quanto aos bens adquiridos onerosamente na vigência da união estável" &&
     says "1.790" "III" "se concorrer com outros parentes sucessíveis, terá direito a um terço da herança" &&
     says "1.790" "IV" "não havendo parentes sucessíveis, terá direito à totalidade da herança" &&
     says "1.838" "" "Em falta de descendentes e ascendentes, será deferida a sucessão por inteiro ao cônjuge sobrevivente." &&
     says "1.844" "" "Não sobrevivendo cônjuge, ou companheiro, nem parente algum sucessível" &&
     inForceAt "1.790" "" && inForceAt "1.844" "") = true := by decide +kernel

theorem companion_less_than_spouse (e : Estate) (h : 0 < e.o + e.p) : companionShare3 e < 3 * spouseShare e := by
  unfold companionShare3 spouseShare; omega

/-- A companion survives and no relative does. Art. 1.844: the estate goes to the Municipality only "não sobrevivendo
cônjuge, ou companheiro, nem parente algum sucessível", so here it takes nothing. -/
def municipalityShare (companionSurvives : Bool) (e : Estate) : Nat := if companionSurvives then 0 else e.o + e.p

/-- Art. 1.790, IV ("terá direito à totalidade da herança") read under its caput, which confines the companion to
"os bens adquiridos onerosamente na vigência da união estável": the companion takes the onerous goods. -/
def companionShareCaput (e : Estate) : Nat := e.o

/-- Art. 1.790, IV read over its caput: the companion takes the whole estate. -/
def companionShareFourth (e : Estate) : Nat := e.o + e.p

/-- Under the caput reading, what the companion and the Municipality take together falls short of the estate whenever
there are goods not acquired onerously during the union: those goods go to no one. -/
theorem caput_reading_leaves_goods_to_no_one (e : Estate) (h : 0 < e.p) :
    companionShareCaput e + municipalityShare true e < e.o + e.p := by
  unfold companionShareCaput municipalityShare; simp; omega

/-- Under the reading of inciso IV over the caput, the whole estate is taken. -/
theorem fourth_reading_closes_gap (e : Estate) :
    companionShareFourth e + municipalityShare true e = e.o + e.p := by
  unfold companionShareFourth municipalityShare; simp

end BrLaw.Logic.Succession
