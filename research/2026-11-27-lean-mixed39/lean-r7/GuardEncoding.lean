import FastGuardBase

namespace Berstein.FastGuard
open Berstein.GuardTree Berstein.GuardCases

def encode : GuardTree.Tree → List Char
  | .leaf => ['.']
  | .left a b c => 'L' :: encode a ++ encode b ++ encode c
  | .right a b c => 'R' :: encode a ++ encode b ++ encode c

def depth : GuardTree.Tree → Nat
  | .leaf => 1
  | .left a b c | .right a b c => 1 + max (depth a) (max (depth b) (depth c))

theorem parse_encoded (t : GuardTree.Tree) (fuel : Nat) (tail : List Char)
    (h : depth t ≤ fuel) : parse fuel (encode t ++ tail) = some (t,tail) := by
  induction t generalizing fuel tail with
  | leaf =>
      cases fuel with
      | zero => simp [depth] at h
      | succ n => rfl
  | left a b c ia ib ic =>
      cases fuel with
      | zero => simp [depth] at h
      | succ n =>
          simp only [depth,Nat.add_comm 1,Nat.add_le_add_iff_right,max_le_iff] at h
          rw [show encode (GuardTree.Tree.left a b c) ++ tail =
            'L' :: (encode a ++ (encode b ++ (encode c ++ tail))) by
              simp only [encode,List.cons_append,List.append_assoc]]
          change (do
            let x ← parse n (encode a ++ (encode b ++ (encode c ++ tail)))
            let y ← parse n x.2
            let z ← parse n y.2
            some (GuardTree.Tree.left x.1 y.1 z.1,z.2)) = _
          rw [ia n _ h.1]
          change (do
            let y ← parse n (encode b ++ (encode c ++ tail))
            let z ← parse n y.2
            some (GuardTree.Tree.left a y.1 z.1,z.2)) = _
          rw [ib n _ h.2.1]
          change (do
            let z ← parse n (encode c ++ tail)
            some (GuardTree.Tree.left a b z.1,z.2)) = _
          rw [ic n _ h.2.2]
          rfl
  | right a b c ia ib ic =>
      cases fuel with
      | zero => simp [depth] at h
      | succ n =>
          simp only [depth,Nat.add_comm 1,Nat.add_le_add_iff_right,max_le_iff] at h
          rw [show encode (GuardTree.Tree.right a b c) ++ tail =
            'R' :: (encode a ++ (encode b ++ (encode c ++ tail))) by
              simp only [encode,List.cons_append,List.append_assoc]]
          change (do
            let x ← parse n (encode a ++ (encode b ++ (encode c ++ tail)))
            let y ← parse n x.2
            let z ← parse n y.2
            some (GuardTree.Tree.right x.1 y.1 z.1,z.2)) = _
          rw [ia n _ h.1]
          change (do
            let y ← parse n (encode b ++ (encode c ++ tail))
            let z ← parse n y.2
            some (GuardTree.Tree.right a y.1 z.1,z.2)) = _
          rw [ib n _ h.2.1]
          change (do
            let z ← parse n (encode c ++ tail)
            some (GuardTree.Tree.right a b z.1,z.2)) = _
          rw [ic n _ h.2.2]
          rfl

theorem decode_encoded (t : GuardTree.Tree) (h : depth t ≤ 41) :
    decode (String.ofList (encode t)) = some t := by
  unfold decode
  have ht := parse_encoded t 41 [] h
  have hp : parse 41 (encode t) = some (t,[]) := by simpa using ht
  rw [String.toList_ofList,hp]

#print axioms decode_encoded
end Berstein.FastGuard
