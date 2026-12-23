import Berstein.GraphCertificateFacts

namespace Berstein.Mixed39.Grouped
open Berstein.GraphCertificate

structure Group where
  hull : QBounds
  types : List Nat
  vertices : List Nat
  links : List Nat

def singleton (input : Input) (b : QBounds) : Input :=
  { input with bands := #[b], types := 1 }

def path0 (g : Group) : Path := ⟨0,g.vertices,g.links⟩

def checkMember (input : Input) (g : Group) (t : Nat) : Bool :=
  let b := input.bands[t]?.getD default
  decide (t < input.types ∧ g.hull.lo ≤ b.lo ∧ b.hi ≤ g.hull.hi)

def checkGroup (leq : Endpoint → Endpoint → Bool) (input : Input)
    (ks : Array ℚ) (vs : Array Vertex) (g : Group) : Bool :=
  g.types.all (checkMember input g) &&
    checkPath leq (singleton input g.hull) ks vs (path0 g)

theorem checked_group_covers (leq : Endpoint → Endpoint → Bool) (input : Input)
    (ks : Array ℚ) (vs : Array Vertex) (g : Group)
    (ev : Endpoint → ℝ) (hcmp : ∀ a b, leq a b = true → ev a ≤ ev b)
    (hmono : Monotone (fun q : ℚ => ev (parentEndpoint q)))
    (hg : checkGroup leq input ks vs g = true) {t : Nat} (ht : t ∈ g.types) :
    ∀ x ∈ Set.Icc (ev (parentEndpoint (input.bands[t]?.getD default).lo))
      (ev (parentEndpoint (input.bands[t]?.getD default).hi)),
    ∃ i ∈ g.vertices, i < vs.size ∧
      x ∈ Set.Icc (ev (vertexLower input (vs[i]?.getD default)))
        (ev (vertexUpper input (vs[i]?.getD default))) := by
  have ha : g.types.all (checkMember input g) = true ∧
      checkPath leq (singleton input g.hull) ks vs (path0 g) = true := by
    simpa only [checkGroup,Bool.and_eq_true] using hg
  have hm : t < input.types ∧ g.hull.lo ≤ (input.bands[t]?.getD default).lo ∧
      (input.bands[t]?.getD default).hi ≤ g.hull.hi := by
    have hm0 := List.all_eq_true.mp ha.1 _ ht
    simpa only [checkMember,decide_eq_true_eq] using hm0
  have hs := checkPath_sound leq (singleton input g.hull) ks vs ev hcmp (path0 g) ha.2
  intro x hx
  have hy : x ∈ Set.Icc (ev (parentEndpoint g.hull.lo)) (ev (parentEndpoint g.hull.hi)) :=
    ⟨(hmono hm.2.1).trans hx.1, hx.2.trans (hmono hm.2.2)⟩
  have hz := hs x (by simpa [singleton,path0] using hy)
  simpa [singleton,path0,vertexLower,vertexUpper] using hz

def assignment (selected : List Nat) (groups : List Group) : Bool :=
  let ts := groups.flatMap Group.types
  (ts.length == selected.length) && selected.all ts.contains && ts.all selected.contains

theorem group_for_type (selected : List Nat) (groups : List Group)
    (h : assignment selected groups = true) {t : Nat} (ht : t ∈ selected) :
    ∃ g ∈ groups, t ∈ g.types := by
  have he : selected.all (groups.flatMap Group.types).contains = true := by
    rw [assignment] at h
    simp only [Bool.and_eq_true] at h
    exact h.1.2
  exact List.mem_flatMap.mp (List.contains_iff_mem.mp (List.all_eq_true.mp he t ht))

def checkGroups (leq : Endpoint → Endpoint → Bool) (input : Input) (alive : ByteArray)
    (geometry bin : Nat) (vs : Array Vertex) (groups : List Group) : Bool :=
  let selected := (List.range input.types).filter (adopted input alive geometry bin)
  decide (bin < input.bins) && assignment selected groups &&
  vs.toList.all (checkVertex input alive geometry bin) &&
  groups.all (checkGroup leq input (knots input) vs)

theorem checkGroups_coverage (leq : Endpoint → Endpoint → Bool) (input : Input) (alive : ByteArray)
    (geometry bin : Nat) (vs : Array Vertex) (groups : List Group)
    (ev : Endpoint → ℝ) (hcmp : ∀ a b, leq a b = true → ev a ≤ ev b)
    (hmono : Monotone (fun q : ℚ => ev (parentEndpoint q)))
    (h : checkGroups leq input alive geometry bin vs groups = true) :
    ∀ t < input.types, adopted input alive geometry bin t = true →
    ∀ x ∈ Set.Icc (ev (parentEndpoint (input.bands[t]?.getD default).lo))
      (ev (parentEndpoint (input.bands[t]?.getD default).hi)),
    ∃ i, i < vs.size ∧ checkVertex input alive geometry bin (vs[i]?.getD default) = true ∧
      x ∈ Set.Icc (ev (vertexLower input (vs[i]?.getD default)))
        (ev (vertexUpper input (vs[i]?.getD default))) := by
  intro t ht ha x hx
  have h' := h
  simp only [checkGroups,Bool.and_eq_true,decide_eq_true_eq] at h'
  obtain ⟨g,hg,htg⟩ := group_for_type _ _ h'.1.1.2
    (List.mem_filter.mpr ⟨List.mem_range.mpr ht,ha⟩)
  obtain ⟨i,_,hi,hmem⟩ := checked_group_covers _ _ _ _ _ _ hcmp hmono
    (List.all_eq_true.mp h'.2 g hg) htg x hx
  refine ⟨i,hi,List.all_eq_true.mp h'.1.2 _ ?_,hmem⟩
  simp only [Array.getElem?_eq_getElem hi, Option.getD_some]
  exact Array.getElem_mem_toList hi

theorem parent_mono (l r : Side) (zl zr : Nat → ℝ) {S : ℝ} (hS : 0 ≤ S)
    (hl : zl (l.transitions[0]?.getD default).lowerId ≤ zl (l.transitions[0]?.getD default).upperId)
    (hr : zr (r.transitions[0]?.getD default).lowerId ≤ zr (r.transitions[0]?.getD default).upperId) :
    Monotone (fun q : ℚ => endpointValue l r zl zr S (parentEndpoint q)) := by
  intro p q hpq
  have hh : (p : ℝ) ≤ (q : ℝ) := by exact_mod_cast hpq
  have hw := add_nonneg (sub_nonneg.mpr hl) (mul_nonneg hS (sub_nonneg.mpr hr))
  have he := mul_nonneg (sub_nonneg.mpr hh) hw
  unfold endpointValue parentEndpoint sideEndpointValue
  dsimp only
  nlinarith only [he]

#print axioms parent_mono
#print axioms checked_group_covers
#print axioms checkGroups_coverage
end Berstein.Mixed39.Grouped
