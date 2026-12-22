import AdaptiveBudSound

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

def ShapeSubset (a b : Bnd) : Prop := b.1 ≤ a.1 ∧ a.2 ≤ b.2

theorem encl_mono {a b : Bnd} {x : ℝ} (h : ShapeSubset a b) (hx : Encl a x) :
    Encl b x := by
  have h1 : (b.1 : ℝ) ≤ a.1 := by exact_mod_cast h.1
  have h2 : (a.2 : ℝ) ≤ b.2 := by exact_mod_cast h.2
  exact ⟨h1.trans hx.1,hx.2.trans h2⟩

def shapeEdgeCheck (i d : Nat) : Bool :=
  let a := sides[i]!
  let j := a.next[d-1]!
  if j < 0 then true else
    let s := image [d] a.shape
    let t := sides[j.toNat]!.shape
    j < 15 && 0 ≤ a.shape.1 && t.1 ≤ s.1 && s.2 ≤ t.2

def shapeRestrictCheck (i : Nat) : Bool :=
  let a := sides[i]!
  let j := a.restrictTo
  if j < 0 then true else
    let t := sides[j.toNat]!
    j < 15 && t.shape.1 ≤ a.shape.1 && a.shape.2 ≤ t.shape.2 &&
    ([1,2,3] : List Nat).all (fun d => t.next[d-1]! < 0 || t.next[d-1]! = a.next[d-1]!) &&
    t.restrictTo < 0

theorem all_shapes_checked : (List.range 15).all (fun i =>
    ([1,2,3] : List Nat).all (shapeEdgeCheck i) && shapeRestrictCheck i) = true := by decide +kernel

theorem shape_step {i d j : Nat} (hi : i < 15) (hd : d ∈ ([1,2,3] : List Nat))
    (hj : sides[i]!.next[d-1]! = (j : Int)) {r : ℝ}
    (hr : Encl sides[i]!.shape r) :
    Encl sides[j]!.shape (1/((d:ℝ)+r)) := by
  have H := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp all_shapes_checked i
    (List.mem_range.mpr hi))).1
  have hc := List.all_eq_true.mp H d hd
  unfold shapeEdgeCheck at hc
  dsimp only at hc
  rw [hj] at hc
  simp at hc
  rcases hc with hbad|hc
  · omega
  obtain ⟨⟨⟨_,h0⟩,h1⟩,h2⟩ := hc
  have hd' : ∀ n ∈ [d], 0 < n := by
    intro n hn
    have hh : 0 < d := by simp at hd; omega
    simpa using (show 0 < n by simpa only [List.mem_singleton.mp hn] using hh)
  exact encl_mono ⟨by simpa using h1,by simpa using h2⟩ (image_encl [d] hr (by simpa using h0) hd')

theorem shape_restrict {i j : Nat} (hi : i < 15) (hj : sides[i]!.restrictTo = (j : Int))
    {r : ℝ} (hr : Encl sides[i]!.shape r) :
    Encl sides[j]!.shape r := by
  have hc := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp all_shapes_checked i
    (List.mem_range.mpr hi))).2
  unfold shapeRestrictCheck at hc
  dsimp only at hc
  rw [hj] at hc
  simp at hc
  rcases hc with hbad|hc
  · omega
  obtain ⟨⟨⟨⟨_,h1⟩,h2⟩,_⟩,_⟩ := hc
  exact encl_mono ⟨by simpa using h1,by simpa using h2⟩ hr

#print axioms all_shapes_checked
#print axioms shape_step
#print axioms shape_restrict
end Berstein.AdaptiveBudPacket
