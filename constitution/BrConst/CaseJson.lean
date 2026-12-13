import Lean.Data.Json
import BrConst.Catalog
import BrConst.Compatibility

open Lean BrConst BrConst.Reasoning

deriving instance FromJson, ToJson for Judgment
deriving instance FromJson, ToJson for Deontic.Force
deriving instance ToJson for Result
deriving instance FromJson, ToJson for Catalog.Application
deriving instance ToJson for Catalog.Reason
deriving instance ToJson for Compatibility.Status
deriving instance ToJson for Compatibility.Resolution
