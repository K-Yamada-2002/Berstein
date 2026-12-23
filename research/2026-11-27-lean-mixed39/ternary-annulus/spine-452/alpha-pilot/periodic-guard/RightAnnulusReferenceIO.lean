import RightAnnulusReference1
import RightAnnulusReference2
import RightAnnulusReference3
import RightAnnulusReference4
import RightAnnulusReference5
import RightAnnulusTemplates

open Berstein.ProtectedRightGuard Berstein.RightAnnulusReference Berstein.RightAnnulusWindow
open Berstein.GuardCases

def main : IO Unit := do
  for (z, n) in [pack1,pack2,pack3,pack4,pack5].zipIdx do
    unless z.length = 45 do throw (IO.userError "bad reference count")
    unless z.all (fun a => checkAll a.1 a.2) do
      throw (IO.userError s!"guard reference n = {n+1} rejected")
    unless templates.length = 45 && (templates.zip z).all (fun (T,p,_) =>
      let q := T.profile (n+1) (452078001/100000000)
      q.leftRoot == p.leftRoot && q.rightRoot == p.rightRoot && q.bans == p.bans && q.cap == p.cap)
      do throw (IO.userError s!"annulus reference {n+1} disagrees with source templates")
    let count := z.foldl (fun t x => t+x.2.length) 0
    IO.println s!"annulus reference {n+1}: 45 roots, {count} pointed trees"
  let z := root5_0
  unless !checkAll z.1 (z.2.drop 1) do
    throw (IO.userError "omitted pointed window accepted")
  IO.println "removed required window rejected"
