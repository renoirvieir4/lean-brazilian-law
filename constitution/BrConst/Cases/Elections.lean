import BrConst.Cases.Source
import BrConst.Reasoning
import BrConst.Quantities
import BrConst.Logic

/-!
# CF arts. 12 § 3 I and 14 §§ 2–4, 7 and 8

A screen of specified conditions. The caller supplies the relevant age
on the legally applicable date and any legal assimilation of nationality.
Executive term limits, resignation, party exceptions and complementary
legislation need separate analysis. Military service is a separate question.
-/

namespace BrConst.Cases.Elections

open Reasoning

inductive Office where
  | president | vicePresident | senator | governor | viceGovernor
  | federalDeputy | stateOrDistrictDeputy | mayor | deputyMayor | justiceOfPeace | councillor
  deriving Repr, DecidableEq

def group : Office → Nat
  | .president | .vicePresident | .senator => 0
  | .governor | .viceGovernor => 1
  | .federalDeputy | .stateOrDistrictDeputy | .mayor | .deputyMayor | .justiceOfPeace => 2
  | .councillor => 3

def minimumAge (office : Office) := (eligibility.map Fig.num).getD (group office) 0

structure Candidate where
  office : Office
  age : Nat
  brazilian : Option Bool := none
  nativeBorn : Option Bool := none
  conscript : Option Bool := none
  politicalRights : Option Bool := none
  registered : Option Bool := none
  electoralDomicile : Option Bool := none
  partyMember : Option Bool := none
  literate : Option Bool := none
  /-- The relationship, jurisdiction and timing specified in § 7. -/
  withinKinshipBar : Judgment := .pending
  incumbentSeekingReelection : Option Bool := none
  deriving Repr

inductive Reason where
  | age | nationality | nativeBorn | conscription | politicalRights | registration | domicile
  | party | literacy | kinship | reelection | serviceGap
  deriving Repr, DecidableEq

def birth (c : Candidate) : Check Reason :=
  match c.office with
  | .president | .vicePresident => fact .nativeBorn c.nativeBorn
  | _ => .ok ()

def kinship (c : Candidate) : Check Reason :=
  either (exceptWhen .kinship (judgment .kinship c.withinKinshipBar))
    (fact .reelection c.incumbentSeekingReelection)

def screen (c : Candidate) : Check Reason :=
  requireAll [fact .age (some (minimumAge c.office ≤ c.age)),
    fact .nationality c.brazilian, birth c, absent .conscription c.conscript,
    fact .politicalRights c.politicalRights, fact .registration c.registered,
    fact .domicile c.electoralDomicile, fact .party c.partyMember,
    fact .literacy c.literate, kinship c]

inductive Service where
  | leaveActiveDuty | attachedBySuperior
  deriving Repr, DecidableEq

/-- For an enlistable service member, the literal whole-year reading in
`Logic`. Do not assign the ten-year case to either inciso. -/
def military (years : Nat) : Result Reason Service :=
  if Logic.coveredI years then .ok .leaveActiveDuty
  else if Logic.coveredII years then .ok .attachedBySuperior
  else .review .serviceGap

theorem quotes :
    (cites "CF:12" "p3" "privativos de brasileiro nato" &&
     cites "CF:12" "p3/I" "Presidente e Vice-Presidente da República" &&
     [("p2", "os estrangeiros e, durante o período do serviço militar obrigatório, os conscritos"),
      ("p3/I", "a nacionalidade brasileira"), ("p3/II", "pleno exercício dos direitos políticos"),
      ("p3/III", "o alistamento eleitoral"), ("p3/IV", "o domicílio eleitoral na circunscrição"),
      ("p3/V", "a filiação partidária"), ("p3/VI", "a idade mínima"),
      ("p3/VI/a", "Presidente e Vice-Presidente da República e Senador"),
      ("p3/VI/b", "Governador e Vice-Governador"),
      ("p3/VI/c", "Deputado Federal, Deputado Estadual ou Distrital, Prefeito, Vice-Prefeito e juiz de paz"),
      ("p3/VI/d", "Vereador"), ("p4", "São inelegíveis os inalistáveis e os analfabetos"),
      ("p7", "salvo se já titular de mandato eletivo e candidato à reeleição"),
      ("p8/I", "deverá afastar-se da atividade"), ("p8/II", "será agregado pela autoridade superior")].all
       (fun (path, q) => cites "CF:14" path q)) = true := by decide +kernel

theorem age_bounds (o : Office) : 18 ≤ minimumAge o ∧ minimumAge o ≤ 35 := by
  cases o <;> decide +kernel

theorem kinship_iff (c : Candidate) : kinship c = .ok () ↔
    c.withinKinshipBar = .denied ∨ c.incumbentSeekingReelection = some true := by
  cases h : c.withinKinshipBar <;> simp [kinship, h, judgment]

theorem screen_iff (c : Candidate) : screen c = .ok () ↔
    minimumAge c.office ≤ c.age ∧ c.brazilian = some true ∧ birth c = .ok () ∧
    c.conscript = some false ∧ c.politicalRights = some true ∧ c.registered = some true ∧
    c.electoralDomicile = some true ∧ c.partyMember = some true ∧
    c.literate = some true ∧ kinship c = .ok () := by
  simp [screen, requireAll]

theorem military_gap_iff (y : Nat) : military y = .review .serviceGap ↔ y = 10 := by
  rw [← Logic.art14p8_only_gap]
  cases h₁ : Logic.coveredI y <;> cases h₂ : Logic.coveredII y <;> simp [military, h₁, h₂]

end BrConst.Cases.Elections
