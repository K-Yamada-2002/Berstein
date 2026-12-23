import W13BulkWitness
import W13GuardKernel0
import W13GuardKernel1
import W13GuardKernel2
import W13GuardKernel3
import W13GuardKernel4
namespace Berstein.GuardCases
open Berstein.Splice20
set_option maxRecDepth 6000
theorem w13_near_kernel :
    ((List.range 41).filter (· != 20)).all (fun i =>
      let k : Int := (i : Int)-20
      replay w13 (some k) (fixtureLookup w13Cases (some k))) = true := by
  apply List.all_eq_true.mpr
  intro i hi
  obtain ⟨h1,h2⟩ := List.mem_filter.mp hi
  have hlt := List.mem_range.mp h1
  have hne : i ≠ 20 := by simpa using h2
  have cases : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 ∨ i = 5 ∨ i = 6 ∨ i = 7 ∨ i = 8 ∨ i = 9 ∨ i = 10 ∨ i = 11 ∨ i = 12 ∨ i = 13 ∨ i = 14 ∨ i = 15 ∨ i = 16 ∨ i = 17 ∨ i = 18 ∨ i = 19 ∨ i = 20 ∨ i = 21 ∨ i = 22 ∨ i = 23 ∨ i = 24 ∨ i = 25 ∨ i = 26 ∨ i = 27 ∨ i = 28 ∨ i = 29 ∨ i = 30 ∨ i = 31 ∨ i = 32 ∨ i = 33 ∨ i = 34 ∨ i = 35 ∨ i = 36 ∨ i = 37 ∨ i = 38 ∨ i = 39 ∨ i = 40 := by omega
  rcases cases with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · have eq : ((0 : ℕ) : Int) - 20 = -20 := by decide
    rw [eq]; exact w13_kernel_m20
  · have eq : ((1 : ℕ) : Int) - 20 = -19 := by decide
    rw [eq]; exact w13_kernel_m19
  · have eq : ((2 : ℕ) : Int) - 20 = -18 := by decide
    rw [eq]; exact w13_kernel_m18
  · have eq : ((3 : ℕ) : Int) - 20 = -17 := by decide
    rw [eq]; exact w13_kernel_m17
  · have eq : ((4 : ℕ) : Int) - 20 = -16 := by decide
    rw [eq]; exact w13_kernel_m16
  · have eq : ((5 : ℕ) : Int) - 20 = -15 := by decide
    rw [eq]; exact w13_kernel_m15
  · have eq : ((6 : ℕ) : Int) - 20 = -14 := by decide
    rw [eq]; exact w13_kernel_m14
  · have eq : ((7 : ℕ) : Int) - 20 = -13 := by decide
    rw [eq]; exact w13_kernel_m13
  · have eq : ((8 : ℕ) : Int) - 20 = -12 := by decide
    rw [eq]; exact w13_kernel_m12
  · have eq : ((9 : ℕ) : Int) - 20 = -11 := by decide
    rw [eq]; exact w13_kernel_m11
  · have eq : ((10 : ℕ) : Int) - 20 = -10 := by decide
    rw [eq]; exact w13_kernel_m10
  · have eq : ((11 : ℕ) : Int) - 20 = -9 := by decide
    rw [eq]; exact w13_kernel_m9
  · have eq : ((12 : ℕ) : Int) - 20 = -8 := by decide
    rw [eq]; exact w13_kernel_m8
  · have eq : ((13 : ℕ) : Int) - 20 = -7 := by decide
    rw [eq]; exact w13_kernel_m7
  · have eq : ((14 : ℕ) : Int) - 20 = -6 := by decide
    rw [eq]; exact w13_kernel_m6
  · have eq : ((15 : ℕ) : Int) - 20 = -5 := by decide
    rw [eq]; exact w13_kernel_m5
  · have eq : ((16 : ℕ) : Int) - 20 = -4 := by decide
    rw [eq]; exact w13_kernel_m4
  · have eq : ((17 : ℕ) : Int) - 20 = -3 := by decide
    rw [eq]; exact w13_kernel_m3
  · have eq : ((18 : ℕ) : Int) - 20 = -2 := by decide
    rw [eq]; exact w13_kernel_m2
  · have eq : ((19 : ℕ) : Int) - 20 = -1 := by decide
    rw [eq]; exact w13_kernel_m1
  · contradiction
  · have eq : ((21 : ℕ) : Int) - 20 = 1 := by decide
    rw [eq]; exact w13_kernel_p1
  · have eq : ((22 : ℕ) : Int) - 20 = 2 := by decide
    rw [eq]; exact w13_kernel_p2
  · have eq : ((23 : ℕ) : Int) - 20 = 3 := by decide
    rw [eq]; exact w13_kernel_p3
  · have eq : ((24 : ℕ) : Int) - 20 = 4 := by decide
    rw [eq]; exact w13_kernel_p4
  · have eq : ((25 : ℕ) : Int) - 20 = 5 := by decide
    rw [eq]; exact w13_kernel_p5
  · have eq : ((26 : ℕ) : Int) - 20 = 6 := by decide
    rw [eq]; exact w13_kernel_p6
  · have eq : ((27 : ℕ) : Int) - 20 = 7 := by decide
    rw [eq]; exact w13_kernel_p7
  · have eq : ((28 : ℕ) : Int) - 20 = 8 := by decide
    rw [eq]; exact w13_kernel_p8
  · have eq : ((29 : ℕ) : Int) - 20 = 9 := by decide
    rw [eq]; exact w13_kernel_p9
  · have eq : ((30 : ℕ) : Int) - 20 = 10 := by decide
    rw [eq]; exact w13_kernel_p10
  · have eq : ((31 : ℕ) : Int) - 20 = 11 := by decide
    rw [eq]; exact w13_kernel_p11
  · have eq : ((32 : ℕ) : Int) - 20 = 12 := by decide
    rw [eq]; exact w13_kernel_p12
  · have eq : ((33 : ℕ) : Int) - 20 = 13 := by decide
    rw [eq]; exact w13_kernel_p13
  · have eq : ((34 : ℕ) : Int) - 20 = 14 := by decide
    rw [eq]; exact w13_kernel_p14
  · have eq : ((35 : ℕ) : Int) - 20 = 15 := by decide
    rw [eq]; exact w13_kernel_p15
  · have eq : ((36 : ℕ) : Int) - 20 = 16 := by decide
    rw [eq]; exact w13_kernel_p16
  · have eq : ((37 : ℕ) : Int) - 20 = 17 := by decide
    rw [eq]; exact w13_kernel_p17
  · have eq : ((38 : ℕ) : Int) - 20 = 18 := by decide
    rw [eq]; exact w13_kernel_p18
  · have eq : ((39 : ℕ) : Int) - 20 = 19 := by decide
    rw [eq]; exact w13_kernel_p19
  · have eq : ((40 : ℕ) : Int) - 20 = 20 := by decide
    rw [eq]; exact w13_kernel_p20
theorem w13_guard_receipts (k : Int) (hk : k ≠ 0) :
    ∃ enc, replay w13 (regionalCase k) enc = true := by
  by_cases hn : -20 ≤ k ∧ k ≤ 20
  · have hcast : (((k+20).toNat : ℕ) : Int) = k+20 := Int.toNat_of_nonneg (by omega)
    have hm : (k+20).toNat ∈ (List.range 41).filter (· != 20) :=
      List.mem_filter.mpr ⟨List.mem_range.mpr (by omega), by simp; omega⟩
    have hc := List.all_eq_true.mp w13_near_kernel (k+20).toNat hm
    rw [regionalCase,if_pos hn]
    exact ⟨fixtureLookup w13Cases (some k), by simpa [hcast] using hc⟩
  · rw [regionalCase,if_neg hn]
    exact Berstein.FastGuard.w13_bulk_witness

#print axioms w13_guard_receipts
end Berstein.GuardCases
