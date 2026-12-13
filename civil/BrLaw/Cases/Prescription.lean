import BrLaw.Logic.Prescription
import BrLaw.Reasoning

/-!
# CC arts. 205 and 206

The caller classifies the claim, checks for superseding special law and
supplies the completed years legally counted from the applicable starting
event, net of suspensions and interruptions. No dates are rounded.
-/

namespace BrLaw.Cases.Prescription

open Logic Reasoning

/-- Each specific alternative names one live leaf of art. 206.
`general` means the absence of a shorter statutory term is established. -/
inductive Claim where
  | general
  | lodging | feesOfCourtOfficers | appraisal | unpaidCompanyCreditors
  | maintenance
  | rent | annuities | periodicInterest | unjustEnrichment | civilReparation
  | badFaithDividends | founders | directors | liquidators | creditInstrument | compulsoryInsurance
  | guardianship
  | liquidDebt | professionalFees | litigationCosts
  deriving Repr, DecidableEq

def basis : Claim → String × Nat
  | .general => ("", 10)
  | .lodging => ("p1/I", 1)
  | .feesOfCourtOfficers => ("p1/III", 1)
  | .appraisal => ("p1/IV", 1)
  | .unpaidCompanyCreditors => ("p1/V", 1)
  | .maintenance => ("p2", 2)
  | .rent => ("p3/I", 3)
  | .annuities => ("p3/II", 3)
  | .periodicInterest => ("p3/III", 3)
  | .unjustEnrichment => ("p3/IV", 3)
  | .civilReparation => ("p3/V", 3)
  | .badFaithDividends => ("p3/VI", 3)
  | .founders => ("p3/VII/a", 3)
  | .directors => ("p3/VII/b", 3)
  | .liquidators => ("p3/VII/c", 3)
  | .creditInstrument => ("p3/VIII", 3)
  | .compulsoryInsurance => ("p3/IX", 3)
  | .guardianship => ("p4", 4)
  | .liquidDebt => ("p5/I", 5)
  | .professionalFees => ("p5/II", 5)
  | .litigationCosts => ("p5/III", 5)

def specialClaims : List Claim :=
  [.lodging, .feesOfCourtOfficers, .appraisal, .unpaidCompanyCreditors,
   .maintenance, .rent, .annuities, .periodicInterest, .unjustEnrichment,
   .civilReparation, .badFaithDividends, .founders, .directors, .liquidators,
   .creditInstrument, .compulsoryInsurance, .guardianship, .liquidDebt,
   .professionalFees, .litigationCosts]

/-- Reconstruct the paths from the actual units and the periods from
the number words checked in `Logic.Prescription.paragraph_n_is_n_years`. -/
def printedTerms : List (String × Option Nat) :=
  let units := ((code.find? (·.label == "206")).map Art.units).getD []
  let paths := (units.filter (·.status == .inForce)).map Unit.path
  let leaves := paths.filter fun p =>
    p != "" && !paths.any (fun q => leads (p.data ++ ['/']) q.data)
  leaves.map fun p =>
    let para := (BrLaw.splitOn p '/').head?
    let row := Logic.Prescription.special.find? (fun row => some row.1 == para)
    (p, row.bind fun (_, _, w, _) => ptValue w)

theorem covers_live_leaves :
    specialClaims.map (fun c => ((basis c).1, some (basis c).2)) = printedTerms := by
  decide +kernel

theorem shorter_iff (c : Claim) : (basis c).2 < (basis .general).2 ↔ c ≠ .general := by
  cases c <;> decide

structure Clock where
  claim : Option Claim
  creditedYears : Nat
  deriving Repr

inductive Reason where | classification deriving Repr, DecidableEq

structure Period where
  article : String
  path : String
  years : Nat
  remaining : Nat
  deriving Repr, DecidableEq

def period (clock : Clock) : Result Reason Period :=
  match clock.claim with
  | none => .missing .classification
  | some c =>
    let (path, years) := basis c
    .ok ⟨if c == .general then "205" else "206", path, years, years - clock.creditedYears⟩

theorem exhausted_iff (c : Claim) (n : Nat) (p : Period)
    (h : period ⟨some c, n⟩ = .ok p) :
    p.remaining = 0 ↔ (basis c).2 ≤ n := by
  simp [period] at h
  subst p
  exact Nat.sub_eq_zero_iff_le

end BrLaw.Cases.Prescription
