import TernaryAnnulusSeeds
import SparseReplayInput

namespace Berstein.TernaryAnnulus.Bands
open Berstein.GraphCertificate Berstein.SparseReplayInput

structure SeedRow where
  geometry : Nat
  exponent : Int
  band : Nat
  flat : Nat
  deriving Inhabited

def seedRows : List SeedRow := [
⟨347, -16, 27, 3124219⟩,
⟨438, 15, 26, 3943482⟩,
⟨448, -53, 25, 4031225⟩,
⟨718, 13, 22, 6461174⟩,
⟨718, 13, 24, 6461176⟩,
⟨403, 15, 3, 3628739⟩,
⟨403, 15, 5, 3628741⟩,
⟨283, -120, 2, 2545378⟩,
⟨283, -120, 4, 2545380⟩,
⟨403, 15, 27, 3628763⟩,
⟨403, 15, 28, 3628764⟩,
⟨279, 15, 4, 2513732⟩,
⟨279, 15, 6, 2513734⟩,
⟨399, -92, 28, 3589372⟩,
⟨399, -92, 30, 3589374⟩,
⟨287, -52, 25, 2583545⟩,
⟨279, 15, 29, 2513757⟩,
⟨495, 120, 8, 4459368⟩,
⟨225, -14, 5, 2027237⟩
]

def rowBit (A : ByteArray) (s : SeedRow) : Bool :=
  s.geometry < 900 && s.exponent ≥ -140 && s.exponent ≤ 140 && s.band < 32 &&
  s.flat == (s.geometry*281+(s.exponent+140).toNat)*32+s.band &&
  A[s.flat]?.getD 0 == 1

def allBits (A : ByteArray) : Bool :=
  A.size == 8092800 && seedRows.all (rowBit A)

theorem seed_active (A : ByteArray) (s : SeedRow) (hs : s ∈ seedRows)
    (ok : allBits A = true) :
    A[s.flat]?.getD 0 = 1 := by
  have H := List.all_eq_true.mp (Bool.and_eq_true_iff.mp ok).2 s hs
  exact beq_iff_eq.mp (Bool.and_eq_true_iff.mp H).2

end Berstein.TernaryAnnulus.Bands
open Berstein.TernaryAnnulus.Bands Berstein.SparseReplayInput

def bitMain (args : List String) : IO UInt32 := do
  if args.length != 2 then throw (IO.userError "usage: TernaryAnnulusBits GRAPH MASK")
  let words := (← IO.FS.readFile args[0]!).splitToList Char.isWhitespace
  let I ← match parseInput.run ⟨(words.filter (· != "")).toArray,0⟩ with
    | .ok (i,_) => pure i
    | .error e => throw (IO.userError e)
  unless I.states == 30 && I.bins == 281 && I.types == 32 do
    throw (IO.userError "wrong geometry sizes")
  let a ← IO.FS.readBinFile args[1]!
  unless allBits a do throw (IO.userError "a selected seed row is missing")
  if allBits (a.set! seedRows.head!.flat 0) then
    throw (IO.userError "erased seed row was not rejected")
  IO.println "length-four header and 30 state caches accepted; all 19 actual seed bits accepted, erased bit rejected"
  return 0
