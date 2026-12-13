import BrConst.Cases.Source
import BrConst.Reasoning
import BrConst.Quantities

/-!
# CF arts. 60, 69 and 86

Each denominator is the membership of the relevant house. Art. 60 is
a screen through the votes, before promulgation. The § 4 judgment covers
a tendency to abolish any of the four protected matters. The caller also
identifies a renewed proposal within § 5.
-/

namespace BrConst.Cases.Legislation

open Reasoning

inductive Quorum where
  | complementary | amendment | accusation
  deriving Repr, DecidableEq

/-- Read the three fractions from the verified list in Quantities. -/
def ratio (q : Quorum) : Nat × Nat :=
  let i := match q with
    | .complementary => 0
    | .amendment => 1
    | .accusation => 2
  (quorums.map quorumOf).getD i (0, 0)

def passes (q : Quorum) (members yes : Nat) : Bool :=
  let (num, den) := ratio q
  0 < members && yes ≤ members &&
    (if q == .complementary then den * yes > num * members else den * yes ≥ num * members)

def needed (q : Quorum) (members : Nat) : Nat :=
  match q with
  | .complementary => members / 2 + 1
  | .amendment => (3 * members + 4) / 5
  | .accusation => (2 * members + 2) / 3

theorem passes_iff (q : Quorum) (n votes : Nat) :
    passes q n votes = true ↔ 0 < n ∧ votes ≤ n ∧ needed q n ≤ votes := by
  cases q <;> simp [passes, ratio, quorums_values, needed] <;> omega

theorem quorum_order (n : Nat) (h : 0 < n) :
    needed .complementary n ≤ needed .amendment n ∧
    needed .amendment n ≤ needed .accusation n := by
  simp only [needed]
  omega

structure House where
  members : Nat
  first : Option Nat
  second : Option Nat
  deriving Repr

inductive Sponsor where
  | president
  | deputies (signatures : Nat)
  | senators (signatures : Nat)
  /-- Count only assemblies endorsing by relative majority. -/
  | assemblies (total endorsing : Nat)
  deriving Repr

structure Proposal where
  chamber : House
  senate : House
  sponsor : Sponsor
  interventionDefenseOrSiege : Option Bool := none
  tendsToAbolish : Judgment := .pending
  renewedSameSession : Option Bool := none
  deriving Repr

inductive Reason where
  | initiative | emergency | protectedMatter | renewal | impossibleCount
  | chamberFirst | chamberSecond | senateFirst | senateSecond
  deriving Repr, DecidableEq

def sufficientSupport (members signatures : Nat) : Bool :=
  0 < members && signatures ≤ members && members ≤ 3 * signatures

def initiated (p : Proposal) : Bool :=
  match p.sponsor with
  | .president => true
  | .deputies n => sufficientSupport p.chamber.members n
  | .senators n => sufficientSupport p.senate.members n
  | .assemblies total n => n ≤ total && 2 * n > total

def vote (why : Reason) (members : Nat) (yes : Option Nat) : Check Reason :=
  if members = 0 then .blocked .impossibleCount
  else match yes with
    | none => .missing why
    | some n => if n > members then .blocked .impossibleCount
      else fact why (some (passes .amendment members n))

def rounds (h : House) (first second : Reason) :=
  both (vote first h.members h.first) (vote second h.members h.second)

def deliberationBar (p : Proposal) : Decision Reason :=
  conclude .prohibition (judgment .protectedMatter p.tendsToAbolish)

def screen (p : Proposal) : Check Reason :=
  requireAll [fact .initiative (some (initiated p)),
    absent .emergency p.interventionDefenseOrSiege,
    exceptWhen .protectedMatter (judgment .protectedMatter p.tendsToAbolish),
    absent .renewal p.renewedSameSession,
    rounds p.chamber .chamberFirst .chamberSecond,
    rounds p.senate .senateFirst .senateSecond]

theorem quotes :
    [("I", "um terço, no mínimo, dos membros da Câmara dos Deputados ou do Senado Federal"),
     ("II", "do Presidente da República"), ("III", "mais da metade das Assembléias Legislativas"),
     ("III", "pela maioria relativa de seus membros"),
     ("p1", "na vigência de intervenção federal, de estado de defesa ou de estado de sítio"),
     ("p2", "em cada Casa do Congresso Nacional, em dois turnos"),
     ("p2", "em ambos, três quintos dos votos dos respectivos membros"),
     ("p4", "Não será objeto de deliberação a proposta de emenda tendente a abolir"),
     ("p4/I", "a forma federativa"), ("p4/II", "o voto direto, secreto, universal e periódico"),
     ("p4/III", "a separação dos Poderes"), ("p4/IV", "os direitos e garantias individuais"),
     ("p5", "não pode ser objeto de nova proposta na mesma sessão legislativa")].all
       (fun (path, q) => cites "CF:60" path q) = true := by decide +kernel

theorem vote_iff (r : Reason) (n : Nat) (v : Option Nat) :
    vote r n v = .ok () ↔ ∃ k, v = some k ∧ 0 < n ∧ k ≤ n ∧ 3 * n ≤ 5 * k := by
  by_cases hn : n = 0
  · simp [vote, hn]
  cases v with
  | none => simp [vote, hn]
  | some k =>
    by_cases hk : k > n
    · simp [vote, hn, hk, Nat.not_le.mpr hk]
    · simp [vote, hn, hk, passes_iff, needed]
      omega

theorem screen_iff (p : Proposal) :
    screen p = .ok () ↔ initiated p = true ∧ p.interventionDefenseOrSiege = some false ∧
      p.tendsToAbolish = .denied ∧ p.renewedSameSession = some false ∧
      rounds p.chamber .chamberFirst .chamberSecond = .ok () ∧
      rounds p.senate .senateFirst .senateSecond = .ok () := by
  cases h : p.tendsToAbolish <;> simp [screen, h, requireAll, judgment]

theorem protected_matter_blocks (p : Proposal) (h : deliberationBar p = .ok .prohibition) :
    screen p ≠ .ok () := by
  simp [deliberationBar] at h
  simp [screen_iff, h]

end BrConst.Cases.Legislation
