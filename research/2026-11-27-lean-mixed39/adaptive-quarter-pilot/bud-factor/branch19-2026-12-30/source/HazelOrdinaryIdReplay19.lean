import HazelBranchPackIO19

/-! An independent Lean census of precisely those nonempty rows whose
canonical parent has zero monitor mask. It is the required ordinary
partition target, not a count inferred from the emitter. -/
namespace Berstein.HazelOrdinaryIdReplay19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19
open Berstein.HazelBranchPackIO19 (liftE)

def ordinaryEnumeration (rows : Rows) : List Nat :=
  (List.range rowCount).filter fun id =>
    !monitoredRow (canonicalRow rows id) && !(rows[id]?.getD []).isEmpty

def ordinaryEnumerationCheck (rows : Rows) (ids : List Nat) : Bool :=
  ids == ordinaryEnumeration rows

def run (args : List String) : IO Unit := do
  let [rowsPath,idsPath] := args | throw (IO.userError "usage: rows ordinary.ids")
  let rows ← liftE (parseRows (← IO.FS.readFile rowsPath))
  let ns ← liftE (((← IO.FS.readFile idsPath).splitOn "\n").filter (· != "") |>.mapM parseNat)
  unless ordinaryEnumerationCheck rows ns do throw (IO.userError "ordinary ID census mismatch")
  IO.println s!"ordinary exact full ID census accepted: {ns.length} rows"

end Berstein.HazelOrdinaryIdReplay19
def main := Berstein.HazelOrdinaryIdReplay19.run
