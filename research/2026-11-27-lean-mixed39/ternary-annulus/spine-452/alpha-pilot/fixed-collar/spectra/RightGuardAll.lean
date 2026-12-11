import ProtectedRightGuard

namespace Berstein.ProtectedRightGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases

def near (p : Profile) : List Int :=
  (List.range (p.leftRoot.length + p.rightRoot.length + 7)).map
    fun j : Nat => (j : Int) - (p.leftRoot.length : Int) - 3

def skip (p : Profile) (k : Int) : Bool :=
  k == 0 || (match rootAt p k with | some d => d < 3 | none => false)

def checkAll (p : Profile) (cases : List (Int × String)) : Bool :=
  decide (RightSpliceBulk.cap ≤ p.cap) && (near p).all fun k =>
    skip p k || cases.any fun z => z.1 == k && replay p k z.2

theorem mem_near (p : Profile) (k : Int)
    (hl : -(p.leftRoot.length : Int) - 3 ≤ k)
    (hr : k ≤ (p.rightRoot.length : Int) + 3) : k ∈ near p := by
  let j : Nat := (k + (p.leftRoot.length : Int) + 3).toNat
  have hj : (j : Int) = k + (p.leftRoot.length : Int) + 3 :=
    Int.toNat_of_nonneg (by omega)
  exact List.mem_map.mpr ⟨j, List.mem_range.mpr (by omega), by omega⟩

theorem no_skip (p : Profile) (k : Int) (d : Nat) (he : d = 3) (hk : k ≠ 0)
    (fixed : ∀ e, rootAt p k = some e → d = e) : skip p k = false := by
  simp only [skip, beq_eq_false_iff_ne.mpr hk, Bool.false_or]
  cases h : rootAt p k with
  | none => rfl
  | some e => have ee := fixed e h; simp [← ee,he]

theorem cert_near (p : Profile) (xs : List (Int × String)) (pass : checkAll p xs = true)
    (k : Int) (hk : k ∈ near p) (sk : skip p k = false) :
    ∃ t : String, replay p k t = true := by
  have a := List.all_eq_true.mp (Bool.and_eq_true_iff.mp pass).2 k hk
  simp only [sk, Bool.false_or, List.any_eq_true, Bool.and_eq_true, beq_iff_eq] at a
  obtain ⟨⟨j,t⟩, _, jEq, valid⟩ := a
  exact ⟨t, jEq ▸ valid⟩

theorem all_noncentral (l r : List Nat) (c : ℚ) (xs : List (Int × String))
    (pass : checkAll (mkProfile l r c) xs = true) (s : Int → PartialQuotient)
    (hs : ∀ j, (s j).val ≤ 3)
    (fixed : ∀ j d, rootAt (mkProfile l r c) j = some d → (s j).val = d)
    (legal : NewBanFree (mkProfile l r c) (fun j => (s j).val))
    (k : Int) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k)
      ≤ (c : ℝ) := by
  have cp : (RightSpliceBulk.cap : ℝ) ≤ (c : ℝ) := Rat.cast_le.mpr
    (of_decide_eq_true (Bool.and_eq_true_iff.mp pass).1)
  by_cases h3 : (s k).val = 3
  · rw [h3]
    by_cases inside : -(l.length : Int) - 3 ≤ k ∧ k ≤ (r.length : Int) + 3
    · have h := mem_near (mkProfile l r c) k inside.1 inside.2
      have sk := no_skip (mkProfile l r c) k (s k).val h3 hk (fixed k)
      obtain ⟨t, ht⟩ := cert_near (mkProfile l r c) xs pass k h sk
      exact window_bound (mkProfile l r c) s k hs h3 fixed legal t ht
    · exact (bulk l r c s k hs h3 (by omega) legal).trans cp
  · have hs₂ : (s k).val ≤ 2 := by have q := hs k; omega
    exact (RightSpliceBulk.center_small_bound (s k) hs₂ _ _ (fun _ => hs _) (fun _ => hs _)).trans cp

#print axioms all_noncentral
end Berstein.ProtectedRightGuard
