import HazelAuxDonorR13

/-! Diagnostic replay of ordinary donations recorded from an actual
R13 root row. The sparse supply mask contains exactly the referenced
rows of the public fixed mask, with all unlisted rows empty. This is
not a full coverage replay. -/
namespace Berstein.HazelAuxSampleReplayR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelAuxDonorR13
open Berstein.HazelAuxGraphR13

def liftE {α} (e : Except String α) : IO α := match e with
 | .ok x => pure x
 | .error e => throw (IO.userError e)

def readRows (p : String) : IO (Array (List (Nat × Nat))) := do
  let f ← IO.FS.Handle.mk p .read
  let mut rows := Array.replicate 2627968 []
  let mut prev : Option Nat := none
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let t := parseTokens raw.trimAscii.toString
    unless t.size>0 && t.size%2=1 do throw (IO.userError "sparse row")
    let i ← liftE (parseNat t[0]!)
    unless i<rows.size && (match prev with | none => true | some j => decide (j < i)) do throw (IO.userError "row order")
    prev := some i
    let mut r : List (Nat × Nat) := []
    for k in [:(t.size/2)] do
      let a ← liftE (parseNat t[2*k+1]!)
      let b ← liftE (parseNat t[2*k+2]!)
      unless a<b && b≤208 do throw (IO.userError "run")
      r := (a,b)::r
    rows := rows.set! i r.reverse
  pure rows

def run (args : List String) : IO Unit := do
  let [sparse,sample] := args | throw (IO.userError "usage: sparse sample")
  let rows ← readRows sparse
  let f ← IO.FS.Handle.mk sample .read
  let mut row : RowData := ⟨0,0,false,rows⟩
  let mut box : Box := ⟨(0,0),(0,0),(0,0)⟩
  let mut nb := 0
  let mut accepted := 0
  let mut rejected := 0
  let mut donations : List (Donated TraceDonor) := []
  let q : Rat := 1099511627776
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let t := parseTokens raw.trimAscii.toString
    match t[0]! with
    | "B" =>
      unless t.size=10 do throw (IO.userError "box")
      let i ← liftE (parseNat t[1]!)
      let j ← liftE (parseNat t[2]!)
      let s ← liftE (parseNat t[3]!)
      unless i<56 && j<56 && s≤1 do throw (IO.userError "bad box state")
      let bs ← liftE ((t.toList.drop 4).mapM parseNat)
      row := ⟨i,j,s=1,rows⟩
      box := ⟨(bs[0]!/q,bs[1]!/q),(bs[2]!/q,bs[3]!/q),(bs[4]!/q,bs[5]!/q)⟩
      nb := nb+1
    | "D" =>
      unless t.size=11 && nb>0 do throw (IO.userError "donation")
      let w ← liftE (parseWord t[1]!)
      let v ← liftE (parseWord t[2]!)
      let i ← liftE (parseNat t[3]!)
      let j ← liftE (parseNat t[4]!)
      let first ← liftE (parseInt t[5]!)
      let last ← liftE (parseInt t[6]!)
      let a ← liftE (parseNat t[7]!)
      let b ← liftE (parseNat t[8]!)
      let lo ← liftE (parseNat t[9]!)
      let hi ← liftE (parseNat t[10]!)
      let d : Donated TraceDonor := ⟨(lo/(208*q),hi/(208*q)),⟨w,v,i,j,first,last,(a,b)⟩⟩
      if checkAuxDonor row box d then
        accepted := accepted+1
        donations := d::donations
      else
        rejected := rejected+1
        IO.eprintln s!"REJECT {raw.trimAscii.toString}"
    | _ => throw (IO.userError "unexpected record")
  IO.println s!"R13 ordinary donation sample: boxes {nb}, accepted {accepted}, rejected {rejected}"
  unless nb=1 && row.i=16 && row.j=7 && !row.sign &&
      box.left=shape 16 && box.right=shape 7 && box.ratio=(cut (-16),cut (-15)) do
    throw (IO.userError "not complete canonical R13 row 757117")
  let need := canonicalNeed rows 757117
  unless need.length=5 do throw (IO.userError "not full root row")
  let closed := check (checkAuxDonor row) box need (.leaf donations)
  IO.println s!"R13 row 757117 full 187-atom local closure: {closed}"
  unless accepted>0 && closed do throw (IO.userError "sample incomplete")
end Berstein.HazelAuxSampleReplayR13

def main (args : List String) : IO Unit := Berstein.HazelAuxSampleReplayR13.run args
