import AdaptiveSample
import AdaptiveTransport

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 3000000
set_option linter.unnecessarySeqFocus false

def sampleShape : QBounds := ⟨dy 171481789765404, dy 174913296737097⟩
def sampleTails : Nat → QBounds
  | 0 => ⟨dy 75347266271381, dy 75347266271382⟩
  | 1 => ⟨dy 222038183080006, dy 222038183080007⟩
  | 2 => ⟨dy 157350728523567, dy 157350728523568⟩
  | 4 => ⟨dy 124276392647921, dy 124276392647922⟩
  | 7 => ⟨dy 195262834576529, dy 195262834576530⟩
  | 8 => ⟨dy 207081865468353, dy 207081865468354⟩
  | 9 => ⟨dy 215477122949499, dy 215477122949500⟩
  | 11 => ⟨dy 115286852675876, dy 115286852675877⟩
  | 12 => ⟨dy 119313270377720, dy 119313270377721⟩
  | 13 => ⟨dy 122046809351175, dy 122046809351176⟩
  | 26 => ⟨dy 219734767642568, dy 219734767642569⟩
  | 34 => ⟨dy 117733815217747, dy 117733815217748⟩
  | 76 => ⟨dy 220828946605326, dy 220828946605327⟩
  | _ => ⟨0, 1⟩
def sampleMoves : Nat → (Nat × Nat)
  | 0 => (0, 1)
  | 1 => (2, 1)
  | 5 => (7, 8)
  | 6 => (9, 1)
  | 8 => (11, 12)
  | 9 => (13, 4)
  | 25 => (34, 12)
  | 58 => (26, 76)
  | _ => (0, 0)

theorem sampleTails_lower (i : Nat) : 0 ≤ (sampleTails i).lo := by
  unfold sampleTails
  split <;> norm_num [dy, unit]

noncomputable def interp (F : Nat → ℝ) (i k : Nat) : ℝ :=
  let m := sampleMoves i
  (1-(k:ℝ)/64)*F m.1 + ((k:ℝ)/64)*F m.2

noncomputable def evalState0 (r : ℝ) (F G : Nat → ℝ) (l q k : Nat) : ℝ :=
  interp F l k + r * interp G q k

theorem eval_diff {r p q : ℝ} {F G : Nat → ℝ}
    {a b k c d j : Nat} (hr : 0 ≤ r)
    (hl : p ≤ interp F a k - interp F c j)
    (hq : q ≤ interp G b k - interp G d j) :
    p+r*q ≤ evalState0 r F G a b k - evalState0 r F G c d j := by
  unfold evalState0
  linarith [mul_le_mul_of_nonneg_left hq hr]

noncomputable def modelCoords (r : ℝ) (t : Nat → ℝ) : Nat → ℝ :=
  coord false r (t 0) ∘ t

private def term0 : List TransportTerm := [⟨0, 11, 7/16⟩, ⟨0, 12, 1/8⟩, ⟨1, 12, 7/16⟩]

private theorem t0 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (11128017950912) : ℝ) ≤ interp (modelCoords r t) 0 28 - interp (modelCoords r t) 8 36 := by
  have hv : dy (11128017950912) ≤ transportLower false sampleShape 0 sampleTails term0 := by decide +kernel
  have hw : ∀ k ∈ term0, 0 ≤ k.weight := by
    simp [term0] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term0 at hs
  have hlin (F : Nat → ℝ) : transportEval F term0 =
      interp F 0 28 - interp F 8 36 := by
    norm_num [term0, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (11128017950912) : ℝ) ≤ _).trans hs

private def term1 : List TransportTerm := [⟨0, 1, 1/8⟩]

private theorem t1 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-14404279797685) : ℝ) ≤ interp (modelCoords r t) 0 28 - interp (modelCoords r t) 0 36 := by
  have hv : dy (-14404279797685) ≤ transportLower false sampleShape 0 sampleTails term1 := by decide +kernel
  have hw : ∀ k ∈ term1, 0 ≤ k.weight := by
    simp [term1] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term1 at hs
  have hlin (F : Nat → ℝ) : transportEval F term1 =
      interp F 0 28 - interp F 0 36 := by
    norm_num [term1, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-14404279797685) : ℝ) ≤ _).trans hs

private def term2 : List TransportTerm := [⟨12, 11, 59/64⟩]

private theorem t2 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (3185833991298) : ℝ) ≤ interp (modelCoords r t) 8 63 - interp (modelCoords r t) 8 4 := by
  have hv : dy (3185833991298) ≤ transportLower false sampleShape 0 sampleTails term2 := by decide +kernel
  have hw : ∀ k ∈ term2, 0 ≤ k.weight := by
    simp [term2] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term2 at hs
  have hlin (F : Nat → ℝ) : transportEval F term2 =
      interp F 8 63 - interp F 8 4 := by
    norm_num [term2, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (3185833991298) : ℝ) ≤ _).trans hs

private def term3 : List TransportTerm := [⟨0, 2, 1/64⟩, ⟨1, 2, 59/64⟩]

private theorem t3 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (39291069229582) : ℝ) ≤ interp (modelCoords r t) 0 63 - interp (modelCoords r t) 1 4 := by
  have hv : dy (39291069229582) ≤ transportLower false sampleShape 0 sampleTails term3 := by decide +kernel
  have hw : ∀ k ∈ term3, 0 ≤ k.weight := by
    simp [term3] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term3 at hs
  have hlin (F : Nat → ℝ) : transportEval F term3 =
      interp F 0 63 - interp F 1 4 := by
    norm_num [term3, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (39291069229582) : ℝ) ≤ _).trans hs

private def term4 : List TransportTerm := [⟨11, 4, 1/32⟩, ⟨12, 4, 1/64⟩, ⟨12, 13, 61/64⟩]

private theorem t4 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-2521164168074) : ℝ) ≤ interp (modelCoords r t) 8 62 - interp (modelCoords r t) 9 3 := by
  have hv : dy (-2521164168074) ≤ transportLower false sampleShape 0 sampleTails term4 := by decide +kernel
  have hw : ∀ k ∈ term4, 0 ≤ k.weight := by
    simp [term4] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term4 at hs
  have hlin (F : Nat → ℝ) : transportEval F term4 =
      interp F 8 62 - interp F 9 3 := by
    norm_num [term4, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-2521164168074) : ℝ) ≤ _).trans hs

private def term5 : List TransportTerm := [⟨1, 2, 59/64⟩]

private theorem t5 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (40402731426341) : ℝ) ≤ interp (modelCoords r t) 1 62 - interp (modelCoords r t) 1 3 := by
  have hv : dy (40402731426341) ≤ transportLower false sampleShape 0 sampleTails term5 := by decide +kernel
  have hw : ∀ k ∈ term5, 0 ≤ k.weight := by
    simp [term5] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term5 at hs
  have hlin (F : Nat → ℝ) : transportEval F term5 =
      interp F 1 62 - interp F 1 3 := by
    norm_num [term5, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (40402731426341) : ℝ) ≤ _).trans hs

private def term6 : List TransportTerm := [⟨13, 0, 1/64⟩, ⟨4, 0, 17/32⟩, ⟨4, 1, 29/64⟩]

private theorem t6 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-7434102293314) : ℝ) ≤ interp (modelCoords r t) 9 63 - interp (modelCoords r t) 0 29 := by
  have hv : dy (-7434102293314) ≤ transportLower false sampleShape 0 sampleTails term6 := by decide +kernel
  have hw : ∀ k ∈ term6, 0 ≤ k.weight := by
    simp [term6] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term6 at hs
  have hlin (F : Nat → ℝ) : transportEval F term6 =
      interp F 9 63 - interp F 0 29 := by
    norm_num [term6, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-7434102293314) : ℝ) ≤ _).trans hs

private def term7 : List TransportTerm := [⟨2, 0, 1/64⟩, ⟨1, 0, 17/32⟩]

private theorem t7 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (62102925641137) : ℝ) ≤ interp (modelCoords r t) 1 63 - interp (modelCoords r t) 0 29 := by
  have hv : dy (62102925641137) ≤ transportLower false sampleShape 0 sampleTails term7 := by decide +kernel
  have hw : ∀ k ∈ term7, 0 ≤ k.weight := by
    simp [term7] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term7 at hs
  have hlin (F : Nat → ℝ) : transportEval F term7 =
      interp F 1 63 - interp F 0 29 := by
    norm_num [term7, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (62102925641137) : ℝ) ≤ _).trans hs

private def term8 : List TransportTerm := [⟨11, 4, 1/32⟩, ⟨12, 4, 29/64⟩, ⟨12, 13, 33/64⟩]

private theorem t8 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-3343718394523) : ℝ) ≤ interp (modelCoords r t) 8 62 - interp (modelCoords r t) 9 31 := by
  have hv : dy (-3343718394523) ≤ transportLower false sampleShape 0 sampleTails term8 := by decide +kernel
  have hw : ∀ k ∈ term8, 0 ≤ k.weight := by
    simp [term8] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term8 at hs
  have hlin (F : Nat → ℝ) : transportEval F term8 =
      interp F 8 62 - interp F 9 31 := by
    norm_num [term8, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-3343718394523) : ℝ) ≤ _).trans hs

private def term9 : List TransportTerm := [⟨1, 2, 31/64⟩]

private theorem t9 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (21228553800280) : ℝ) ≤ interp (modelCoords r t) 1 62 - interp (modelCoords r t) 1 31 := by
  have hv : dy (21228553800280) ≤ transportLower false sampleShape 0 sampleTails term9 := by decide +kernel
  have hw : ∀ k ∈ term9, 0 ≤ k.weight := by
    simp [term9] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term9 at hs
  have hlin (F : Nat → ℝ) : transportEval F term9 =
      interp F 1 62 - interp F 1 31 := by
    norm_num [term9, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (21228553800280) : ℝ) ≤ _).trans hs

private def term10 : List TransportTerm := [⟨13, 12, 1/2⟩, ⟨4, 12, 1/32⟩, ⟨4, 34, 15/32⟩]

private theorem t10 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (3888733780727) : ℝ) ≤ interp (modelCoords r t) 9 32 - interp (modelCoords r t) 25 34 := by
  have hv : dy (3888733780727) ≤ transportLower false sampleShape 0 sampleTails term10 := by decide +kernel
  have hw : ∀ k ∈ term10, 0 ≤ k.weight := by
    simp [term10] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term10 at hs
  have hlin (F : Nat → ℝ) : transportEval F term10 =
      interp F 9 32 - interp F 25 34 := by
    norm_num [term10, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (3888733780727) : ℝ) ≤ _).trans hs

private def term11 : List TransportTerm := [⟨2, 1, 1/32⟩]

private theorem t11 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-1377745555904) : ℝ) ≤ interp (modelCoords r t) 1 32 - interp (modelCoords r t) 1 34 := by
  have hv : dy (-1377745555904) ≤ transportLower false sampleShape 0 sampleTails term11 := by decide +kernel
  have hw : ∀ k ∈ term11, 0 ≤ k.weight := by
    simp [term11] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term11 at hs
  have hlin (F : Nat → ℝ) : transportEval F term11 =
      interp F 1 32 - interp F 1 34 := by
    norm_num [term11, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-1377745555904) : ℝ) ≤ _).trans hs

private def term12 : List TransportTerm := [⟨34, 4, 1/64⟩, ⟨34, 13, 1/64⟩, ⟨12, 13, 31/32⟩]

private theorem t12 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-2396436794169) : ℝ) ≤ interp (modelCoords r t) 25 62 - interp (modelCoords r t) 9 1 := by
  have hv : dy (-2396436794169) ≤ transportLower false sampleShape 0 sampleTails term12 := by decide +kernel
  have hw : ∀ k ∈ term12, 0 ≤ k.weight := by
    simp [term12] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term12 at hs
  have hlin (F : Nat → ℝ) : transportEval F term12 =
      interp F 25 62 - interp F 9 1 := by
    norm_num [term12, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-2396436794169) : ℝ) ≤ _).trans hs

private def term13 : List TransportTerm := [⟨2, 7, 1/32⟩, ⟨1, 7, 61/64⟩, ⟨1, 8, 1/64⟩]

private theorem t13 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (15585127751485) : ℝ) ≤ interp (modelCoords r t) 1 62 - interp (modelCoords r t) 5 1 := by
  have hv : dy (15585127751485) ≤ transportLower false sampleShape 0 sampleTails term13 := by decide +kernel
  have hw : ∀ k ∈ term13, 0 ≤ k.weight := by
    simp [term13] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term13 at hs
  have hlin (F : Nat → ℝ) : transportEval F term13 =
      interp F 1 62 - interp F 5 1 := by
    norm_num [term13, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (15585127751485) : ℝ) ≤ _).trans hs

private def term14 : List TransportTerm := [⟨13, 12, 35/64⟩, ⟨13, 11, 3/8⟩, ⟨4, 11, 5/64⟩]

private theorem t14 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (4030969389303) : ℝ) ≤ interp (modelCoords r t) 9 5 - interp (modelCoords r t) 8 35 := by
  have hv : dy (4030969389303) ≤ transportLower false sampleShape 0 sampleTails term14 := by decide +kernel
  have hw : ∀ k ∈ term14, 0 ≤ k.weight := by
    simp [term14] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term14 at hs
  have hlin (F : Nat → ℝ) : transportEval F term14 =
      interp F 9 5 - interp F 8 35 := by
    norm_num [term14, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (4030969389303) : ℝ) ≤ _).trans hs

private def term15 : List TransportTerm := [⟨7, 1, 35/64⟩, ⟨7, 9, 3/8⟩, ⟨8, 9, 5/64⟩]

private theorem t15 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-14737526713438) : ℝ) ≤ interp (modelCoords r t) 5 5 - interp (modelCoords r t) 6 35 := by
  have hv : dy (-14737526713438) ≤ transportLower false sampleShape 0 sampleTails term15 := by decide +kernel
  have hw : ∀ k ∈ term15, 0 ≤ k.weight := by
    simp [term15] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term15 at hs
  have hlin (F : Nat → ℝ) : transportEval F term15 =
      interp F 5 5 - interp F 6 35 := by
    norm_num [term15, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-14737526713438) : ℝ) ≤ _).trans hs

private def term16 : List TransportTerm := [⟨11, 34, 3/64⟩, ⟨12, 34, 5/64⟩]

private theorem t16 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (6493849481) : ℝ) ≤ interp (modelCoords r t) 8 61 - interp (modelCoords r t) 25 56 := by
  have hv : dy (6493849481) ≤ transportLower false sampleShape 0 sampleTails term16 := by decide +kernel
  have hw : ∀ k ∈ term16, 0 ≤ k.weight := by
    simp [term16] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term16 at hs
  have hlin (F : Nat → ℝ) : transportEval F term16 =
      interp F 8 61 - interp F 25 56 := by
    norm_num [term16, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (6493849481) : ℝ) ≤ _).trans hs

private def term17 : List TransportTerm := [⟨9, 26, 3/64⟩, ⟨1, 26, 5/64⟩, ⟨1, 76, 7/8⟩]

private theorem t17 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (635171767928) : ℝ) ≤ interp (modelCoords r t) 6 61 - interp (modelCoords r t) 58 56 := by
  have hv : dy (635171767928) ≤ transportLower false sampleShape 0 sampleTails term17 := by decide +kernel
  have hw : ∀ k ∈ term17, 0 ≤ k.weight := by
    simp [term17] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term17 at hs
  have hlin (F : Nat → ℝ) : transportEval F term17 =
      interp F 6 61 - interp F 58 56 := by
    norm_num [term17, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (635171767928) : ℝ) ≤ _).trans hs

private def term18 : List TransportTerm := [⟨34, 4, 1/64⟩, ⟨12, 4, 5/64⟩, ⟨12, 13, 29/32⟩]

private theorem t18 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-2522176800681) : ℝ) ≤ interp (modelCoords r t) 25 63 - interp (modelCoords r t) 9 6 := by
  have hv : dy (-2522176800681) ≤ transportLower false sampleShape 0 sampleTails term18 := by decide +kernel
  have hw : ∀ k ∈ term18, 0 ≤ k.weight := by
    simp [term18] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term18 at hs
  have hlin (F : Nat → ℝ) : transportEval F term18 =
      interp F 25 63 - interp F 9 6 := by
    norm_num [term18, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-2522176800681) : ℝ) ≤ _).trans hs

private def term19 : List TransportTerm := [⟨26, 8, 1/64⟩, ⟨76, 8, 5/64⟩, ⟨76, 7, 29/32⟩]

private theorem t19 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (15604265552964) : ℝ) ≤ interp (modelCoords r t) 58 63 - interp (modelCoords r t) 5 6 := by
  have hv : dy (15604265552964) ≤ transportLower false sampleShape 0 sampleTails term19 := by decide +kernel
  have hw : ∀ k ∈ term19, 0 ≤ k.weight := by
    simp [term19] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term19 at hs
  have hlin (F : Nat → ℝ) : transportEval F term19 =
      interp F 58 63 - interp F 5 6 := by
    norm_num [term19, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (15604265552964) : ℝ) ≤ _).trans hs

private def term20 : List TransportTerm := [⟨13, 0, 3/64⟩, ⟨4, 0, 1/2⟩, ⟨4, 1, 29/64⟩]

private theorem t20 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (-7492691788999) : ℝ) ≤ interp (modelCoords r t) 9 61 - interp (modelCoords r t) 0 29 := by
  have hv : dy (-7492691788999) ≤ transportLower false sampleShape 0 sampleTails term20 := by decide +kernel
  have hw : ∀ k ∈ term20, 0 ≤ k.weight := by
    simp [term20] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term20 at hs
  have hlin (F : Nat → ℝ) : transportEval F term20 =
      interp F 9 61 - interp F 0 29 := by
    norm_num [term20, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (-7492691788999) : ℝ) ≤ _).trans hs

private def term21 : List TransportTerm := [⟨7, 0, 3/64⟩, ⟨8, 0, 1/2⟩, ⟨8, 1, 29/64⟩]

private theorem t21 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (53026659311400) : ℝ) ≤ interp (modelCoords r t) 5 61 - interp (modelCoords r t) 0 29 := by
  have hv : dy (53026659311400) ≤ transportLower false sampleShape 0 sampleTails term21 := by decide +kernel
  have hw : ∀ k ∈ term21, 0 ≤ k.weight := by
    simp [term21] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term21 at hs
  have hlin (F : Nat → ℝ) : transportEval F term21 =
      interp F 5 61 - interp F 0 29 := by
    norm_num [term21, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (53026659311400) : ℝ) ≤ _).trans hs

private def term22 : List TransportTerm := [⟨11, 34, 1/32⟩, ⟨12, 34, 7/16⟩]

private theorem t22 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (524569461447) : ℝ) ≤ interp (modelCoords r t) 8 62 - interp (modelCoords r t) 25 34 := by
  have hv : dy (524569461447) ≤ transportLower false sampleShape 0 sampleTails term22 := by decide +kernel
  have hw : ∀ k ∈ term22, 0 ≤ k.weight := by
    simp [term22] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term22 at hs
  have hlin (F : Nat → ℝ) : transportEval F term22 =
      interp F 8 62 - interp F 25 34 := by
    norm_num [term22, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (524569461447) : ℝ) ≤ _).trans hs

private def term23 : List TransportTerm := [⟨1, 2, 7/16⟩]

private theorem t23 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (19174177626060) : ℝ) ≤ interp (modelCoords r t) 1 62 - interp (modelCoords r t) 1 34 := by
  have hv : dy (19174177626060) ≤ transportLower false sampleShape 0 sampleTails term23 := by decide +kernel
  have hw : ∀ k ∈ term23, 0 ≤ k.weight := by
    simp [term23] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term23 at hs
  have hlin (F : Nat → ℝ) : transportEval F term23 =
      interp F 1 62 - interp F 1 34 := by
    norm_num [term23, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (19174177626060) : ℝ) ≤ _).trans hs

private def term24 : List TransportTerm := [⟨11, 34, 1/64⟩, ⟨12, 34, 29/64⟩]

private theorem t24 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (578647031813) : ℝ) ≤ interp (modelCoords r t) 8 63 - interp (modelCoords r t) 25 34 := by
  have hv : dy (578647031813) ≤ transportLower false sampleShape 0 sampleTails term24 := by decide +kernel
  have hw : ∀ k ∈ term24, 0 ≤ k.weight := by
    simp [term24] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term24 at hs
  have hlin (F : Nat → ℝ) : transportEval F term24 =
      interp F 8 63 - interp F 25 34 := by
    norm_num [term24, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (578647031813) : ℝ) ≤ _).trans hs

private def term25 : List TransportTerm := [⟨1, 2, 29/64⟩]

private theorem t25 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (19858969684133) : ℝ) ≤ interp (modelCoords r t) 1 63 - interp (modelCoords r t) 1 34 := by
  have hv : dy (19858969684133) ≤ transportLower false sampleShape 0 sampleTails term25 := by decide +kernel
  have hw : ∀ k ∈ term25, 0 ≤ k.weight := by
    simp [term25] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term25 at hs
  have hlin (F : Nat → ℝ) : transportEval F term25 =
      interp F 1 63 - interp F 1 34 := by
    norm_num [term25, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (19858969684133) : ℝ) ≤ _).trans hs

private def term26 : List TransportTerm := [⟨2, 7, 1/64⟩, ⟨1, 7, 57/64⟩, ⟨1, 8, 3/32⟩]

private theorem t26 {r : ℝ} {t : Nat → ℝ} (hr : sampleShape.mem r)
    (ht : ∀ i, (sampleTails i).mem (t i)) :
    (dy (15669831196339) : ℝ) ≤ interp (modelCoords r t) 1 63 - interp (modelCoords r t) 5 6 := by
  have hv : dy (15669831196339) ≤ transportLower false sampleShape 0 sampleTails term26 := by decide +kernel
  have hw : ∀ k ∈ term26, 0 ≤ k.weight := by
    simp [term26] <;> norm_num
  have hs := transport_sound (parity := false) (a := 0) hr
    (by decide +kernel) ht sampleTails_lower hw
  change (_ : ℝ) ≤ transportEval (modelCoords r t) term26 at hs
  have hlin (F : Nat → ℝ) : transportEval F term26 =
      interp F 1 63 - interp F 5 6 := by
    norm_num [term26, transportEval, interp, sampleMoves] <;> ring
  rw [hlin] at hs
  exact (by exact_mod_cast hv : (dy (15669831196339) : ℝ) ≤ _).trans hs

theorem sampleState0_local (p : Piece) (hp : p ∈ samples) {lambda l r : ℝ}
    (hRatio : 0 ≤ lambda) (hl : sampleShape.mem l) (hr : sampleShape.mem r)
    {X Y : Nat → ℝ} (hX : ∀ i, (sampleTails i).mem (X i))
    (hY : ∀ i, (sampleTails i).mem (Y i)) :
    let f := evalState0 lambda (modelCoords l X) (modelCoords r Y)
    localBounds (f 0 0 28) (f 0 0 29) (p.hops.map (fun h => h.interval f)) p.bounds lambda := by
  have h : p = sample0 ∨ p = sample1 ∨ p = sample2 ∨ p = sample3 := by simpa [samples] using hp
  rcases h with rfl | rfl | rfl | rfl
  · refine ⟨?_, ⟨?_, ⟨?_, ?_ ⟩⟩⟩
    · exact eval_diff hRatio (t0 hl hX) (t1 hr hY)
    · exact eval_diff hRatio (t2 hl hX) (t3 hr hY)
    · exact eval_diff hRatio (t4 hl hX) (t5 hr hY)
    · exact eval_diff hRatio (t6 hl hX) (t7 hr hY)
  · refine ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ?_ ⟩⟩⟩⟩⟩⟩⟩⟩
    · exact eval_diff hRatio (t0 hl hX) (t1 hr hY)
    · exact eval_diff hRatio (t2 hl hX) (t3 hr hY)
    · exact eval_diff hRatio (t8 hl hX) (t9 hr hY)
    · exact eval_diff hRatio (t10 hl hX) (t11 hr hY)
    · exact eval_diff hRatio (t12 hl hX) (t13 hr hY)
    · exact eval_diff hRatio (t14 hl hX) (t15 hr hY)
    · exact eval_diff hRatio (t16 hl hX) (t17 hr hY)
    · exact eval_diff hRatio (t18 hl hX) (t19 hr hY)
    · exact eval_diff hRatio (t20 hl hX) (t21 hr hY)
  · refine ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ⟨?_, ?_ ⟩⟩⟩⟩⟩⟩⟩
    · exact eval_diff hRatio (t0 hl hX) (t1 hr hY)
    · exact eval_diff hRatio (t2 hl hX) (t3 hr hY)
    · exact eval_diff hRatio (t22 hl hX) (t23 hr hY)
    · exact eval_diff hRatio (t12 hl hX) (t13 hr hY)
    · exact eval_diff hRatio (t14 hl hX) (t15 hr hY)
    · exact eval_diff hRatio (t16 hl hX) (t17 hr hY)
    · exact eval_diff hRatio (t18 hl hX) (t19 hr hY)
    · exact eval_diff hRatio (t20 hl hX) (t21 hr hY)
  · refine ⟨?_, ⟨?_, ⟨?_, ⟨?_, ?_ ⟩⟩⟩⟩
    · exact eval_diff hRatio (t0 hl hX) (t1 hr hY)
    · exact eval_diff hRatio (t2 hl hX) (t3 hr hY)
    · exact eval_diff hRatio (t24 hl hX) (t25 hr hY)
    · exact eval_diff hRatio (t18 hl hX) (t26 hr hY)
    · exact eval_diff hRatio (t20 hl hX) (t21 hr hY)

#print axioms sampleState0_local
end Berstein.AdaptiveQuarter
