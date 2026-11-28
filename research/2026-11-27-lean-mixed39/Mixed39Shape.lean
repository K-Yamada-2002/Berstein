import Mixed39ShapeTable
import Berstein.SemanticTransport

namespace Berstein.Mixed39.Shape
open HallRay.ContinuedFraction Berstein.GraphMeaning

set_option maxRecDepth 3000
set_option maxHeartbeats 5000000

def digit (n : Nat) : PartialQuotient := ⟨max n 1, by omega⟩
def word (w : List Nat) : Word := w.map digit

def edgeCheck (e : Edge) : Prop :=
  let p := shapeBox e.src
  let q := shapeBox e.dst
  let f := shapeImage [max e.digit 1]
  0 ≤ p.lo ∧ (q.lo ≤ f p.lo ∧ f p.lo ≤ q.hi) ∧
    (q.lo ≤ f p.hi ∧ f p.hi ≤ q.hi)

instance (e : Edge) : Decidable (edgeCheck e) := by unfold edgeCheck; infer_instance

theorem edges_checked (i : Fin 70) : edgeCheck (edges[i.val]?.getD ⟨0,0,0⟩) := by
  have h : ∀ i : Fin 70, edgeCheck (edges[i.val]?.getD ⟨0,0,0⟩) := by decide +kernel
  exact h i

theorem one_digit (i : Fin 70) (u : Word) :
    let e := edges[i.val]?.getD ⟨0,0,0⟩
    (shapeBox e.src).mem (denominatorRatio u) →
    (shapeBox e.dst).mem (denominatorRatio (u ++ [digit e.digit])) := by
  intro e h
  obtain ⟨hp, hl, hh⟩ := edges_checked i
  exact shape_transport u [digit e.digit] (shapeBox e.src) (shapeBox e.dst) h hp hl hh

def graftCheck (g : Graft) : Prop :=
  let l := shapeBox g.leftState
  let r := shapeBox g.rightState
  let x := shapeImage (g.left.map (max · 1)) 0
  let y := shapeImage (g.right.map (max · 1)) 0
  (l.lo ≤ x ∧ x ≤ l.hi) ∧ (r.lo ≤ y ∧ y ≤ r.hi)

instance (g : Graft) : Decidable (graftCheck g) := by unfold graftCheck; infer_instance

theorem grafts_checked (i : Fin 49) : graftCheck (grafts[i.val]?.getD ⟨0,[],0,[]⟩) := by
  have h : ∀ i : Fin 49, graftCheck (grafts[i.val]?.getD ⟨0,[],0,[]⟩) := by decide +kernel
  exact h i

theorem ratio_eq (w : List Nat) :
    denominatorRatio (word w) = (shapeImage (w.map (max · 1)) 0 : ℝ) := by
  have h := shapeImage_cast (word w) 0
  simpa [word, digit, List.map_map, Function.comp_def, denominatorRatio] using h.symm

theorem grafts_valid (i : Fin 49) :
    let g := grafts[i.val]?.getD ⟨0,[],0,[]⟩
    (shapeBox g.leftState).mem (denominatorRatio (word g.left)) ∧
    (shapeBox g.rightState).mem (denominatorRatio (word g.right)) := by
  intro g
  obtain ⟨hl, hr⟩ := grafts_checked i
  rw [ratio_eq, ratio_eq]
  unfold QBounds.mem
  exact ⟨by exact_mod_cast hl, by exact_mod_cast hr⟩

def edge (i : Fin 70) := edges[i.val]?.getD ⟨0,0,0⟩

/-- Explicit paths are sequences of checked one-letter chart moves. -/
inductive Path : Nat → List Nat → Nat → Prop
  | nil (i : Nat) : Path i [] i
  | cons (i : Fin 70) {w : List Nat} {j : Nat}
      (h : Path (edge i).dst w j) : Path (edge i).src ((edge i).digit :: w) j

theorem along_path {i j : Nat} {w : List Nat} (h : Path i w j) (u : Word)
    (hu : (shapeBox i).mem (denominatorRatio u)) :
    (shapeBox j).mem (denominatorRatio (u ++ word w)) := by
  induction h generalizing u with
  | nil => exact (by simpa [word] using hu)
  | cons e _ ih =>
    simpa [word, List.append_assoc] using ih (u ++ [digit (edge e).digit]) (one_digit e u hu)

/-- Both physical arms stay in their respective boxes along independent chart paths. -/
theorem graft_paths (i : Fin 49) {l r : List Nat} {ls rs : Nat} :
    let g := grafts[i.val]?.getD ⟨0,[],0,[]⟩
    Path g.leftState l ls → Path g.rightState r rs →
    (shapeBox ls).mem (denominatorRatio (word (g.left ++ l))) ∧
    (shapeBox rs).mem (denominatorRatio (word (g.right ++ r))) := by
  intro g hl hr
  obtain ⟨hgl, hgr⟩ := grafts_valid i
  exact ⟨by simpa [word] using along_path hl (word g.left) hgl,
    by simpa [word] using along_path hr (word g.right) hgr⟩

#print axioms grafts_valid
#print axioms along_path
#print axioms graft_paths

end Berstein.Mixed39.Shape
