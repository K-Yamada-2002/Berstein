import HazelBankBindingFast19
import HazelExtendedBankIO19
import HazelBranchPackIO19

namespace Berstein.HazelBankRoot4498Replay19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelFiniteChecks19 Berstein.HazelBranchPackIO19
open Berstein.HazelBankBindingFast19

def readHeaders (path : String) : IO (List JobKey) := do
  let f ← IO.FS.Handle.mk path .read
  let mut keys : List JobKey := []
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let t := parseTokens line.trimAscii.toString
    unless t.size≥5 && (t[0]! == "J" || t[0]! == "A") do
      throw (IO.userError "bad recursive header")
    let i ← liftE (parseNat t[1]!)
    let z ← liftE (parseNat t[2]!)
    let r ← liftE (parseNat t[3]!)
    let n ← liftE (parseNat t[4]!)
    unless i<rowCount && z<208 && 0<r && r≤19 && 0<n && t.size=5+2*n do
      throw (IO.userError "bad job identity")
    let mut ds : List Duty := []
    for k in [:n] do
      let side ← liftE (parseNat t[5+2*k]!)
      let w := t[6+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
      unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do
        throw (IO.userError "bad job duty")
      ds := ⟨side=1,w⟩::ds
    keys := jobKey i z r ds.reverse :: keys
  pure keys.reverse

def run (args : List String) : IO Unit := do
  let [bankPath,headerPath] := args | throw (IO.userError "usage bank headers")
  let bank ← Berstein.HazelExtendedBankIO19.readBank bankPath 4498
  let jobs ← readHeaders headerPath
  unless jobs.length=20205 && (Std.HashSet.ofList jobs).size=17804 do
    throw (IO.userError "wrong job header counts")
  unless bankRootCheck bank jobs do
    throw (IO.userError "bank root membership failure")
  let mut root : Option RootKey := none
  for i in [:bank.size] do
    if let some (z,ds) := bank[i]!.head? then
      root := some (projectRoot (jobKey i z 0 ds))
      break
  let some k := root | throw (IO.userError "empty bank")
  unless !(bankRootCheck bank (jobs.filter fun key => projectRoot key != k)) do
    throw (IO.userError "missing accepted root control accepted")
  IO.println "4498 joint whole-atom bank roots have exact matching accepted job headers; 20205 headers, 17804 unique keys; removed-root negative control rejected. Rank equality is a separate prerequisite."
end Berstein.HazelBankRoot4498Replay19

def main := Berstein.HazelBankRoot4498Replay19.run
