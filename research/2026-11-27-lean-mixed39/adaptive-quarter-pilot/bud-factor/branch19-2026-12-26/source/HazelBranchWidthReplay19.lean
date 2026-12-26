import HazelBranchWidth19

namespace Berstein.HazelBranchWidthReplay19
open Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelRankPilot (geometryCheck)

abbrev Key := Nat × Nat × Nat × List Nat

def run (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "usage branch-width-limits.tsv")
  let mut data : Std.HashMap Key Rat := {}
  let f ← IO.FS.Handle.mk path .read
  let mut n := 0
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let [t,b,i,w,a,c] := (line.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "invalid width line")
    let some t := t.toNat? | throw (IO.userError "target")
    let some b := b.toNat? | throw (IO.userError "other")
    let some i := i.toNat? | throw (IO.userError "origin")
    let some a := a.toNat? | throw (IO.userError "upper numerator")
    let some c := c.toNat? | throw (IO.userError "upper denominator")
    let w := w.toList.map (fun x => x.toNat-'0'.toNat)
    unless t<42 && b<42 && i<34 && 0<w.length && w.length≤6 &&
      w.all (fun d => 1≤d && d≤3) && 0<a && 0<c do
      throw (IO.userError "bad width datum")
    let key : Key := (t,b,i,w)
    unless !data.contains key do throw (IO.userError "duplicate width datum")
    data := data.insert key ((a:Rat)/c)
    n := n+1
  let bounds : WidthBounds := fun t b i w => (data[(t,b,i,w)]?).getD 0
  unless geometryCheck do throw (IO.userError "move geometry failed")
  IO.eprintln "all legal move geometry accepted"
  unless widthCheck bounds do throw (IO.userError "width bound failed")
  IO.eprintln s!"all short-move necessary width bounds accepted; {n} input records"
  unless longWidthCheck bounds do throw (IO.userError "long-move bound failed")
  IO.println "all length-one/two suffixes for long moves accepted"

end Berstein.HazelBranchWidthReplay19
def main := Berstein.HazelBranchWidthReplay19.run
