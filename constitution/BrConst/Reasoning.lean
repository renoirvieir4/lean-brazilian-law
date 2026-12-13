import BrConst.Deontic

/-!
# Partial facts and defeasible rules

Each premise has a typed reason. A known failure settles a conjunction even if
an earlier fact was missing. A known success settles a disjunction. Otherwise
the first missing fact takes precedence over an outstanding judgment.
-/

namespace BrConst.Reasoning

open Deontic

/-- A judgment is supplied by the reader. -/
inductive Judgment where
  | affirmed | denied | pending
  deriving DecidableEq, Repr

inductive Result (ρ α : Type) where
  | ok (value : α)
  | blocked (reason : ρ)
  | missing (reason : ρ)
  | review (reason : ρ)
  deriving DecidableEq, Repr

abbrev Check (ρ : Type) := Result ρ Unit
abbrev Decision (ρ : Type) := Result ρ Force

variable {ρ α : Type}

def fact (why : ρ) : Option Bool → Check ρ
  | some true => .ok ()
  | some false => .blocked why
  | none => .missing why

def judgment (why : ρ) : Judgment → Check ρ
  | .affirmed => .ok ()
  | .denied => .blocked why
  | .pending => .review why

/-- Invert a premise to use it as an exception. An unresolved exception
remains unresolved, with its original reason. -/
def exceptWhen (why : ρ) : Check ρ → Check ρ
  | .ok _ => .blocked why
  | .blocked _ => .ok ()
  | .missing r => .missing r
  | .review r => .review r

def absent (why : ρ) (b : Option Bool) : Check ρ :=
  exceptWhen why (fact why b)

def both : Check ρ → Check ρ → Check ρ
  | .blocked r, _ | _, .blocked r => .blocked r
  | .missing r, _ | _, .missing r => .missing r
  | .review r, _ | _, .review r => .review r
  | .ok _, .ok _ => .ok ()

def either : Check ρ → Check ρ → Check ρ
  | .ok _, _ | _, .ok _ => .ok ()
  | .missing r, _ | _, .missing r => .missing r
  | .review r, _ | _, .review r => .review r
  | .blocked r, .blocked _ => .blocked r

def requireAll (cs : List (Check ρ)) : Check ρ := cs.foldr both (.ok ())

def conclude (value : α) : Check ρ → Result ρ α
  | .ok _ => .ok value
  | .blocked r => .blocked r
  | .missing r => .missing r
  | .review r => .review r

@[simp] theorem both_ok (a b : Check ρ) :
    both a b = .ok () ↔ a = .ok () ∧ b = .ok () := by
  cases a <;> cases b <;> simp [both]

@[simp] theorem either_ok (a b : Check ρ) :
    either a b = .ok () ↔ a = .ok () ∨ b = .ok () := by
  cases a <;> cases b <;> simp [either]

@[simp] theorem exceptWhen_ok (r : ρ) (a : Check ρ) :
    exceptWhen r a = .ok () ↔ ∃ reason, a = .blocked reason := by
  cases a <;> simp [exceptWhen]

@[simp] theorem fact_ok (r : ρ) (b : Option Bool) :
    fact r b = .ok () ↔ b = some true := by
  cases b with
  | none => simp [fact]
  | some b => cases b <;> simp [fact]

@[simp] theorem absent_ok (r : ρ) (b : Option Bool) :
    absent r b = .ok () ↔ b = some false := by
  cases b with
  | none => simp [absent, fact]
  | some b => cases b <;> simp [absent, fact]

@[simp] theorem judgment_ok (r : ρ) (j : Judgment) :
    judgment r j = .ok () ↔ j = .affirmed := by
  cases j <;> simp [judgment]

@[simp] theorem conclude_ok (x y : α) (c : Check ρ) :
    conclude x c = .ok y ↔ x = y ∧ c = .ok () := by
  cases c <;> simp [conclude]

theorem requireAll_ok (cs : List (Check ρ)) :
    requireAll cs = .ok () ↔ ∀ c ∈ cs, c = .ok () := by
  induction cs with
  | nil => simp [requireAll]
  | cons c cs ih =>
    change both c (requireAll cs) = .ok () ↔ _
    simp [ih]

/-- A known defeater blocks every conclusion, regardless of where it occurs. -/
theorem blocked_dominates (cs : List (Check ρ)) (r : ρ) (h : .blocked r ∈ cs) :
    ∃ s, requireAll cs = .blocked s := by
  induction cs with
  | nil => simp at h
  | cons c cs ih =>
    change ∃ s, both c (requireAll cs) = .blocked s
    rcases List.mem_cons.mp h with h | h
    · subst c
      cases requireAll cs <;> simp [both]
    · obtain ⟨s, hs⟩ := ih h
      rw [hs]
      cases c <;> simp [both]

/-- Check a list of decisions on the same act. Preserve uncertainty. A
blocked rule contributes no modality. A known conflict is conclusive even
if another rule is unresolved. -/
def active (ds : List (Decision ρ)) : List Force :=
  ds.filterMap fun d => match d with | .ok f => some f | _ => none

def resolved (d : Decision ρ) : Check ρ :=
  match d with
  | .missing r => .missing r
  | .review r => .review r
  | _ => .ok ()

def audit (ds : List (Decision ρ)) : Result ρ Bool :=
  if consistent (active ds) then conclude true (requireAll (ds.map resolved))
  else .ok false

theorem audit_ok (ds : List (Decision ρ)) :
    audit ds = .ok true ↔ Realizable (active ds) ∧ ∀ d ∈ ds, resolved d = .ok () := by
  unfold audit
  split <;> simp_all [← consistent_iff, requireAll_ok]

theorem audit_conflict (ds : List (Decision ρ)) :
    audit ds = .ok false ↔ ¬ Realizable (active ds) := by
  unfold audit
  split <;> simp_all [← consistent_iff]

/-- Once two active rules conflict, adding more decisions (even open
ones) cannot repair the conflict. An existing premise must change. -/
theorem conflict_persists (ds more : List (Decision ρ)) (h : audit ds = .ok false) :
    audit (ds ++ more) = .ok false := by
  have ha : active (ds ++ more) = active ds ++ active more := by simp [active]
  rw [audit_conflict] at h ⊢
  rw [ha]
  rintro ⟨W, r, p, w, hs, hall⟩
  exact h ⟨W, r, p, w, hs, fun f hf => hall f (List.mem_append_left _ hf)⟩

end BrConst.Reasoning
