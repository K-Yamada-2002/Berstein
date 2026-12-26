import HazelBranchProgress19

namespace Berstein.HazelBranchProgressReplay19
open Berstein.HazelBranch19 Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveHazelTraceCheck

def countMoves (i : Nat) : Nat → Nat
  | 0 => 1 + if sides[i]!.restrictTo.isSome then 1 else 0
  | n+1 => countMoves i 0 +
    ([1,2,3].foldl (fun k d => k + ((edge i d).map fun j => countMoves j n).getD 0) 0)

def run (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "usage: axis-progress.tsv")
  let f ← IO.FS.Handle.mk path .read
  let mut seen : Std.HashSet (Nat × List Nat × Nat) := {}
  let mut n := 0
  let mut continued := 0
  let mut zero := 0
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let [a,b,c,d,w] := (line.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "malformed axis record")
    let some i := a.toNat? | throw (IO.userError "source state")
    let some j := b.toNat? | throw (IO.userError "destination state")
    let some m := c.toNat? | throw (IO.userError "active-prefix length")
    let some q := d.toNat? | throw (IO.userError "charge")
    let digits := if w="-" then [] else w.toList.map (fun c => c.toNat-'0'.toNat)
    unless i<42 && j<42 && digits.length≤8 && digits.all (fun x => 1≤x && x≤3) &&
      legal i digits j do throw (IO.userError s!"illegal axis {n}")
    unless !seen.contains (i,digits,j) do throw (IO.userError s!"duplicate axis {n}")
    unless progress i digits j == (m,q) do throw (IO.userError s!"progress disagreement {n}: {i} {j} {w}")
    seen := seen.insert (i,digits,j)
    if q>0 then continued := continued+1
    if q>0 && digits.isEmpty then zero := zero+1
    n := n+1
  let expected := (List.range 42).foldl (fun n i => n + countMoves i 8) 0
  unless n=expected do throw (IO.userError s!"axis enumeration incomplete: {n} vs {expected}")
  IO.println s!"all {n} distinct legal axes, active prefixes and costs accepted; {continued} continued; {zero} zero-digit continued"

end Berstein.HazelBranchProgressReplay19
def main := Berstein.HazelBranchProgressReplay19.run
