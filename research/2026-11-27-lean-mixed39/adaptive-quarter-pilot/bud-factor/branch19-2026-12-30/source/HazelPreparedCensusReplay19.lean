import HazelPreparedCensusCore19
import HazelBranchPackIO19

namespace Berstein.HazelPreparedCensusReplay19
open Berstein.HazelPreparedCensus19 Berstein.HazelSparseCensus19
open Berstein.HazelGroupedCensus19 Berstein.HazelFlagCensus19
open Berstein.HazelFlagHeight19 Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelBranchPackIO19 (liftE parseFirstLine)
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket

abbrev WKey := Nat × Nat × Nat × List Nat

def readWidth (path : String) : IO (Std.HashMap WKey Rat) := do
  let mut data : Std.HashMap WKey Rat := {}
  let f ← IO.FS.Handle.mk path .read
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let [t,b,i,w,a,c] := (line.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "invalid width line")
    let t ← liftE (parseNat t)
    let b ← liftE (parseNat b)
    let i ← liftE (parseNat i)
    let a ← liftE (parseNat a)
    let c ← liftE (parseNat c)
    let w := w.toList.map (fun x => x.toNat-'0'.toNat)
    unless t<42 && b<42 && i<34 && 0<w.length && w.length≤6 &&
      w.all (fun d => 1≤d && d≤3) && 0<a && 0<c do throw (IO.userError "bad width datum")
    let key : WKey := (t,b,i,w)
    unless !data.contains key do throw (IO.userError "duplicate width datum")
    data := data.insert key ((a:Rat)/c)
  pure data

def readFlags (path : String) : IO Flags := do
  let f ← IO.FS.Handle.mk path .read
  let hdr ← f.getLine
  let ns ← liftE (((hdr.trimAscii.toString.splitOn " ").filter (· != "")).mapM parseNat)
  unless ns.toArray==masks do throw (IO.userError "flag mask")
  let mut flags : Flags := Array.replicate rowCount []
  let mut n := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let [id,z,side,s,origin,w] := (raw.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "flag record")
    let id ← liftE (parseNat id)
    let z ← liftE (parseNat z)
    let side ← liftE (parseNat side)
    let s ← liftE (parseNat s)
    let origin ← liftE (parseNat origin)
    unless id<rowCount && z<208 && side≤1 && s≤6 do throw (IO.userError "bad flag")
    let w := if w="-" then [] else w.toList.map (fun c => c.toNat-'0'.toNat)
    unless w.all (fun d => 1≤d && d≤3) do throw (IO.userError "flag digits")
    let flag : Flag := ⟨z,side=1,s,origin,w⟩
    unless !(flags[id]!.contains flag) do throw (IO.userError "duplicate flag")
    flags := flags.modify id (fun fs => flag::fs)
    n := n+1
  unless n=106158 do throw (IO.userError "expected all 106158 flags")
  pure flags


/-- Cache each other-arm language just once and each known coordinate
once per cut candidate. The separately checked preparedCoverageCheck
requires the reference exact value for every needed case. -/
def makePreparedGroups (bounds : WidthBounds) : Std.HashMap (Nat × Nat) (List PreparedCase) := Id.run do
  let mut g : Std.HashMap (Nat × Nat) (List PreparedCase) := {}
  let cache := (List.range 42).toArray.map otherBounds
  for c in cutCandidates do
    let known := coordinateBox c.landing c.remain c.last
    for other in List.range 42 do
      let others := cache[other]!
      let width := bounds c.landing other c.origin (c.word.take c.s)
      for side in [false,true] do
        for flip in [false,true] do
          let v : GroupCase := ⟨c,other,side,flip⟩
          let key := (c.rankTest,v.index)
          let w : PreparedCase := ⟨v,known,others,width⟩
          g := g.insert key (w::(g[key]?).getD [])
  return g

def run (args : List String) : IO Unit := do
  let [widthPath,flagPath,resPath,mode] := args |
    throw (IO.userError "usage: width flags residual-file full|sample")
  unless ["full","sample"].contains mode do throw (IO.userError "bad mode")
  IO.eprintln "prepared sparse checker started"
  let data ← readWidth widthPath
  IO.eprintln s!"width entries {data.size}"
  let rawBounds : WidthBounds := fun t b i w => (data[(t,b,i,w)]?).getD 0
  let bounds : WidthBounds := fun t b i w => if w.length≤6 then rawBounds t b i w else 0
  let flags ← readFlags flagPath
  IO.eprintln "all fixed flags parsed"
  let g := makePreparedGroups bounds
  IO.eprintln s!"generated {g.size} groups"
  let groups : PreparedGroups := fun r index => (g[(r,index)]?).getD []
  unless preparedCoverageCheck bounds groups do throw (IO.userError "group completeness")
  IO.eprintln s!"group completeness accepted, {g.size} groups"
  let f ← IO.FS.Handle.mk resPath .read
  let mut previous : Option (Nat × Nat) := none
  let mut records := 0
  let mut nonemptyGroup := 0
  let mut atoms := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let (r,id,runs) ← liftE (parseFirstLine raw.trimAscii.toString)
    unless 5≤r && r≤19 && id<rowCount && !runs.isEmpty do
      throw (IO.userError "residual identity")
    if let some (a,b) := previous then
      unless a < r || (a=r && b < id) do throw (IO.userError "residual order")
    previous := some (r,id)
    let record : ResidualRecord := ⟨r,id,runs⟩
    unless preparedRowCheck flags groups record do
      throw (IO.userError s!"sparse row rejected {r} {id}")
    records := records+1
    if !(groups r (id/419)).isEmpty then
      nonemptyGroup := nonemptyGroup+1
      atoms := atoms+runs.foldl (fun n (a,b) => n+b-a) 0
    if records%10000==0 then
      IO.eprintln s!"prepared sparse prefix {records}, candidate rows {nonemptyGroup}"
  if mode=="full" then
    unless records=2134049 do throw (IO.userError "full mode requires the complete pinned residual record count")
  IO.println s!"prepared sparse {mode}: {records} records, {nonemptyGroup} nonempty groups, {atoms} atoms in these rows; group completeness and exact selected sparse-row predicates accepted"

end Berstein.HazelPreparedCensusReplay19
def main := Berstein.HazelPreparedCensusReplay19.run
