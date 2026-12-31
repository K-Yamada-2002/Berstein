import HazelBankMonotone19
import HazelBranchPackIO19
namespace Berstein.HazelExtendedBankIO19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelBranchPackIO19 Berstein.HazelHybridSafe19 Berstein.HazelDuties35
def readBank (path : String) (expected : Nat) : IO Bank := do
  let mut bank : Bank := Array.replicate rowCount []
  let f ← IO.FS.Handle.mk path .read
  let mut count := 0
  repeat
    let l ← f.getLine
    if l.isEmpty then break
    let t := parseTokens l.trimAscii.toString
    unless t.size≥5 do throw (IO.userError "bank record")
    let id ← liftE (parseNat t[0]!)
    let z ← liftE (parseNat t[1]!)
    let n ← liftE (parseNat t[2]!)
    unless id<rowCount && z<208 && 0<n && t.size=3+2*n &&
      !(bank[id]!.any fun e => e.1=z) do throw (IO.userError "invalid bank identity")
    let mut ps : List Duty := []
    for k in [:n] do
      let side ← liftE (parseNat t[3+2*k]!)
      let w := t[4+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
      unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do
        throw (IO.userError "bank duty")
      ps := ⟨side=1,w⟩ :: ps
    bank := bank.modify id (fun es => (z,ps.reverse)::es)
    count := count+1
  unless count=expected do throw (IO.userError "bank root count")
  pure bank

end Berstein.HazelExtendedBankIO19
