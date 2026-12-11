import AnnulusStreamWindow

namespace Berstein.RightAnnulusWindow
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.ProtectedRightGuard

theorem match_prefixes (d : Streams) (r : Bool) (n j k : Int)
    (H : ∀ e : Int, -24 ≤ e → e ≤ 24 →
        stream d n (axis r (k+e)) = stream d 5 (axis r (j+e))) :
    stream d n (axis r k) = stream d 5 (axis r j) ∧
    pref (outwardLeft (stream d n) (axis r k)) 24 =
      pref (outwardLeft (stream d 5) (axis r j)) 24 ∧
    pref (outwardRight (stream d n) (axis r k)) 24 =
      pref (outwardRight (stream d 5) (axis r j)) 24 := by
  refine ⟨by simpa using H 0 (by norm_num) (by norm_num),?_,?_⟩
  · apply List.map_congr_left
    intro i hi
    have h := List.mem_range.mp hi
    cases r
    · have a := H ((i : Int)+1) (by omega) (by omega)
      change stream d n (axis false k - ((i : Int)+1)) =
          stream d 5 (axis false j - ((i : Int)+1))
      rw [show axis false k - ((i : Int)+1) = axis false (k + ((i : Int)+1)) by simp [axis]; omega,
          show axis false j - ((i : Int)+1) = axis false (j + ((i : Int)+1)) by simp [axis]; omega]
      exact a
    · have a := H (-((i : Int)+1)) (by omega) (by omega)
      change stream d n (axis true k - ((i : Int)+1)) =
          stream d 5 (axis true j - ((i : Int)+1))
      rw [show axis true k - ((i : Int)+1) = axis true (k - ((i : Int)+1)) by simp [axis]; omega,
          show axis true j - ((i : Int)+1) = axis true (j - ((i : Int)+1)) by simp [axis]; omega]
      exact a
  · apply List.map_congr_left
    intro i hi
    have h := List.mem_range.mp hi
    cases r
    · have a := H (-((i : Int)+1)) (by omega) (by omega)
      change stream d n (axis false k + ((i : Int)+1)) =
          stream d 5 (axis false j + ((i : Int)+1))
      rw [show axis false k + ((i : Int)+1) = axis false (k - ((i : Int)+1)) by simp [axis]; omega,
          show axis false j + ((i : Int)+1) = axis false (j - ((i : Int)+1)) by simp [axis]; omega]
      exact a
    · have a := H ((i : Int)+1) (by omega) (by omega)
      change stream d n (axis true k + ((i : Int)+1)) =
          stream d 5 (axis true j + ((i : Int)+1))
      rw [show axis true k + ((i : Int)+1) = axis true (k + ((i : Int)+1)) by simp [axis]; omega,
          show axis true j + ((i : Int)+1) = axis true (j + ((i : Int)+1)) by simp [axis]; omega]
      exact a

/-- Once the five-period reference is a legal continuation of its template,
all larger insertions reuse its same accepted tree comparisons. This is a
bound on the actual target heights with no error allowance, not an inclusion
of any annulus: root ratios, entry rows and the spectral splice are separate. -/
theorem all_periods_bound (d : Streams) (n : Int) (hn : 5 ≤ n)
    (L R L5 R5 : List Nat) (sL sR : Nat)
    (ln : (L.length : Int) = 15+12*n+sL) (rn : (R.length : Int) = 15+12*n+sR)
    (l5 : (L5.length : Int) = 75+sL) (r5 : (R5.length : Int) = 75+sR)
    (cap : ℚ) (xs : List (Int × String)) (pass5 : checkAll (mkProfile L5 R5 cap) xs = true)
    (ternary : ∀ i, (stream d n i).val ≤ 3)
    (fixed5 : ∀ j m, rootAt (mkProfile L5 R5 cap) j = some m → (stream d 5 j).val = m)
    (legal5 : NewBanFree (mkProfile L5 R5 cap) (fun j => (stream d 5 j).val))
    (legal : NewBanFree (mkProfile L R cap) (fun j => (stream d n j).val))
    (i : Int) (hi : i ≠ 0) :
    ((stream d n i).val : ℝ) + value 0 (outwardLeft (stream d n) i) +
      value 0 (outwardRight (stream d n) i) ≤ (cap : ℝ) := by
  have capbulk : (RightSpliceBulk.cap : ℝ) ≤ (cap : ℝ) := Rat.cast_le.mpr
    (of_decide_eq_true (Bool.and_eq_true_iff.mp pass5).1)
  by_cases h3 : (stream d n i).val = 3
  · rw [h3]
    by_cases far : i < -(L.length : Int)-3 ∨ (R.length : Int)+3 < i
    · exact (bulk L R cap (stream d n) i ternary h3 far legal).trans capbulk
    · obtain ⟨r,k,hk,ia⟩ : ∃ r : Bool, ∃ k : Int, 0 ≤ k ∧ i = axis r k := by
        by_cases p : 0 < i
        · exact ⟨true,i-1,by omega,by simp [axis]⟩
        · refine ⟨false,-i-1,by omega,?_⟩
          simp [axis]
      obtain ⟨j,hj,jn,W⟩ := signed_window d r n k hn hk
      obtain ⟨ce,lp,rp⟩ := match_prefixes d r n j k W
      have n0 : axis r j ≠ 0 := by cases r <;> simp [axis] <;> omega
      have nd : (stream d 5 (axis r j)).val = 3 := by
        rw [← ce,← ia,h3]
      have inNear : axis r j ∈ near (mkProfile L5 R5 cap) := by
        apply mem_near
        cases r
        · have ks : k ≤ 15+12*n+(sL : Int)+2 := by simp [axis] at ia; omega
          have jb := jn (sL : Int) (by omega) ks
          simp [axis,mkProfile]; omega
        · simp [axis,mkProfile]; omega
        cases r
        · simp [axis,mkProfile]; omega
        · have ks : k ≤ 15+12*n+(sR : Int)+2 := by simp [axis] at ia; omega
          have jb := jn (sR : Int) (by omega) ks
          simp [axis,mkProfile]; omega
      have skipoff := no_skip (mkProfile L5 R5 cap) (axis r j) _ nd n0 (fixed5 (axis r j))
      obtain ⟨t,ht⟩ := cert_near (mkProfile L5 R5 cap) xs pass5 _ inNear skipoff
      rw [ia]
      exact shift_tree (mkProfile L5 R5 cap) (stream d 5) (axis r j) nd fixed5 legal5 t ht
        _ _ (fun _ => ternary _) (fun _ => ternary _) lp rp
  · have h2 : (stream d n i).val ≤ 2 := by have h := ternary i; omega
    exact (RightSpliceBulk.center_small_bound (stream d n i) h2 _ _
      (fun _ => ternary _) (fun _ => ternary _)).trans capbulk

#print axioms match_prefixes
#print axioms all_periods_bound
end Berstein.RightAnnulusWindow
