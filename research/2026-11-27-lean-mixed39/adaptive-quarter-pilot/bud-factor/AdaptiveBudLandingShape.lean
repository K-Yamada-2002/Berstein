import AdaptiveBudTransfer

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

theorem edge_state {i d j : Nat} (h : edge i d = some j) :
    i < 15 ∧ d ∈ ([1,2,3] : List Nat) ∧ j < 15 ∧ sides[i]!.next[d-1]! = (j:Int) := by
  unfold edge at h
  split at h
  · rename_i hc
    injection h with hj
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hc
    obtain ⟨⟨⟨hi,hd1⟩,hd2⟩,hn⟩ := hc
    have hd : d ∈ ([1,2,3] : List Nat) := by simp; omega
    have H := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp all_shapes_checked i
      (List.mem_range.mpr hi))).1
    have hshape := List.all_eq_true.mp H d hd
    unfold shapeEdgeCheck at hshape
    dsimp only at hshape
    have hh : sides[i]!.next[d-1]! = (j:Int) := by omega
    rw [hh] at hshape
    simp at hshape
    rcases hshape with hbad|hshape
    · omega
    · exact ⟨hi,hd,hshape.1.1.1,hh⟩
  · contradiction

theorem walk_state {i j : Nat} {w : List Nat} (hi : i < 15)
    (hw : walk i w = some j) {r : ℝ} (hr : Encl sides[i]!.shape r) :
    j < 15 ∧ Encl sides[j]!.shape (wordImage w.reverse r) := by
  induction w generalizing i j r with
  | nil =>
    have h : i=j := Option.some.inj hw
    subst j
    exact ⟨hi,hr⟩
  | cons d w ih =>
    unfold walk at hw
    split at hw
    · rename_i h
      have he : edge i d = some sides[i]!.next[d-1]!.toNat := by
        unfold edge
        simp only [Bool.and_eq_true, decide_eq_true_eq] at h ⊢
        split
        · rfl
        · rename_i hn
          try simp only [Bool.and_eq_true, decide_eq_true_eq] at hn
          aesop
      obtain ⟨_,hd,hj,hv⟩ := edge_state he
      have hshape := shape_step hi hd hv hr
      have H := ih hj hw hshape
      have append_image (u v : List Nat) (x : ℝ) :
          wordImage (u++v) x = wordImage u (wordImage v x) := by
        induction u with
        | nil => rfl
        | cons a as ih => simp [wordImage,ih]
      simpa [List.reverse_cons,append_image,wordImage] using H
    · contradiction

theorem legal_shape {i j : Nat} {w : List Nat} (hi : i < 15)
    (hw : legal i w j = true) {r : ℝ} (hr : Encl sides[i]!.shape r) :
    Encl sides[j]!.shape (wordImage w.reverse r) := by
  unfold legal at hw
  split at hw
  · contradiction
  · rename_i k hk
    have H := walk_state hi hk hr
    simp only [Bool.or_eq_true, decide_eq_true_eq] at hw
    rcases hw with he|he
    · simpa [he] using H.2
    · exact shape_restrict H.1 he H.2

theorem actual_root_landing_shapes {d : Donor} (hd : d ∈ donors) :
    Encl sides[d.i]!.shape (wordImage d.left.reverse (18/41)) ∧
    Encl sides[d.j]!.shape (wordImage d.right.reverse (30/43)) := by
  have h := check_facts (List.all_eq_true.mp fourDonorsChecked d hd)
  exact ⟨legal_shape (by decide : 3 < 15) h.1 root_shapes.1,
    legal_shape (by decide : 4 < 15) h.2.1 root_shapes.2⟩

#print axioms legal_shape
#print axioms actual_root_landing_shapes
end Berstein.AdaptiveBudPacket
