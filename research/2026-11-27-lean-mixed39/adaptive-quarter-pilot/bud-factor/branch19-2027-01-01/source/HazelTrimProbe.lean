import HazelRootedTrim19
open Berstein.HazelRootedTrim19 Berstein.HazelRootedShape19
open Berstein.AdaptiveHazelPacket
def showTrim (b : Bnd) : IO Unit := do
  match trimPrefix b 20 [] with
  | none => IO.println "NONE"
  | some q =>
    let k : Rat := 2^52
    IO.println s!"original {(b.1*k).floor} {(b.2*k).ceil}; trimmed {(q.1*k).floor} {(q.2*k).ceil}; width units {((q.2-q.1)*k).ceil}"
def main : IO Unit := do
  showTrim (332551774525/1099511627776, 681066034259353/2251799813685248)
  showTrim (831091266882233/2251799813685248, 831091266929827/2251799813685248)
  showTrim (1367614984659109/4503599627370496, 170951873090427/562949953421312)
  showTrim (1744811078610681/2251799813685248, 872405539344445/1125899906842624)
