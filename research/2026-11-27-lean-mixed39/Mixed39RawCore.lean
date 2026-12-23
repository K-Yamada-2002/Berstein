import Mixed39Shape
import Mixed39Cell4Actual

namespace Berstein.Mixed39.Raw
open HallRay.ContinuedFraction
open Berstein.Mixed39.Cell4 (box pq ternary_mem)

def reduceIdx (n : Nat) : Nat := if n < 10 then n else 10+(n-10)%8

def samples (a : Array Nat) (n : Nat) : PartialQuotient :=
  pq (a[reduceIdx n]?.getD 1)

def attach (w : List Nat) (p : Array Nat) (n : Nat) : PartialQuotient :=
  if n < w.length then pq (w[n]?.getD 1)
  else pq (p[(n-w.length)%8]?.getD 1)

theorem reduced_lt (n : Nat) : reduceIdx n < 18 := by
  unfold reduceIdx
  split <;> omega

theorem reduced_idem (n : Nat) : reduceIdx (reduceIdx n) = reduceIdx n := by
  unfold reduceIdx
  split <;> simp_all

theorem attach_reduce (w : List Nat) (p : Array Nat) (hw : w.length ≤ 10) (n : Nat) :
    attach w p n = attach w p (reduceIdx n) := by
  by_cases hn : n < 10
  · simp [reduceIdx, hn]
  · have h₁ : ¬ n < w.length := by omega
    have h₂ : ¬ (10+(n-10)%8) < w.length := by omega
    have he : (n-w.length)%8 = (10+(n-10)%8-w.length)%8 := by omega
    simp [attach, reduceIdx, hn, h₁, h₂, he]

def checkTransport (a : Array Nat) (w : List Nat) (p : Array Nat) : Bool :=
  w.length ≤ 10 && (List.range 18).all (fun k => decide (samples a k = attach w p k))

theorem matches_sound (a : Array Nat) (w : List Nat) (p : Array Nat)
    (h : checkTransport a w p = true) : samples a = attach w p := by
  have h' : w.length ≤ 10 ∧ (List.range 18).all (fun k => decide (samples a k = attach w p k)) = true := by
    simpa only [checkTransport,Bool.and_eq_true,decide_eq_true_eq] using h
  funext n
  have hs := of_decide_eq_true (List.all_eq_true.mp h'.2 _ (List.mem_range.mpr (reduced_lt n)))
  rw [attach_reduce w p h'.1 n, ← hs]
  simp [samples, reduced_idem]

def asWord (w : List Nat) : Word := w.map pq

theorem range_attach_prefix (w : List Nat) (p : Array Nat) :
    (List.range w.length).map (attach w p) = asWord w := by
  apply List.ext_getElem
  · simp [asWord]
  · intro i hl hr
    have hi : i < w.length := by simpa using hl
    simp [asWord, attach, hi]

theorem value_attach (w : List Nat) (p : Array Nat) :
    value 0 (attach w p) = tailMap (asWord w) (value 0 (attach [] p)) := by
  have he : (fun k => attach w p (w.length+k)) = attach [] p := by
    funext k
    have hk : ¬ w.length+k < w.length := by omega
    have he : w.length+k-w.length = k := by omega
    simp [attach,hk,he]
  rw [value_zero_eq_tailMap_prefix (attach w p) w.length, he, range_attach_prefix]

structure Label where
  digits : Array Nat
  lo : Nat
  hi : Nat

def code (a : Label) : QBounds :=
  ⟨(a.lo : ℚ)/281474976710656,(a.hi : ℚ)/281474976710656⟩

def crop (a : Label) : QBounds :=
  CFPrefixBounds.enclose ((List.range 28).map (samples a.digits)) box

def checkBox (a : Label) : Prop :=
  a.digits.toList.all (· ≤ 3) = true ∧
    (code a).lo ≤ (crop a).lo ∧ (crop a).hi ≤ (code a).hi

instance (a : Label) : Decidable (checkBox a) := by unfold checkBox; infer_instance

theorem samples_le (p : Array Nat) (hp : p.toList.all (· ≤ 3) = true) (n : Nat) :
    (samples p n).val ≤ 3 := by
  have hm : ∀ x ∈ p.toList, x ≤ 3 := by
    intro x hx
    exact of_decide_eq_true (List.all_eq_true.mp hp x hx)
  unfold samples pq
  simp only [Nat.max_le]
  refine ⟨?_, by decide⟩
  cases he : p[reduceIdx n]? with
  | none => decide
  | some v => exact hm v (Array.mem_def.mp (Array.mem_of_getElem? he))

noncomputable def actual (a : Label) : ℝ := value 0 (samples a.digits)

theorem box_sound (a : Label) (hc : checkBox a) : (code a).mem (actual a) := by
  have hv := CFPrefixBounds.value_sound (samples a.digits) 28 box (by norm_num [box])
    (ternary_mem (fun n => samples a.digits (28+n)) (fun n => samples_le _ hc.1 (28+n)))
  exact ⟨(by exact_mod_cast hc.2.1 : ((code a).lo : ℝ) ≤ (crop a).lo).trans hv.1,
    hv.2.trans (by exact_mod_cast hc.2.2)⟩

theorem label_transport (a : Label) (w : List Nat) (p : Array Nat)
    (h : checkTransport a.digits w p = true) :
    actual a = tailMap (asWord w) (value 0 (attach [] p)) := by
  unfold actual
  rw [matches_sound _ _ _ h, value_attach]

#print axioms label_transport
#print axioms box_sound
end Berstein.Mixed39.Raw
