import BrConst.Reasoning
import BrPenal.Deontic

/-! Shared decisions, exceptions and proofs, with the local API preserved. -/

namespace BrPenal.Reasoning

export BrConst.Reasoning (Judgment Result Check Decision fact judgment exceptWhen
  absent both either requireAll conclude both_ok either_ok exceptWhen_ok fact_ok
  absent_ok judgment_ok conclude_ok requireAll_ok blocked_dominates active resolved
  audit audit_ok audit_conflict conflict_persists)

end BrPenal.Reasoning
