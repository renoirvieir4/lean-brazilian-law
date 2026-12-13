import BrPenal.Corpus
import BrPenal.Kernel.Words

namespace BrPenal.Cases

/-- Check both the status and the quoted words in the pinned corpus. -/
def cites (label path phrase : String) : Bool :=
  let unit := (corpus.find? (·.label == label)).bind (fun a => a.units.find? (·.path == path))
  match unit with
  | some u => u.status == .inForce && phrase != "" && quoted phrase u.words
  | none => false

end BrPenal.Cases
