import HazelFlagCensus19
import HazelBranchPackIO19

namespace Berstein.HazelFlagReplay19
open Berstein.HazelFlagCensus19 Berstein.HazelFlagHeight19
open Berstein.HazelBranch19 Berstein.HazelMarkedWords35
open Berstein.HazelBranchPackIO19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket

abbrev WKey := Nat × Nat × Nat × List Nat
abbrev FKey := Nat × Nat × Nat × Nat × Nat × List Nat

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

def readFlags (path : String) (rows : Rows) : IO (Std.HashSet FKey × Std.HashSet (Nat × Nat)) := do
  let f ← IO.FS.Handle.mk path .read
  let header ← f.getLine
  let hdr ← liftE (((header.trimAscii.toString.splitOn " ").filter (· != "")).mapM parseNat)
  unless hdr.toArray==masks do throw (IO.userError "wrong branch monitor mask")
  let mut flags : Std.HashSet FKey := {}
  let mut extra : Std.HashSet (Nat × Nat) := {}
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let [i,z,side,s,origin,w] := (line.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "invalid flag")
    let i ← liftE (parseNat i)
    let z ← liftE (parseNat z)
    let side ← liftE (parseNat side)
    let s ← liftE (parseNat s)
    let origin ← liftE (parseNat origin)
    unless i<rowCount && i != 62405 && z<208 && side≤1 &&
      (rows[i]?.getD []).any (fun (a,b) => a≤z && z<b) do
      throw (IO.userError "flag outside original atom or on entry")
    if w="-" then
      unless side=0 && s=0 && origin=0 && !extra.contains (i,z) do
        throw (IO.userError "bad unconditional deletion")
      extra := extra.insert (i,z)
    else
      let w := w.toList.map (fun x => x.toNat-'0'.toNat)
      unless marks.contains (origin,w) && s≤6 do throw (IO.userError "foreign marked word")
      let key : FKey := (i,z,side,s,origin,w)
      unless !flags.contains key do throw (IO.userError "duplicate marked flag")
      flags := flags.insert key
  pure (flags,extra)

structure CandidateData where
  c : CutCandidate
  side : Bool
  flip : Bool
  other : Nat
  known : Bnd
  otherBoxes : List Bnd

def groups : Std.HashMap (Nat × Nat) (List CandidateData) := Id.run do
  let mut g : Std.HashMap (Nat × Nat) (List CandidateData) := {}
  let boxes := ((List.range 42).map otherBounds).toArray
  for c in cutCandidates do
    for side in [false,true] do
      for other in List.range 42 do
        for flip in [false,true] do
          let (i,j) := if side then (other,c.landing) else (c.landing,other)
          let index := (i*42+j)*2+(if flip then 1 else 0)
          let key := (c.rankTest,index)
          let datum : CandidateData := ⟨c,side,flip,other,coordinateBox c.landing c.remain c.last,boxes[other]!⟩
          g := g.insert key (datum :: (g[key]?).getD [])
  pure g

def axisGood (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  i<42 && j<42 && legal i w j && axisCheck i w j && decide (0≤sides[i]!.shape.1)

def flagGeometryCheck : Bool :=
  cutCandidates.all (fun c => axisGood c.landing c.remain c.last) &&
  (List.range 42).all (fun i =>
    (Berstein.HazelRankPilot.wordsExact 4).all (fun w =>
      match walk i w with | none => true | some j => axisGood i w j))

def run (args : List String) : IO Unit := do
  let [rowPath,resPath,widthPath,flagPath] := args |
    throw (IO.userError "usage: rows bres branch-width-limits.tsv full-flags.txt")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let data ← readWidth widthPath
  let bounds : WidthBounds := fun t b i w => (data[(t,b,i,w)]?).getD 0
  let (flags,extra) ← readFlags flagPath rows
  let mut unseen := flags
  let mut required : Std.HashSet FKey := {}
  unless flagGeometryCheck do throw (IO.userError "flag cylinder geometry")
  IO.eprintln s!"all marked-remainder and four-digit opposing geometry checks accepted, {cutCandidates.length} marked cuts"
  IO.eprintln s!"parsed {flags.size} marked flags, {extra.size} unconditional deletions"
  let f ← IO.FS.Handle.mk resPath .read
  let mut previous : Option (Nat × Nat) := none
  let mut records := 0
  let mut candidateRows := 0
  let mut candidateAtoms := 0
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let t := parseTokens line.trimAscii.toString
    unless t.size≥4 && t.size%2=0 do throw (IO.userError "bad residual record")
    let p ← liftE (parseNat t[0]!)
    let id ← liftE (parseNat t[1]!)
    unless 5≤p && p≤18 && id<rowCount do throw (IO.userError "residual identity")
    if let some (a,b) := previous then
      unless a < p || (a=p && b < id) do throw (IO.userError "residual order")
    previous := some (p,id)
    records := records+1
    let group := id/419
    let k : Int := (id%419:Int)-419
    let cs := (groups[(p,group)]?).getD []
    if cs.isEmpty then continue
    let mut runs : List (Nat × Nat) := []
    for u in List.range ((t.size-2)/2) do
      let a ← liftE (parseNat t[2*u+2]!)
      let b ← liftE (parseNat t[2*u+3]!)
      unless a<b && b≤208 do throw (IO.userError "residual band")
      runs := (a,b)::runs
    for datum in cs do
      let c := datum.c
      let possible := ratioPossible bounds c datum.other datum.side k
      let projections := if possible then datum.otherBoxes.map
        (fun o => orientedProjection datum.side datum.flip datum.known o (cut k) (cut (k+1))) else []
      if possible then candidateRows := candidateRows+1
      for (a,b) in runs do
        for z in List.range' a (b-a) do
          let key : FKey := (id,z,(if datum.side then 1 else 0),c.s,c.origin,c.word)
          if flags.contains key then unseen := unseen.erase key
          if possible then
            candidateAtoms := candidateAtoms+1
            if projections.any (fun q => atomIntersects q z) then
              unless flags.contains key do throw (IO.userError s!"missing necessary flag: {repr key}")
              required := required.insert key
    if records%100000=0 then IO.eprintln s!"read {records} residuals, required {required.size}"
  unless unseen.isEmpty do throw (IO.userError s!"{unseen.size} marked flags without residual witness")
  IO.println s!"complete residual census: {records} records, {candidateRows} width-compatible candidate rows, {candidateAtoms} atoms, {required.size} required flags all present; {flags.size-required.size} conservative extra marked flags; {extra.size} unconditional"
end Berstein.HazelFlagReplay19

def main := Berstein.HazelFlagReplay19.run
