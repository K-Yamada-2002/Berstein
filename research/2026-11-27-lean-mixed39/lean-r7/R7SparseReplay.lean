import SparseReplayInput
import SparseGrouped

open Berstein.GraphCertificate Berstein.SparseGraph Berstein.SparseReplayInput

def readInput (path : String) : IO Input := do
  let raw ← IO.FS.readFile path
  let words := (raw.splitToList Char.isWhitespace).filter (· != "")
  match parseInput.run ⟨words.toArray,0⟩ with
  | .error e => throw (IO.userError e)
  | .ok (I,_) => return I

def readCells (dir : String) (g : Nat) : IO (List Cell) := do
  let bytes ← IO.FS.readBinFile s!"{dir}/geometry_{g}.bin"
  match (parseGeometry g).run ⟨bytes,0⟩ with
  | .error e => throw (IO.userError e)
  | .ok (cs,_) => return cs

def checkScope (I : Input) (alive : ByteArray) (dir : String) (g0 g1 : Nat)
    (target : Option Nat) (grouped : Bool) : IO Unit := do
  let start ← IO.monoMsNow
  let mut n := 0
  let mut paths := 0
  for g in [g0:g1] do
    let cs ← readCells dir g
    let active := (List.range I.bins).filter fun k =>
      (List.range I.types).any (adopted I alive g k)
    if cs.map Cell.bin != active then
      throw (IO.userError s!"active-bin mismatch geometry={g}")
    let checker := if grouped then Berstein.SparseGrouped.checkCell else Berstein.SparseGraph.cell
    for c in cs do
      if (target.isNone || target == some c.bin) then
        if !(checker I alive g c) then
          throw (IO.userError s!"cell rejected, geometry={g}, bin={c.bin} relative to firstExponent")
        if target.isSome then
          let mut changed := false
          for v in c.vertices do
            let P := I.pairs[v.pair]?.getD default
            let Lt := (L I g).transitions[P.left]?.getD default
            let Rt := (R I g).transitions[P.right]?.getD default
            let d := Lt.state.toNat*I.states+Rt.state.toNat
            if d != g || v.first != c.bin then
              for ty in [:I.types] do
                if typeSelected v.typeMask ty then
                  let pos := (d*I.bins+v.first)*I.types+ty
                  unless alive[pos]?.getD 0 == 1 do
                    throw (IO.userError "bad fixture input")
                  if checker I (alive.set! pos 0) g c then
                    throw (IO.userError "corrupt child bit survived")
                  IO.println s!"rejected mutation: child geometry={d}, bin={v.first}, type={ty}"
                  changed := true
                  break
            if changed then break
          unless changed do throw (IO.userError "no child mutation case")
        n := n+1
        paths := paths+c.paths.length
    IO.println s!"accepted through {g}: {n} cells, {paths} adopted rows, elapsed_ms={(← IO.monoMsNow)-start}; grouped={grouped}"
    (← IO.getStdout).flush
  if n == 0 then throw (IO.userError "no tested cell")

def main (args : List String) : IO UInt32 := do
  try
    if args.length != 5 && args.length != 6 then
      throw (IO.userError "usage: input.dat adopted.bin tape_dir g_begin g_end [bin-index]")
    let I ← readInput args[0]!
    let A ← IO.FS.readBinFile args[1]!
    if A.size != I.states*I.states*I.bins*I.types || !(A.data.all (fun b => b == 0 || b == 1)) then
      throw (IO.userError "invalid bitmap bytes")
    let g0 := args[3]!.toNat?.getD (I.states*I.states)
    let g1 := args[4]!.toNat?.getD 0
    let k := (args[5]?).bind String.toNat?
    if !(g0 < g1 && g1 ≤ I.states*I.states) then throw (IO.userError "invalid scope")
    IO.println s!"preflight: {I.states} states, {I.extensions} extensions, {I.bins} ratio bins, {A.size} bitmap bytes"
    let grouped := (← IO.getEnv "R7_UNGROUPED").isNone
    checkScope I A args[2]! g0 g1 k grouped
    return 0
  catch e =>
    IO.eprintln s!"sparse replay: {e}"
    return 2
