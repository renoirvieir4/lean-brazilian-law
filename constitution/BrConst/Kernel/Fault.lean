import BrConst.Kernel.Basic
import BrConst.Kernel.Words
import BrConst.Kernel.Numbering

/-!
# Faults, by logical type

The families and kinds follow Lexifina's layout for US law, with the kinds Brazilian law needs:

* **reference**: does the citation lead where it should? It cites something that does not exist (`danglingRef`), a
  unit revoked or vetoed (`refToInactive`), or a unit in force that cannot be the one meant (`wrongReference`);
* **numbering**: is the Code's own numbering sound? A designation printed twice (`duplicateDesignation`), one
  skipped (`designationGap`), or one against the drafting rules of LC 95/1998 (`draftingRule`);
* **wording**: are the words as meant? A wrong, missing or extra word, punctuation, or a figure whose digits and
  words disagree (`figureSlip`);
* **logic**: read as meant, does the law work? Two rules that cannot both be followed (`contradiction`), figures for
  one thing that disagree (`conflictingFigures`), a case none of the branches reaches (`gap`), a condition never met
  (`vacuousCondition`), a definition that depends on itself (`circular`), a term with two meanings
  (`conflictingDefinition`);
* **outdated**: has the law been overtaken? A date long passed, worded as live (`expired`), an institution named that
  no longer exists under that name (`staleName`), a provision the Supreme Federal Court held unconstitutional that the
  compilation still prints in force (`heldUnconstitutional`), or one a later constitutional amendment overtook, as the
  Court has held (`supersededByAmendment`).

How a fault is known is its `Evidence`. Where the evidence is the official structure or the official words,
`Evidence.check` proves the fault (`decide`). A court's holding and a reading confirmed by a second reading are
recorded, not proved: for those the kernel checks the half the official text can show (the provision is still printed
in force; the quoted words occur in it).
-/

namespace BrConst

inductive Family where
  | reference | numbering | wording | logic | outdated
  deriving DecidableEq, Repr, Inhabited

inductive FaultKind where
  | danglingRef | refToInactive | wrongReference
  | duplicateDesignation | designationGap | draftingRule
  | wrongWord | missingWord | extraWord | punctuation | figureSlip
  | contradiction | conflictingFigures | gap | vacuousCondition | circular | conflictingDefinition
  | expired | staleName | heldUnconstitutional | supersededByAmendment
  deriving DecidableEq, Repr, Inhabited

def FaultKind.family : FaultKind → Family
  | .danglingRef | .refToInactive | .wrongReference => .reference
  | .duplicateDesignation | .designationGap | .draftingRule => .numbering
  | .wrongWord | .missingWord | .extraWord | .punctuation | .figureSlip => .wording
  | .contradiction | .conflictingFigures | .gap | .vacuousCondition | .circular | .conflictingDefinition => .logic
  | .expired | .staleName | .heldUnconstitutional | .supersededByAmendment => .outdated

inductive Evidence where
  /-- the cited unit does not exist -/
  | missing (dst : Loc)
  /-- the cited unit exists and is not in force (revoked or vetoed) -/
  | inactive (dst : Loc)
  /-- the citation names `cited`, which exists and is in force, but its words lack `term`, which the citation's own
  words use to say what it cites, and the words of `meant` contain it; `why` is the reading, confirmed by a second
  reading. The kernel checks the three facts about the words; that `meant` is the provision intended is the reading. -/
  | misaimed (site cited meant : Loc) (term why : String)
  /-- two units of article `art` carry one designation -/
  | duplicate (art : Nat) (label path : String)
  /-- the unit at `path` follows no unit with the designation before it -/
  | gap (art : Nat) (label path : String)
  /-- a drafting rule of LC 95/1998 the printed designation breaks; `rule` names it -/
  | drafting (art : Nat) (label rule : String)
  /-- the figure's digits and its words, as printed side by side in the unit at `l`, disagree -/
  | figure (l : Loc) (digits words : String)
  /-- the articles `a` and `b` of the instrument `ins` follow one another in the corpus, but `b` is not the article
  after `a` (one is missing between them) -/
  | sequence (ins a b : String)
  /-- the words name a currency or index that no longer exists (`term`: "cruzeiros", "réis", "BTN"); `cancelledBy` is
  the law that abolished it or cancelled the amounts. The kernel checks the unit is in force and says it. -/
  | currency (l : Loc) (term cancelledBy : String)
  /-- two units in force, `a` and `b`, print the same words (one list naming one thing twice) -/
  | sameWords (a b : Loc)
  /-- the date the words state is before `asOf` -/
  | pastDate (l : Loc) (quote : String) (date asOf : Date)
  /-- the Supreme Federal Court held the provision at `l` unconstitutional (`case`, `holding`, from the Court's
  records as the Senate and the Chamber publish them); the kernel checks it is still printed in force -/
  | held (l : Loc) (case holding : String)
  /-- a constitutional amendment overtook the provision at `l`, as the Court held (`source`, `holding`); the kernel
  checks it is still printed in force -/
  | amendment (l : Loc) (source holding : String)
  /-- a fault proved over a model of the words (`BrConst/Logic.lean`, `BrLaw/Logic/*.lean`): the theorem named `thm`
  proves it, and checks every phrase the model reads in the official text; here the kernel checks the site is in force
  and says `quote` -/
  | model (l : Loc) (quote thm : String)
  /-- a reading of the quoted words of the unit at `l`, confirmed by a second reading; the kernel checks the quote
  occurs in the unit's words and every other unit named exists -/
  | reading (l : Loc) (quote : String) (others : List Loc) (why : String)
  /-- the words at `l` compared with independent printings of the same text (`sources`: the DOU as the Chamber
  transcribes it, the Presidency's two pages); the kernel checks the quote occurs in the unit's words -/
  | witnesses (l : Loc) (quote : String) (sources : List String) (why : String)
  /-- the list item at `l` ends with a full stop although another item of its list follows it (`listStopFaults`) -/
  | listStop (l : Loc)
  /-- words an amendment wrote into the Constitution or the ADCT that name "this amendment" ("desta Emenda
  Constitucional"): in the text where they now stand they name no instrument; the kernel checks the unit is of the
  Constitution or the ADCT and says them -/
  | selfRef (l : Loc) (quote : String)
  deriving Repr, Inhabited

/-- What the kernel can check about a piece of evidence. -/
def Evidence.check (code : List Art) : Evidence → Bool
  | .missing d => d.absent code
  | .inactive d => d.inactive code
  | .misaimed s c m t _ => s.valid code && c.inForce code && m.inForce code && t != "" &&
      quoted t (s.words code) && !quoted t (c.words code) && quoted t (m.words code)
  | .duplicate i l p => (match nth code i with
      | some a => a.label == l && (dupsIn a).contains (l, p)
      | none => false)
  | .gap i l p => (match nth code i with
      | some a => a.label == l && (gapsIn a).contains (l, p)
      | none => false)
  | .drafting i l r => (match nth code i with
      | some a => a.label == l && (
          (r == "LC 95/1998, art. 10, I" && (artOrdinalFaults [a]).contains l) ||
          (r == "LC 95/1998, art. 10, III (parágrafo único)" && (loneParagraphs [a]).contains l) ||
          (r == "LC 95/1998, art. 10, III (único beside numbered)" && (uniqueBesideNumbered [a]).contains l) ||
          (r == "LC 95/1998, art. 10, III (ordinal)" && !(parOrdinalFaults [a]).isEmpty) ||
          (r == "printed designation: Art without point" && (artDotFaults [a]).contains l) ||
          (r == "printed designation: number as the law numbers it" && (printedLabelFaults [a]).contains l) ||
          (r == "LC 95/1998, art. 12, III, b (second hyphen)" && (subLettered [a]).contains l) ||
          (r == "printed designation: paragraph without its sign" && !(parSignFaults [a]).isEmpty))
      | none => false)
  | .sequence ins x y => (seqFaults (code.filter (·.ins == ins))).contains (x, y)
  | .sameWords x y => x.inForce code && y.inForce code && x != y && x.words code == y.words code && x.words code != ""
  | .currency l t c => l.inForce code && t != "" && c != "" && quoted t (l.words code)
  | .figure l d w => l.valid code && quoted d (l.words code) && quoted w (l.words code) && !figureAgrees d w
  | .pastDate l q dt asOf => l.inForce code && quoted q (l.words code) && dt.before asOf
  | .held l c h => l.inForce code && c != "" && h != ""
  | .witnesses l q srcs w => l.inForce code && q != "" && quoted q (l.words code) && !srcs.isEmpty && w != ""
  | .selfRef l q => l.inForce code && (l.label.data.take 3 == "CF:".data || l.label.data.take 5 == "ADCT:".data) &&
      (quoted "Emenda" q || quoted "emenda" q) && quoted q (l.words code)
  | .listStop l => (match nth code l.art with
      | some a => a.label == l.label && (listStopFaults [a]).contains (l.label, l.path)
      | none => false)
  | .amendment l s h => l.inForce code && s != "" && h != ""
  | .model l q t => l.inForce code && q != "" && quoted q (l.words code) && t != ""
  | .reading l q os w => l.valid code && q != "" && quoted q (l.words code) && os.all (Loc.valid code) && w != ""

/-- Whether the evidence proves the fault, as opposed to recording a holding or a confirmed reading. -/
def Evidence.proves : Evidence → Bool
  | .held .. | .amendment .. | .reading .. | .witnesses .. => false
  | .misaimed .. => false
  | _ => true

/-- Where a fault comes from. `law`: the faulty words are in the law as enacted (the Code as published in the DOU in
2002, or the amending law that gave the unit its words), so the inconsistency is the law's own. `compilation`: the
words are in the Planalto compilation read here but not in the enacted text, so the slip is the compiler's. Decided by
`tools/verify_faults.py` against independent sources, and recorded, not proved. (A third origin, this project's own
implementation, would be a bug to fix, not a fault to list; the audit found none among the listed faults.) -/
inductive Origin where
  | law | compilation
  deriving DecidableEq, Repr, Inhabited

structure Fault where
  id : String
  kind : FaultKind
  /-- where the faulty words are -/
  site : Loc
  /-- the words, quoted from the official text -/
  words : String
  evidence : Evidence
  /-- one line for a reader -/
  note : String := ""
  /-- the law that gave the faulty words, or that broke them later (from the compilation's notes), "" if unknown -/
  introducedBy : String := ""
  /-- the law or the compilation, and why (`tools/verify_faults.py`) -/
  origin : Origin := .law
  originReason : String := ""
  deriving Repr, Inhabited

/-- A fault holds when its site exists, its words occur at the site (or are the site's designation), and its
evidence checks. -/
def Fault.ok (code : List Art) (f : Fault) : Bool :=
  f.site.valid code && f.evidence.check code &&
    (quoted f.words (f.site.words code) || ((f.site.unit? code).map (fun u => quoted f.words u.printed)).getD false)

end BrConst
