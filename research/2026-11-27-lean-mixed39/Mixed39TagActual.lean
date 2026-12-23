import Mixed39TagTrace
import Mixed39TagTable
import Berstein.SemanticTransport
import Berstein.GraphCertificateFacts

namespace Berstein.Mixed39.TagActual
open HallRay.ContinuedFraction
open Berstein.Mixed39.TagTable
open Berstein.Mixed39.TagTrace

def asDigit (n : Nat) : PartialQuotient := ⟨max 1 n, le_max_left 1 n⟩

def periodic (w : List Nat) (i : Nat) : PartialQuotient :=
  asDigit (w[(i % 8) % w.length]?.getD 1)

def rowDigits (r : Row) := periodic r.period

def parentPeriod (r : Row) : List Nat :=
  ((rows.find? (fun s => s.tag == 1 && s.state == r.state)).map Row.period).getD []

def parentDigits (r : Row) := periodic (parentPeriod r)

def attach (w : List Nat) (s : Nat → PartialQuotient) (i : Nat) : PartialQuotient :=
  if i < w.length then asDigit (w[i]?.getD 1) else s (i - w.length)

def coeffsAgree (r : Row) : Prop :=
  let m := foldMatrix r.word
  mobiusCoeffs (r.word.map asDigit) = ⟨m.b,m.a,m.d,m.c⟩

instance (r : Row) : Decidable (coeffsAgree r) := inferInstanceAs (Decidable (_ = _))

def transportCheck (r : Row) : Bool :=
  (List.range (r.word.length + 8)).all
    (fun i => decide (attach r.word (rowDigits r) i = parentDigits r i))

def fixedCheck (r : Row) : Bool :=
  if (traceClass r.tag).isSome then
    decide (r.word.length % 8 = 0 ∨ r.period.length = 4 ∧ r.word.length % 4 = 0) &&
    decide (((List.range r.word.length).map (rowDigits r)) = r.word.map asDigit)
  else true

set_option maxHeartbeats 0 in
set_option maxRecDepth 8000 in
theorem actual_table_checked :
    rows.all (fun r => decide (coeffsAgree r) && transportCheck r && fixedCheck r) = true := by decide

theorem row_checks {r : Row} (hr : r ∈ rows) :
    coeffsAgree r ∧ transportCheck r = true ∧ fixedCheck r = true := by
  have h := List.all_eq_true.mp actual_table_checked r hr
  simp only [Bool.and_eq_true, decide_eq_true_eq] at h
  exact ⟨h.1.1,h.1.2,h.2⟩

theorem transport_digits {r : Row} (hr : r ∈ rows) (i : Nat) :
    attach r.word (rowDigits r) i = parentDigits r i := by
  have h := List.all_eq_true.mp (row_checks hr).2.1
  by_cases hi : i < r.word.length + 8
  · exact of_decide_eq_true (h i (List.mem_range.mpr hi))
  · let j := r.word.length + (i-r.word.length)%8
    have hj : j < r.word.length + 8 := by
      dsimp [j]
      exact Nat.add_lt_add_left (Nat.mod_lt _ (by decide)) _
    have hin : r.word.length ≤ i := by omega
    have hjn : r.word.length ≤ j := by dsimp [j]; omega
    have hsub : j - r.word.length = (i-r.word.length)%8 := by simp [j]
    have hm : i%8 = j%8 := by
      calc
        i%8 = (r.word.length + (i-r.word.length))%8 := by rw [Nat.add_sub_of_le hin]
        _ = j%8 := by simp [j, Nat.add_mod]
    have hjh := of_decide_eq_true (h j (List.mem_range.mpr hj))
    simpa only [attach, if_neg (not_lt.mpr hjn), if_neg (not_lt.mpr hin), rowDigits,
      parentDigits, periodic, hsub, Nat.mod_mod, ← hm] using hjh

theorem attach_prefix (w : List Nat) (s : Nat → PartialQuotient) :
    (List.range w.length).map (attach w s) = w.map asDigit := by
  apply List.ext_getElem
  · simp
  · intro i hl hr
    have hi : i < w.length := by simpa using hr
    simp [attach, hi]

noncomputable def anchor (r : Row) : ℝ := value 0 (rowDigits r)
noncomputable def parentAnchor (r : Row) : ℝ := value 0 (parentDigits r)

theorem transport_anchor {r : Row} (hr : r ∈ rows) :
    tailMap (r.word.map asDigit) (anchor r) = parentAnchor r := by
  have hs : (fun j => attach r.word (rowDigits r) (r.word.length + j)) = rowDigits r := by
    funext j
    simp [attach]
  unfold parentAnchor anchor
  rw [show parentDigits r = attach r.word (rowDigits r) from (funext (transport_digits hr)).symm,
    value_zero_eq_tailMap_prefix (attach r.word (rowDigits r)) r.word.length, hs, attach_prefix]

theorem fixed_anchor {r : Row} {k T : Nat} (hr : r ∈ rows)
    (ht : traceClass r.tag = some (k,T)) :
    tailMap (r.word.map asDigit) (anchor r) = anchor r := by
  have h := (row_checks hr).2.2
  simp only [fixedCheck, ht, Option.isSome_some, ↓reduceIte, Bool.and_eq_true,
    decide_eq_true_eq] at h
  have hs : (fun j => rowDigits r (r.word.length + j)) = rowDigits r := by
    funext j
    unfold rowDigits periodic
    have hm : ((r.word.length+j)%8)%r.period.length = (j%8)%r.period.length := by
      rcases h.1 with h8 | ⟨h4,h⟩
      · rw [Nat.add_mod, h8, Nat.zero_add, Nat.mod_mod]
      · rw [h4]
        have hm' (x : Nat) : x % 8 % 4 = x % 4 :=
          Nat.mod_mod_of_dvd x (by decide : 4 ∣ 8)
        rw [hm', hm', Nat.add_mod, h, Nat.zero_add, Nat.mod_mod]
    rw [hm]
  unfold anchor
  conv_rhs => rw [value_zero_eq_tailMap_prefix (rowDigits r) r.word.length, hs, h.2]

theorem anchor_nonneg (r : Row) : 0 ≤ anchor r := (value_zero_mem_Icc _).1
theorem parent_nonneg (r : Row) : 0 ≤ parentAnchor r := (value_zero_mem_Icc _).1

noncomputable def extDen (r : Row) : ℝ :=
  (foldMatrix r.word).c * anchor r + (foldMatrix r.word).d

theorem extDen_pos {r : Row} (hr : r ∈ rows) : 0 < extDen r := by
  have hc : (0:ℝ) < (mobiusCoeffs (r.word.map asDigit)).C :=
    by exact_mod_cast mobius_C_pos (r.word.map asDigit)
  have he := (row_checks hr).1
  unfold coeffsAgree at he
  rw [he] at hc
  simp only at hc
  unfold extDen
  exact add_pos_of_nonneg_of_pos (mul_nonneg (by positivity) (anchor_nonneg r)) hc

theorem relative_factor {r : Row} (hr : r ∈ rows) (u : Word) :
    Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
      Normalization.scale u (parentAnchor r) = 1 / (extDen r)^2 := by
  rw [GraphMeaning.scale_append_ratio _ _ (parent_nonneg r) (anchor_nonneg r)]
  have hm := (row_checks hr).1
  unfold coeffsAgree at hm
  rw [hm]
  have h := transport_anchor hr
  rw [tailMap_eq_mobius _ _ (anchor_nonneg r), hm] at h
  simp only at h ⊢
  unfold extDen
  have hD := ne_of_gt (extDen_pos hr)
  unfold extDen at hD
  have hP := ne_of_gt (Normalization.ratio_den_pos
    (denominatorRatio_mem_Icc u).1 (parent_nonneg r))
  have h' := anchored_scale_transport
    (a := ((foldMatrix r.word).a : ℝ)) (b := ((foldMatrix r.word).b : ℝ))
    (c := ((foldMatrix r.word).c : ℝ)) (d := ((foldMatrix r.word).d : ℝ))
    (r := denominatorRatio u) (x := parentAnchor r) (y := anchor r)
    (by simpa only [add_comm, mul_comm] using h) hD hP
  convert h' using 2; ring

theorem tag_den_eq {r s : Row} (hr : r ∈ rows) (hs : s ∈ rows)
    (htag : r.tag = s.tag) : extDen r = extDen s := by
  have H := classified_of_mem hr
  have K := classified_of_mem hs
  by_cases h1 : r.tag = 1
  · have h2 : s.tag = 1 := htag.symm.trans h1
    simp only [classified, if_pos h1] at H
    simp only [classified, if_pos h2] at K
    simp [extDen,H,K,foldMatrix]
  · have h2 : s.tag ≠ 1 := fun h => h1 (htag.trans h)
    cases ht : traceClass r.tag with
    | none =>
      have hk := same_syntactic_key hr hs htag h1 ht
      have hc := congrArg Prod.fst hk
      have hd := congrArg (fun k => k.2.1) hk
      have hp := congrArg (fun k => k.2.2.2) hk
      change (foldMatrix r.word).c = (foldMatrix s.word).c at hc
      change (foldMatrix r.word).d = (foldMatrix s.word).d at hd
      change r.period = s.period at hp
      unfold extDen anchor rowDigits
      rw [hc, hd, hp]
    | some kt =>
      obtain ⟨k,T⟩ := kt
      have ht' : traceClass s.tag = some (k,T) := by rw [← htag, ht]
      simp only [classified, if_neg h1, ht] at H
      simp only [classified, if_neg h2, ht'] at K
      obtain ⟨_,_,_, hdet, htr, hd⟩ := H
      obtain ⟨_,_,_, hDet, hTr, hD⟩ := K
      have hfix := fixed_anchor hr ht
      have hFix := fixed_anchor hs ht'
      have hm := (row_checks hr).1
      have hM := (row_checks hs).1
      unfold coeffsAgree at hm hM
      rw [tailMap_eq_mobius _ _ (anchor_nonneg r), hm] at hfix
      rw [tailMap_eq_mobius _ _ (anchor_nonneg s), hM] at hFix
      have Hd := extDen_pos hr
      have HD := extDen_pos hs
      unfold extDen at *
      apply same_fixed_denominator_of_trace
        (a := ((foldMatrix r.word).a : ℝ)) (b := ((foldMatrix r.word).b : ℝ))
        (A := ((foldMatrix s.word).a : ℝ)) (B := ((foldMatrix s.word).b : ℝ))
      · simpa [add_comm, mul_comm] using hfix
      · have he : ((foldMatrix r.word).a:ℝ)*(foldMatrix r.word).d =
            (foldMatrix r.word).b*(foldMatrix r.word).c + 1 := by exact_mod_cast hdet
        linarith
      · simpa [add_comm, mul_comm] using hFix
      · have he : ((foldMatrix s.word).a:ℝ)*(foldMatrix s.word).d =
            (foldMatrix s.word).b*(foldMatrix s.word).c + 1 := by exact_mod_cast hDet
        linarith
      · exact Hd
      · exact HD
      · have hd' : ((foldMatrix r.word).a:ℝ) < (foldMatrix r.word).d := by exact_mod_cast hd
        nlinarith [mul_nonneg (show 0 ≤ ((foldMatrix r.word).c:ℝ) by positivity) (anchor_nonneg r)]
      · have hD' : ((foldMatrix s.word).a:ℝ) < (foldMatrix s.word).d := by exact_mod_cast hD
        nlinarith [mul_nonneg (show 0 ≤ ((foldMatrix s.word).c:ℝ) by positivity) (anchor_nonneg s)]
      · exact_mod_cast htr.trans hTr.symm

/-- The equal-tag premise of mappedBinsCheck_cover is now semantic on the
decoded pinned tagged rows, for arbitrary actual parent prefixes. -/
theorem same_relative_factor {r s : Row} (hr : r ∈ rows) (hs : s ∈ rows)
    (htag : r.tag = s.tag) (u v : Word) :
    Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
      Normalization.scale u (parentAnchor r) =
    Normalization.scale (v ++ s.word.map asDigit) (anchor s) /
      Normalization.scale v (parentAnchor s) := by
  rw [relative_factor hr, relative_factor hs, tag_den_eq hr hs htag]

open Berstein.GraphCertificate in
/-- New mixed chart instance of the unchanged upstream bin-cover theorem.
The decoded row indices, input transitions, and derivative boxes must still
be related by the chart adapter. -/
theorem mapped_bins_for_tagged {r s : Row} (hr : r ∈ rows) (hs : s ∈ rows)
    (u v : Word) (input : Input) (bin : Nat) (left right : Transition)
    (vl : left.constant = r.tag) (vr : right.constant = s.tag) (vertex : Vertex)
    (hcheck : mappedBinsCheck input bin left right vertex = true)
    (hfirst : vertex.first ≤ vertex.last) (hlast : vertex.last < input.bins)
    (cut : Nat → ℝ) (hcut : ∀ k ≤ input.bins, (input.grid[k]?.getD default).mem (cut k))
    (S : ℝ) (hparent : cut bin ≤ S ∧ S ≤ cut (bin+1)) (hbin : bin < input.bins)
    (hdl : left.derivative.mem
      (Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
        Normalization.scale u (parentAnchor r)))
    (hdr : right.derivative.mem
      (Normalization.scale (v ++ s.word.map asDigit) (anchor s) /
        Normalization.scale v (parentAnchor s))) :
    let dl := Normalization.scale (u ++ r.word.map asDigit) (anchor r) /
      Normalization.scale u (parentAnchor r)
    let dr := Normalization.scale (v ++ s.word.map asDigit) (anchor s) /
      Normalization.scale v (parentAnchor s)
    ∃ k, vertex.first ≤ k ∧ k ≤ vertex.last ∧ cut k ≤ S*dr/dl ∧ S*dr/dl ≤ cut (k+1) := by
  dsimp only
  apply mappedBinsCheck_cover input bin left right vertex hcheck hfirst hlast cut hcut S _ _
    hparent hbin hdl hdr
  · exact div_pos (Normalization.scale_pos _ (anchor_nonneg r))
      (Normalization.scale_pos _ (parent_nonneg r))
  · intro _ h
    exact (same_relative_factor hr hs (vl.symm.trans (h.trans vr)) u v).symm

theorem rejects_wrong_anchor :
    transportCheck (⟨0,0,0,1,[],[],[1,2,3,1],281474976710656,281474976710656⟩ : Row) = false := by decide

#print axioms rejects_wrong_anchor
#print axioms mapped_bins_for_tagged
#print axioms actual_table_checked
#print axioms same_relative_factor
end Berstein.Mixed39.TagActual
