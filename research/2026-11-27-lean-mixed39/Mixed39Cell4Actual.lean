import Mixed39Cell4
import Berstein.CFInvariant
import Berstein.CFPrefixBounds
import Berstein.GraphNumericSound

namespace Berstein.Mixed39.Cell4
open GraphCertificate HallRay.ContinuedFraction

def box : QBounds := ⟨1/4, 4/5⟩

def pq (n : Nat) : PartialQuotient := ⟨max n 1, by omega⟩

def periodic (a : Array Nat) (n : Nat) : PartialQuotient :=
  pq (a[n % a.size]?.getD 1)

def digits (i : Nat) (n : Nat) : PartialQuotient :=
  match i with
  | 0 => periodic #[3,1,2,1,3,1,1,1] n
  | 1 => periodic #[1,3,1,2,1,3,1,1] n
  | 2 => periodic #[1,1,3,1,2,1,3,1] n
  | 3 => periodic #[2,1,3,1,1,1,3,1] n
  | 4 => periodic #[2,3,1,3] n
  | 5 => if n = 0 then pq 3 else periodic #[3,1,3,2] (n - 1)
  | _ => periodic #[1,1,1,3,1,2,1,3] n

theorem periodic_le (a : Array Nat) (h : a.toList.all (· ≤ 3)) (n : Nat) :
    (periodic a n).val ≤ 3 := by
  have hm : ∀ x ∈ a.toList, x ≤ 3 := fun x hx => of_decide_eq_true (List.all_eq_true.mp h x hx)
  unfold periodic pq
  simp only [Nat.max_le]
  refine ⟨?_, by decide⟩
  cases he : a[n % a.size]? with
  | none => decide
  | some v =>
    exact hm v (Array.mem_def.mp (Array.mem_of_getElem? he))

theorem digits_le (i n : Nat) : (digits i n).val ≤ 3 := by
  unfold digits
  split
  all_goals first | exact periodic_le _ (by decide) _ | split <;> first | decide | exact periodic_le _ (by decide) _

theorem ternary_mem (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3) :
    box.mem (value 0 u) := by
  change (↑box.lo : ℝ) ≤ value 0 u ∧ value 0 u ≤ (↑box.hi : ℝ)
  norm_num [box]
  refine CFInvariant.value_mem (State := Unit) (fun _ => 1/4) (fun _ => 4/5)
    (fun _ d _ => d.val ≤ 3) (by intro; norm_num) (by intro; norm_num)
    (by intro; norm_num) ?_ (fun _ => ()) u hu
  intro _ d _ hd x hx
  have h1 : (1 : ℝ) ≤ d.val := by exact_mod_cast d.property
  have h3 : (d.val : ℝ) ≤ 3 := by exact_mod_cast hd
  change 1/4 ≤ x ∧ x ≤ 4/5 at hx
  change 1/4 ≤ 1 / ((d.val : ℝ) + x) ∧ 1 / ((d.val : ℝ) + x) ≤ 4/5
  exact ⟨one_div_le_one_div_of_le (by linarith [hx.1]) (by linarith [hx.2]),
    (one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 5/4)
      (by linarith [hx.1])).trans (by norm_num)⟩

noncomputable def raw (i : Nat) : ℝ := value 0 (digits i)

def calculated (i : Nat) : QBounds :=
  CFPrefixBounds.enclose ((List.range 28).map (digits i)) box

theorem raw_box (i : Nat) (hi : i < side.tails.size) :
    (side.tails[i]?.getD default).mem (raw i) := by
  have h := CFPrefixBounds.value_sound (digits i) 28 box (by decide +kernel)
    (ternary_mem (fun n => digits i (28+n)) (fun n => digits_le i (28+n)))
  have hcalc : ∀ k : Fin 7,
      (side.tails[k.val]?.getD default).lo ≤ (calculated k.val).lo ∧
      (calculated k.val).hi ≤ (side.tails[k.val]?.getD default).hi := by decide +kernel
  have hi' : i < 7 := by
    have hh : side.tails.size = 7 := by decide +kernel
    omega
  obtain ⟨hl, hr⟩ := hcalc ⟨i, hi'⟩
  exact ⟨(by exact_mod_cast hl : (↑(side.tails[i]?.getD default).lo : ℝ) ≤ ↑(calculated i).lo).trans h.1,
    h.2.trans (by exact_mod_cast hr)⟩

def root : Word := [pq 1, pq 2, pq 1, pq 1]

noncomputable def z (i : Nat) : ℝ :=
  tailMap root (raw i) / Normalization.scale root (raw side.anchor)

theorem real_deltas : ∀ i < side.tails.size, ∀ j < side.tails.size,
    (side.delta i j).mem (z i - z j) := by
  refine checkPrepared_actual_differences side root raw (by decide +kernel)
    (by decide +kernel) ?_ (by decide +kernel) raw_box ?_ ?_
  · have h : denominatorRatio root = (4/7 : ℝ) := by
      have hc : (mobiusCoeffs root).C = 7 := rfl
      have hd : (mobiusCoeffs root).D = 4 := rfl
      simp [denominatorRatio, hc, hd]
    rw [h]
    have hj : side.shape.lo ≤ 4/7 ∧ (4/7 : ℚ) ≤ side.shape.hi := by decide +kernel
    have hl : (↑side.shape.lo : ℝ) ≤ (↑(4/7 : ℚ) : ℝ) := by exact_mod_cast hj.1
    have hr : (↑(4/7 : ℚ) : ℝ) ≤ (↑side.shape.hi : ℝ) := by exact_mod_cast hj.2
    exact ⟨by simpa using hl, by simpa using hr⟩
  · intro i _
    exact (by norm_num [box] : (0 : ℝ) ≤ box.lo).trans (ternary_mem _ (digits_le i)).1
  · change (-1 : ℝ)^4 = if side.parity then -1 else 1
    have hp : side.parity = false := by decide +kernel
    norm_num [hp]

theorem real_path_covers :
    let ev := endpointValue side side z z 1
    ∀ x ∈ Set.Icc (ev (parentEndpoint ((localInput.bands[4]?.getD default).lo)))
        (ev (parentEndpoint ((localInput.bands[4]?.getD default).hi))),
      ∃ i ∈ witnessPath.vertices, i < vertices.size ∧
        x ∈ Set.Icc (ev (vertexLower localInput (vertices[i]?.getD default)))
          (ev (vertexUpper localInput (vertices[i]?.getD default))) := by
  apply path_covers_of_deltas z z 1 real_deltas real_deltas
  have h : parentRatio.lo ≤ 1 ∧ (1 : ℚ) ≤ parentRatio.hi := by decide +kernel
  exact ⟨by exact_mod_cast h.1, by exact_mod_cast h.2⟩

theorem raw_nonneg (i : Nat) : 0 ≤ raw i :=
  (by norm_num [box] : (0 : ℝ) ≤ box.lo).trans (ternary_mem _ (digits_le i)).1

/-- Restores the center digit 3 and the common positive derivative scale. -/
noncomputable def physicalValue (e : Endpoint) : ℝ :=
  3 + Normalization.scale root (raw side.anchor) * endpointValue side side z z 1 e

noncomputable def actualSide (t : Transition) (p : ℚ) : ℝ :=
  (1-(p : ℝ))*tailMap root (raw t.lowerId) + (p : ℝ)*tailMap root (raw t.upperId)

theorem physical_eq (e : Endpoint) :
    physicalValue e =
      3 + actualSide (side.transitions[e.left]?.getD default) e.proportion +
          actualSide (side.transitions[e.right]?.getD default) e.proportion := by
  have hC := (Normalization.scale_pos root (raw_nonneg side.anchor)).ne'
  unfold physicalValue endpointValue sideEndpointValue actualSide z
  dsimp only
  field_simp [hC]
  ring

/-- The five archived successor intervals cover the actual type-four interval
for this symmetric 1211/1211 root, with no abstract delta/ratio hypotheses.
This is a single real successor step, not recurrence or spectral membership. -/
theorem physical_path_covers :
    ∀ x ∈ Set.Icc (physicalValue (parentEndpoint ((localInput.bands[4]?.getD default).lo)))
        (physicalValue (parentEndpoint ((localInput.bands[4]?.getD default).hi))),
      ∃ i ∈ witnessPath.vertices, i < vertices.size ∧
        x ∈ Set.Icc (physicalValue (vertexLower localInput (vertices[i]?.getD default)))
          (physicalValue (vertexUpper localInput (vertices[i]?.getD default))) := by
  let C := Normalization.scale root (raw side.anchor)
  have hC : 0 < C := Normalization.scale_pos _ (raw_nonneg _)
  intro x hx
  change 3 + C * _ ≤ x ∧ x ≤ 3 + C * _ at hx
  obtain ⟨i, hi, hsize, hh⟩ := real_path_covers ((x - 3) / C)
    ⟨(le_div_iff₀ hC).2 (by linarith [hx.1]), (div_le_iff₀ hC).2 (by linarith [hx.2])⟩
  refine ⟨i, hi, hsize, ?_, ?_⟩
  · change 3 + C * _ ≤ x
    have h := (le_div_iff₀ hC).1 hh.1
    linarith
  · change x ≤ 3 + C * _
    have h := (div_le_iff₀ hC).1 hh.2
    linarith

def folded (i : Nat) : QBounds :=
  CFPrefixBounds.enclose root (side.tails[i]?.getD default)

theorem folded_mem (i : Nat) (hi : i < side.tails.size) :
    (folded i).mem (tailMap root (raw i)) := by
  have hnonneg : ∀ k : Fin 7, 0 ≤ (side.tails[k.val]?.getD default).lo := by decide +kernel
  have hi' : i < 7 := by
    have hh : side.tails.size = 7 := by decide +kernel
    omega
  exact CFPrefixBounds.enclose_sound root _ (hnonneg ⟨i, hi'⟩) (raw_box i hi)

def leftInward : ℚ := 600612240922084660502239703041/135284075799060371065020742770
def rightInward : ℚ := 112624875842428275561982642703/25365764212323739415480671918

/-- This inner rational interval is nonvacuously covered by that same
single actual successor step. No claim of membership in L or M. -/
theorem inner_interval_has_successor :
    (leftInward : ℝ) < rightInward ∧
    ∀ x ∈ Set.Icc (leftInward : ℝ) rightInward,
      ∃ i ∈ witnessPath.vertices, i < vertices.size ∧
        x ∈ Set.Icc (physicalValue (vertexLower localInput (vertices[i]?.getD default)))
          (physicalValue (vertexUpper localInput (vertices[i]?.getD default))) := by
  have h0 := folded_mem 0 (by decide +kernel)
  have h1 := folded_mem 1 (by decide +kernel)
  have hl : leftInward = 3 + 2*((7/8)*(folded 0).hi + (1/8)*(folded 1).hi) := by decide +kernel
  have hr : rightInward = 3 + 2*((27/32)*(folded 0).lo + (5/32)*(folded 1).lo) := by decide +kernel
  have hnon : leftInward < rightInward := by decide +kernel
  refine ⟨by exact_mod_cast hnon, ?_⟩
  have ht0 : (side.transitions[0]?.getD default).lowerId = 0 := by decide +kernel
  have ht1 : (side.transitions[0]?.getD default).upperId = 1 := by decide +kernel
  intro x hx
  apply physical_path_covers x
  constructor
  · refine le_trans ?_ hx.1
    rw [physical_eq, hl]
    have hp : (localInput.bands[4]?.getD default).lo = (1/8 : ℚ) := by decide +kernel
    rw [hp]
    simp only [parentEndpoint, actualSide, ht0, ht1]
    change 3 + ((1 - (↑(1/8 : ℚ) : ℝ))*tailMap root (raw 0) + (↑(1/8 : ℚ) : ℝ)*tailMap root (raw 1)) +
      ((1 - (↑(1/8 : ℚ) : ℝ))*tailMap root (raw 0) + (↑(1/8 : ℚ) : ℝ)*tailMap root (raw 1)) ≤ _
    push_cast
    linarith [h0.2, h1.2]
  · refine le_trans hx.2 ?_
    rw [physical_eq, hr]
    have hp : (localInput.bands[4]?.getD default).hi = (5/32 : ℚ) := by decide +kernel
    rw [hp]
    simp only [parentEndpoint, actualSide, ht0, ht1]
    change _ ≤ 3 + ((1 - (↑(5/32 : ℚ) : ℝ))*tailMap root (raw 0) + (↑(5/32 : ℚ) : ℝ)*tailMap root (raw 1)) +
      ((1 - (↑(5/32 : ℚ) : ℝ))*tailMap root (raw 0) + (↑(5/32 : ℚ) : ℝ)*tailMap root (raw 1))
    push_cast
    linarith [h0.1, h1.1]

end Berstein.Mixed39.Cell4
#print axioms Berstein.Mixed39.Cell4.real_path_covers

#print axioms Berstein.Mixed39.Cell4.physical_path_covers

#print axioms Berstein.Mixed39.Cell4.inner_interval_has_successor
