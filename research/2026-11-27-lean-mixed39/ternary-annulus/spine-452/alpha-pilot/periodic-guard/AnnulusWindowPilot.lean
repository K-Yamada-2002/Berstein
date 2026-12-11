import RightGuardAll

/-! An outward coordinate is measured from the start of the selected arm.
Tags < 15 include the marked center and any nearby positions on the
opposite arm. The last tag gives an index relative to the end of the
insertion so it preserves the suffix and each actual exterior-tail digit. -/
namespace Berstein.RightAnnulusWindow

def tag (n i : Int) : Int × Int :=
  if i < 15 then (0,i) else if i < 15+12*n then (1,(i-15)%12)
  else (2,i-15-12*n)

private theorem mod_shift (n i : Int) :
    (i-(12*n-60)-15) % 12 = (i-15) % 12 := by
  have t : i-(12*n-60)-15 = (i-15)+(5-n)*12 := by ring
  rw [t,Int.add_mul_emod_self_right]

private theorem mod_interior (k d : Int) :
    (24+(k-24-15)%12+d)%12 = (k+d-15)%12 := by
  rw [show 24+(k-24-15)%12+d = (k-24-15)%12+(24+d) by ring,
      Int.emod_add_emod,show k-24-15+(24+d) = k+d-15 by ring]

/-- For at least five periods, every 49-symbol window at an outward
nonnegative center uses exactly the same tags as a position in the
five-period reference. Emitted indices never move to the marked center.
If a center is within three positions of the end of the arm, the output
remains in the corresponding finite near region. -/
theorem five_period_window (n k : Int) (hn : 5 ≤ n) (hk : 0 ≤ k) :
    ∃ j : Int, 0 ≤ j ∧
      (∀ suffix : Int, 0 ≤ suffix → k ≤ 15+12*n+suffix+2 →
        j ≤ 75+suffix+2) ∧
      ∀ d : Int, -24 ≤ d → d ≤ 24 → tag n (k+d) = tag 5 (j+d) := by
  by_cases hL : k-24 < 15
  · refine ⟨k,hk,by omega,?_⟩
    intro d lo hi
    have H : k+d < 75 := by omega
    have H' : k+d < 15+12*n := by omega
    simp [tag,H,H']
  by_cases hR : 15+12*n ≤ k+24
  · let j := k-(12*n-60)
    have jL : 15 ≤ j-24 := by dsimp [j]; omega
    refine ⟨j,by omega,by dsimp [j]; omega,?_⟩
    intro d lo hi
    have D : ¬k+d < 15 := by omega
    have E : ¬j+d < 15 := by omega
    have eq : k+d < 15+12*n ↔ j+d < 75 := by dsimp [j]; omega
    have se : (j+d-15)%12 = (k+d-15)%12 := by
      simpa [j,sub_eq_add_neg,add_left_comm,add_assoc,add_comm] using mod_shift n (k+d)
    by_cases q : k+d < 15+12*n
    · have q' : j+d < 15+12*(5 : Int) := by have h := eq.mp q; omega
      simp only [tag,D,E,q,q',if_false,if_true,se]
    · have q' : ¬j+d < 15+12*(5 : Int) := by intro t; exact q (eq.mpr (by omega))
      simp only [tag,D,E,q,q',if_false]
      congr 1
      dsimp [j]
      omega
  · let a := (k-24-15)%12
    let j := 15+24+a
    have A : 0 ≤ a ∧ a < 12 := ⟨Int.emod_nonneg _ (by decide), Int.emod_lt_of_pos _ (by decide)⟩
    refine ⟨j,by dsimp [j]; omega,by dsimp [j]; omega,?_⟩
    intro d lo hi
    have qL : ¬k+d < 15 := by omega
    have qR : k+d < 15+12*n := by omega
    have rL : ¬j+d < 15 := by dsimp [j]; omega
    have rR : j+d < 15+12*(5 : Int) := by dsimp [j]; omega
    simp only [tag,qL,qR,rL,rR,if_false,if_true]
    congr 1
    have eq : j+d-15 = 24+(k-24-15)%12+d := by dsimp [j,a]; ring
    rw [eq,mod_interior]

#print axioms five_period_window
end Berstein.RightAnnulusWindow
