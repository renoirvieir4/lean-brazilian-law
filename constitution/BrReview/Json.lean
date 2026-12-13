import BrConst.CaseJson
import BrReview

open Lean

deriving instance ToJson for BrCross.Src
deriving instance ToJson for BrCross.XKind
deriving instance ToJson for BrCross.XFault
deriving instance ToJson for BrReview.Report
