/-!
# Deontic logic, independent of any particular law

At a world `w`, `R w` picks the ideal alternatives. A duty holds in all of them,
a permission in at least one, and a prohibition in none. The conflict test is
for one fixed actor, act and context. It does not identify acts from prose.
-/

namespace BrConst.Deontic

inductive Force where
  | duty | permission | prohibition
  deriving Repr, DecidableEq

variable {W : Type} (R : W → W → Prop)

def Serial : Prop := ∀ w, ∃ v, R w v

def O (p : W → Prop) (w : W) : Prop := ∀ v, R w v → p v
def P (p : W → Prop) (w : W) : Prop := ∃ v, R w v ∧ p v

def Holds (p : W → Prop) (w : W) : Force → Prop
  | .duty => O R p w
  | .permission => P R p w
  | .prohibition => O R (fun v => ¬ p v) w

/-- Distribution of obligation over implication (K). -/
theorem distribution (p q : W → Prop) (w : W) :
    O R (fun v => p v → q v) w → O R p w → O R q w :=
  fun h hp v hv => h v hv (hp v hv)

/-- Exactly the serial frames validate D. For the converse take the
proposition true at every world, even if there are no ideal alternatives. -/
theorem serial_iff_D : Serial R ↔ ∀ p w, O R p w → P R p w := by
  constructor
  · intro hs p w ho
    obtain ⟨v, hv⟩ := hs w
    exact ⟨v, hv, ho v hv⟩
  · intro hd w
    obtain ⟨v, hv, _⟩ := hd (fun _ => True) w (fun _ _ => trivial)
    exact ⟨v, hv⟩

theorem prohibition_iff (p : W → Prop) (w : W) :
    Holds R p w .prohibition ↔ ¬ P R p w := by
  constructor
  · rintro h ⟨v, hv, hp⟩
    exact h v hv hp
  · exact fun h v hv hp => h ⟨v, hv, hp⟩

/-- A serial two-world countermodel to the converse of D. -/
theorem permission_without_duty :
    ∃ (r : Bool → Bool → Prop) (p : Bool → Prop),
      Serial r ∧ P r p false ∧ ¬ O r p false :=
  ⟨fun _ _ => True, fun v => v = true, fun _ => ⟨true, trivial⟩,
    ⟨true, trivial, rfl⟩, fun h => Bool.false_ne_true (h false trivial)⟩

def consistent (fs : List Force) : Bool :=
  decide (.prohibition ∉ fs ∨ (.duty ∉ fs ∧ .permission ∉ fs))

/-- The same act realizes every active norm at one point of a serial frame. -/
def Realizable (fs : List Force) : Prop :=
  ∃ (W : Type) (r : W → W → Prop) (p : W → Prop) (w : W),
    Serial r ∧ ∀ f ∈ fs, Holds r p w f

/-- Soundness and completeness for finite lists of modalities on one act.
Every consistent list has a one-world model. -/
theorem consistent_iff (fs : List Force) : consistent fs = true ↔ Realizable fs := by
  rw [consistent, decide_eq_true_eq]
  constructor
  · rintro (h | ⟨hd, hp⟩)
    · refine ⟨Unit, fun _ _ => True, fun _ => True, (), fun _ => ⟨(), trivial⟩, ?_⟩
      intro f hf
      cases f with
      | duty => exact fun _ _ => trivial
      | permission => exact ⟨(), trivial, trivial⟩
      | prohibition => exact (h hf).elim
    · refine ⟨Unit, fun _ _ => True, fun _ => False, (), fun _ => ⟨(), trivial⟩, ?_⟩
      intro f hf
      cases f with
      | duty => exact (hd hf).elim
      | permission => exact (hp hf).elim
      | prohibition => exact fun _ _ h => h
  · rintro ⟨W, r, p, w, hs, hall⟩
    by_cases hb : Force.prohibition ∈ fs
    · have hn := (prohibition_iff r p w).mp (hall _ hb)
      exact .inr ⟨fun h => hn ((serial_iff_D r).mp hs p w (hall _ h)), fun h => hn (hall _ h)⟩
    · exact .inl hb

end BrConst.Deontic
