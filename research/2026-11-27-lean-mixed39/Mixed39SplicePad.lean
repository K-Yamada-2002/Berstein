import Mixed39Guard

namespace Berstein.Mixed39.Splice
open Guard

def pad (outward : List Nat) : Nat :=
  if [2,1,3,1].isSuffixOf outward then 1 else 2

def separator : List Nat := List.replicate 5 2

def words : Nat → List (List Nat)
  | 0 => [[]]
  | n+1 => [1,2,3].flatMap (fun d => (words n).map (d :: ·))

def cutContexts : List (List Nat) :=
  ((List.range 5).flatMap words).filter (fun w => !(hasBan w))

def seam (a b : List Nat) : List Nat :=
  a ++ [pad a] ++ separator ++ [pad b] ++ b.reverse

/-- Exact replay of all legal contexts that can participate in a crossing ban. -/
theorem cut_count : cutContexts.length = 119 := by decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 12000000 in
theorem seam_checks :
    cutContexts.all (fun a => cutContexts.all (fun b => !(hasBan (seam a b)))) = true := by
  decide +kernel

theorem seam_context_legal {a b : List Nat} (ha : a ∈ cutContexts) (hb : b ∈ cutContexts) :
    hasBan (seam a b) = false := by
  have h := List.all_eq_true.mp (List.all_eq_true.mp seam_checks a ha) b hb
  simpa using h

end Berstein.Mixed39.Splice
#print axioms Berstein.Mixed39.Splice.seam_context_legal
