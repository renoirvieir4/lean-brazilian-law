import BrReview.Data
import BrConst.Compatibility
import BrConst.Catalog
import BrConst.Cases.Source

/-!
# Constitutional review of a code

Both codes use the same reviewed findings. A match reserves the interpretation
for review even when the selected modalities agree. A finding on the caput
or a parent paragraph can affect a nested provision. Match whole path
components so that e.g. inciso I does not cover II.
-/

namespace BrReview

open BrConst BrConst.Catalog BrConst.Reasoning BrCross

def forCode (src : Src) : List XFault :=
  crossFaults.filter fun f => f.src == src

def covers (f : XFault) (label path : String) : Bool :=
  f.label == label && (f.path == "" || f.path == path ||
    (f.path.toList ++ ['/']).isPrefixOf path.toList)

def forUnit (src : Src) (label path : String) : List XFault :=
  (forCode src).filter fun f => covers f label path

-- Exact, nested and sibling matches must also reduce inside the kernel.
example : (forUnit .penal "CP:112" "I").length = 1 ∧
    (forUnit .penal "CP:112" "I/a").length = 1 ∧
    (forUnit .penal "CP:112" "II").isEmpty = true := by decide +kernel

def findings (src : Src) (code : List Application) : List XFault :=
  (forCode src).filter fun f => code.any fun a => covers f a.label a.path

structure Report where
  constitution : List (Decision Reason)
  code : List (Decision Reason)
  findings : List XFault
  resolution : Compatibility.Resolution
  deriving Repr

/-- The constitutional evaluator is fixed. Each code supplies only its own
catalog evaluator. Findings are collected before deciding applicability. -/
def check (src : Src) (evaluateCode : Application → Decision Reason)
    (constitution code : List Application) : Report :=
  let higher := constitution.map BrConst.Catalog.evaluate
  let lower := code.map evaluateCode
  let flags := findings src code
  ⟨higher, lower, flags, Compatibility.resolve higher lower (!flags.isEmpty)⟩

theorem compatible_clear (src : Src) (evaluateCode : Application → Decision Reason)
    (constitution code : List Application)
    (h : (check src evaluateCode constitution code).resolution.status = .compatible) :
    findings src code = [] := by
  simp only [check, Compatibility.compatible_iff] at h
  simpa using h.2.2.1

set_option maxRecDepth 100000 in
theorem constitutional_sources :
    crossFaults.all (fun f => f.targets.all fun (l,p,q) => Cases.cites l p q) = true := by
  decide +kernel

end BrReview
