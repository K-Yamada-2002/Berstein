import HazelExtendedBankIO19
namespace Berstein.HazelBankExtensionReplay19
open Berstein.HazelBranchPackIO19 Berstein.HazelExtendedBankIO19
open Berstein.HazelBankMonotone19 Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelHybridSafe19

def run (args : List String) : IO Unit := do
  let [oldPath,newPath,oldText,newText] := args |
    throw (IO.userError "usage old-bank new-bank old-count new-count")
  let oldCount ← liftE (parseNat oldText)
  let newCount ← liftE (parseNat newText)
  let old ← readBank oldPath oldCount
  let new ← readBank newPath newCount
  unless bankExtendsCheck old new do throw (IO.userError "old duty omitted")
  let mut witness : Option Nat := none
  for i in [:old.size] do
    if !old[i]!.isEmpty then
      witness := some i
      break
  let some i := witness | throw (IO.userError "empty old bank")
  unless !(bankExtendsCheck old (new.set! i [])) do
    throw (IO.userError "deleted old carrier negative control accepted")
  IO.println s!"bank inclusion: {oldCount} original roots in {newCount} replacement roots; deleted-carrier negative control rejected; separate recursive acceptance required"
end Berstein.HazelBankExtensionReplay19
def main := Berstein.HazelBankExtensionReplay19.run
