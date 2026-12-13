/-!
# The kernel: articles, units, places, references

Everything in `BrConst` is built on these few definitions. The generated modules state the corpus as data: the
Constitution of the Federative Republic of Brazil of 1988, the Ato das Disposições Constitucionais Transitórias, and
the own articles of every constitutional amendment (EC 1/1992 to EC 142/2026) and revision amendment (ECR 1 to 6/1994),
as compiled by the Presidency of the Republic. Every article (`Art`), every unit below it (`Unit`: caput, incisos,
alíneas, itens, parágrafo único, parágrafos), with their words, amendment notes and status; every cross-reference read
from the words (`Ref`); every figure the theorems read (`Fig`, in `Quantity.lean`); every rule the text states (`Norm`);
and every fault found (`Fault`). The theorems beside the data are checked by Lean's kernel with `decide`.

An article's `label` names it across the corpus: the instrument and the number as printed, "CF:5", "ADCT:107-A",
"EC103:20", "EC2:único". `ins` is the instrument ("CF", "ADCT", "EC103") and `short` the number alone ("5", "107-A").

What a theorem here establishes, and what it does not:

* `Ref` theorems: the exact list of references whose target does not exist or is not in force, out of every
  reference read from the words. `Ref.ok_sound` turns `Ref.ok` into what it means.
* Fault certificates prove the fault from the official structure or the official words. They do not prove that the
  parser read the page right; every fault quotes the words, for a reader to check against the official text.
* Quantity theorems: shares, schedules, ages and quorums are read by the kernel itself from the words of their units
  (`pctValue`, `natValue`, `fracValue`), and the sums and orders they satisfy are proved from those readings.

Paths name a unit inside an article: `""` the article itself (its caput), `"I"` inciso I of the caput, `"I/a"`
alínea a, `"pu"` parágrafo único, `"p2"` § 2º, `"p2/I"` inciso I of § 2º, `"IV-A"` inciso IV-A.
-/

namespace BrConst

/-- Status of a unit, as the official compilation prints it: in force, revoked ("Revogado pela Lei nº ...") or
vetoed ("VETADO"). A unit under one not in force counts as not in force. -/
inductive Status where
  | inForce | revoked | vetoed
  deriving DecidableEq, Repr, Inhabited

/-- One unit of an article: its path, its status, its words as printed (amendment notes removed), the notes the
compilation prints beside it ("Redação dada pela Lei nº 13.146, de 2015", "Incluído pela Lei nº ...", "Revogado"),
its designation as printed ("Art. 1 o", "§ 2º", "Parágrafo único", "IV -"), which the drafting rules of
LC 95/1998 are checked against, and the marginal heading printed above it, if any (the rubrica: "Homicídio
simples", "Furto qualificado"), which is part of the official text of the Criminal Code. -/
structure Unit where
  path : String
  status : Status
  printed : String
  words : String
  notes : List String
  rubric : String := ""
  /-- an amendment's article that only writes text into the Constitution: executed, its text read where it stands -/
  amending : Bool := false
  deriving Repr, Inhabited

/-- One article: its label across the corpus ("CF:5", "ADCT:107-A"), its instrument and number as printed ("5", "107-A"), its number and letter suffix, whether its
designation is printed as an ordinal ("Art. 1º") and with the point after "Art", its heading context (Parte, Livro,
Título, Capítulo, Seção), its status (not in force when every unit is not), and its units, the caput first. -/
structure Art where
  label : String
  ins : String
  short : String
  num : Nat
  suffix : String
  ordinal : Bool
  artDot : Bool
  ctx : List String
  status : Status
  units : List Unit
  deriving Repr, Inhabited

/-- The entry at position `i` (from 0). Written out, rather than `List.get?`, so that the kernel reduces it one
step at a time and the lemmas below are short. -/
def nth {α : Type} : List α → Nat → Option α
  | [], _ => none
  | x :: _, 0 => some x
  | _ :: xs, n + 1 => nth xs n

theorem nth_mem {α : Type} : ∀ (l : List α) (i : Nat) (x : α), nth l i = some x → x ∈ l
  | [], _, _, h => by simp [nth] at h
  | y :: ys, 0, x, h => by
      simp only [nth, Option.some.injEq] at h
      subst h
      exact List.mem_cons_self
  | _ :: ys, i + 1, x, h => by
      simp only [nth] at h
      exact List.mem_cons_of_mem _ (nth_mem ys i x h)

/-- A place in the Code: the position of an article and the label it is cited by, the position of a unit in that
article and the path it is cited by. A place the Code lacks carries an out-of-range position (the length of the
list it is not in), so the check at the position fails. -/
structure Loc where
  art : Nat
  label : String
  idx : Nat
  path : String
  deriving DecidableEq, Repr, Inhabited

namespace Loc

/-- The place exists: the article at the position has the label, and its unit at the position has the path. -/
def valid (code : List Art) (l : Loc) : Bool :=
  match nth code l.art with
  | some a => a.label == l.label &&
      match nth a.units l.idx with
      | some u => u.path == l.path
      | none => false
  | none => false

/-- The place exists and is in force: as `valid`, and the unit's status is in force. -/
def inForce (code : List Art) (l : Loc) : Bool :=
  match nth code l.art with
  | some a => a.label == l.label &&
      match nth a.units l.idx with
      | some u => u.path == l.path && u.status == .inForce
      | none => false
  | none => false

/-- The place is absent from the Code: no article has its label, or the article at its position has the label and no
unit with its path. Proved per fault, so it is stated as a search, not at a position. -/
def absent (code : List Art) (l : Loc) : Bool :=
  !code.any (fun a => a.label == l.label) ||
  match nth code l.art with
  | some a => a.label == l.label && !a.units.any (fun u => u.path == l.path)
  | none => false

/-- The place exists and is not in force (revoked or vetoed). -/
def inactive (code : List Art) (l : Loc) : Bool := l.valid code && !l.inForce code

theorem valid_sound {code : List Art} {l : Loc} (h : l.valid code = true) :
    ∃ a ∈ code, a.label = l.label ∧ ∃ u ∈ a.units, u.path = l.path := by
  unfold valid at h
  cases ha : nth code l.art with
  | none => simp [ha] at h
  | some a =>
    rw [ha] at h
    simp only [Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨h1, h2⟩ := h
    cases hu : nth a.units l.idx with
    | none => simp [hu] at h2
    | some u =>
      rw [hu] at h2
      simp only [beq_iff_eq] at h2
      exact ⟨a, nth_mem _ _ _ ha, h1, u, nth_mem _ _ _ hu, h2⟩

theorem inForce_sound {code : List Art} {l : Loc} (h : l.inForce code = true) :
    ∃ a ∈ code, a.label = l.label ∧ ∃ u ∈ a.units, u.path = l.path ∧ u.status = .inForce := by
  unfold inForce at h
  cases ha : nth code l.art with
  | none => simp [ha] at h
  | some a =>
    rw [ha] at h
    simp only [Bool.and_eq_true, beq_iff_eq] at h
    obtain ⟨h1, h2⟩ := h
    cases hu : nth a.units l.idx with
    | none => simp [hu] at h2
    | some u =>
      rw [hu] at h2
      simp only [Bool.and_eq_true, beq_iff_eq] at h2
      exact ⟨a, nth_mem _ _ _ ha, h1, u, nth_mem _ _ _ hu, h2.1, h2.2⟩

/-- The unit at the place, when it exists. -/
def unit? (code : List Art) (l : Loc) : Option Unit :=
  match nth code l.art with
  | some a => if a.label == l.label then (match nth a.units l.idx with
      | some u => if u.path == l.path then some u else none
      | none => none) else none
  | none => none

/-- The words of the unit at the place ("" when it does not exist). -/
def words (code : List Art) (l : Loc) : String := ((l.unit? code).map Unit.words).getD ""

end Loc

/-- The words of the unit at `path` of the article labelled `label`, found by search ("" when there is none). -/
def wordsAt (code : List Art) (label path : String) : String :=
  ((code.find? (·.label == label)).bind (fun a => a.units.find? (·.path == path))).map (·.words) |>.getD ""

/-- How a reference is written: a number ("art. 1.829", "inciso II do art. 1.829"), a relative phrase ("artigo
antecedente", "artigo seguinte", "parágrafo antecedente"), a subdivision of the citing article ("§ 2º", "inciso II
deste artigo"), a possessive ("seu § 1º", the article just cited), or a bare subdivision of the article cited just
before it in the same sentence. -/
inductive Form where
  | explicit | previousArticle | previousArticles | nextArticle | nextArticles
  | sameArticle | previousParagraph | nextParagraph | previousInciso | possessive | contextual
  deriving DecidableEq, Repr, Inhabited

/-- A cross-reference read from the words at `site`, citing `dst`. `words` are the citation as printed. -/
structure Ref where
  site : Loc
  dst : Loc
  form : Form
  words : String
  deriving Repr, Inhabited

/-- A reference is sound when the citing unit exists and the cited unit exists and is in force. -/
def Ref.ok (code : List Art) (r : Ref) : Bool := r.site.valid code && r.dst.inForce code

/-- The relative forms are resolved as they say: the article before (after) the citing one in the Code's order,
articles before (after) it for the plural forms, or the citing article itself. Proved over every reference, so a relative citation cannot be resolved to an article the
words do not name. -/
def Ref.formOk (r : Ref) : Bool :=
  match r.form with
  | .previousArticle => r.dst.art + 1 == r.site.art
  | .previousArticles => decide (r.dst.art < r.site.art)
  | .nextArticle => r.dst.art == r.site.art + 1
  | .nextArticles => decide (r.site.art < r.dst.art)
  | .sameArticle | .previousParagraph | .nextParagraph | .previousInciso => r.dst.art == r.site.art
  | .explicit | .possessive | .contextual => true

theorem Ref.ok_sound {code : List Art} {r : Ref} (h : r.ok code = true) :
    (∃ a ∈ code, a.label = r.site.label ∧ ∃ u ∈ a.units, u.path = r.site.path) ∧
    (∃ a ∈ code, a.label = r.dst.label ∧ ∃ u ∈ a.units, u.path = r.dst.path ∧ u.status = .inForce) := by
  simp only [Ref.ok, Bool.and_eq_true] at h
  exact ⟨Loc.valid_sound h.1, Loc.inForce_sound h.2⟩

/-- The references that fail, each as (citing place, cited place, words). -/
def badRefs (code : List Art) (rs : List Ref) : List (String × String × String) :=
  rs.filterMap fun r =>
    if r.ok code then none
    else some (r.site.label ++ ":" ++ r.site.path, r.dst.label ++ ":" ++ r.dst.path, r.words)

/-- Every reference outside the stated list is sound. -/
theorem badRefs_nil_sound {code : List Art} {rs : List Ref} (h : rs.all (Ref.ok code) = true) :
    ∀ r ∈ rs, r.ok code = true := fun r hr => List.all_eq_true.1 h r hr

end BrConst
