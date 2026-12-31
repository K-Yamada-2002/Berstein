import HazelProtectOne19

namespace Berstein.HazelLiveNeed19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelProtectOne19

def deletedAtom (flags : Flags) (id z : Nat) : Bool :=
  (flags[id]?.getD []).any (fun f => decide (f.z=z ∧ f.s=0 ∧ f.word=[]))

def liveNeed (flags : Flags) (id : Nat) (runs : Runs) : List Band :=
  runs.flatMap fun (a,b) =>
    ((List.range' a (b-a)).filter fun z => !deletedAtom flags id z).map fun (z : Nat) =>
      ((z:Rat)/208,((z+1:Nat):Rat)/208)


end Berstein.HazelLiveNeed19
