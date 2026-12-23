import Mixed39ActualStep

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphCertificate HallRay.ContinuedFraction
set_option maxHeartbeats 0
set_option maxRecDepth 32768

structure Follow where
  ext : List Nat
  lo : Array Nat
  hi : Array Nat
  deriving Inhabited

-- The five actual transition words and their destination extremal periods.
-- Periods are expanded to length eight for a common periodicity proof.
def follow : Array Follow := #[⟨[], #[3, 1, 2, 1, 3, 1, 1, 1], #[1, 3, 1, 2, 1, 3, 1, 1]⟩, ⟨[1], #[1, 3, 1, 2, 1, 3, 1, 1], #[3, 1, 2, 1, 3, 1, 1, 1]⟩, ⟨[2], #[1, 3, 1, 1, 1, 3, 1, 2], #[3, 1, 3, 2, 3, 1, 3, 2]⟩, ⟨[3], #[1, 2, 1, 3, 1, 1, 1, 3], #[3, 1, 3, 2, 3, 1, 3, 2]⟩, ⟨[1, 1], #[3, 1, 2, 1, 3, 1, 1, 1], #[1, 3, 1, 2, 1, 3, 1, 1]⟩]

def move (e : Nat) : Follow := follow[e]?.getD default
def qWord (w : List Nat) : Word := w.map pq
def childWord (e : Nat) : Word := root ++ qWord (move e).ext
def period (e : Nat) (upper : Bool) : Array Nat := if upper then (move e).hi else (move e).lo

def attach (w : List Nat) (p : Array Nat) (n : Nat) : PartialQuotient :=
  if n < w.length then pq (w[n]?.getD 1)
  else pq (p[(n-w.length)%8]?.getD 1)

def reduceIdx (n : Nat) : Nat := if n < 10 then n else 10+(n-10)%8

theorem reduced_lt (n : Nat) : reduceIdx n < 18 := by
  unfold reduceIdx
  split <;> omega

theorem attach_reduce (w : List Nat) (p : Array Nat) (hw : w.length ≤ 10) (n : Nat) :
    attach w p n = attach w p (reduceIdx n) := by
  by_cases hn : n < 10
  · simp [reduceIdx, hn]
  · have h₁ : ¬ n < w.length := by omega
    have h₂ : ¬ (10+(n-10)%8) < w.length := by omega
    have he : (n-w.length)%8 = (10+(n-10)%8-w.length)%8 := by omega
    simp [attach, reduceIdx, hn, h₁, h₂, he]

theorem digits_reduce (i : Nat) (hi : i < 7) (n : Nat) :
    digits i n = digits i (reduceIdx n) := by
  let p := (profiles[i]?.getD (#[],#[1])).1
  let c := (profiles[i]?.getD (#[],#[1])).2
  have h : ∀ i : Fin 7, let z := profiles[i.val]?.getD (#[],#[1])
      z.1.size ≤ 10 ∧ (z.2.size = 4 ∨ z.2.size = 8) := by decide +kernel
  obtain ⟨hP,hC⟩ := h ⟨i,hi⟩
  change p.size ≤ 10 at hP
  change c.size = 4 ∨ c.size = 8 at hC
  by_cases hn : n < 10
  · simp [reduceIdx,hn]
  · have ha : ¬ n < p.size := by omega
    have hb : ¬ (10+(n-10)%8) < p.size := by omega
    change pq (if n < p.size then p[n]?.getD 1 else c[(n-p.size)%c.size]?.getD 1) =
      pq (if reduceIdx n < p.size then p[reduceIdx n]?.getD 1
        else c[(reduceIdx n-p.size)%c.size]?.getD 1)
    simp only [reduceIdx, hn, if_false, ha, hb]
    have he : (n-p.size)%c.size = (10+(n-10)%8-p.size)%c.size := by
      rcases hC with h4 | h8
      · rw [h4]; omega
      · rw [h8]; omega
    rw [he]

theorem range_attach_prefix (w : List Nat) (p : Array Nat) :
    (List.range w.length).map (attach w p) = qWord w := by
  apply List.ext_getElem
  · simp [qWord]
  · intro i hl hr
    have hi : i < w.length := by simpa using hl
    simp [qWord, attach, hi]

theorem value_attach (w : List Nat) (p : Array Nat) :
    value 0 (attach w p) = tailMap (qWord w) (value 0 (attach [] p)) := by
  have he : (fun k => attach w p (w.length+k)) = attach [] p := by
    funext k
    have hk : ¬ w.length+k < w.length := by omega
    have he : w.length+k-w.length = k := by omega
    simp [attach,hk,he]
  rw [value_zero_eq_tailMap_prefix (attach w p) w.length, he, range_attach_prefix]

def transitionLabel (e : Nat) (upper : Bool) : Nat :=
  let tr := side.transitions[e]?.getD default
  if upper then tr.upperId else tr.lowerId

theorem digit_transport (e : Nat) (he : e < side.transitions.size) (u : Bool) :
    digits (transitionLabel e u) = attach (move e).ext (period e u) := by
  have h : ∀ k : Fin 5, ∀ upper : Bool, (move k.val).ext.length ≤ 10 ∧
      transitionLabel k.val upper < 7 ∧
      ∀ j : Fin 18, digits (transitionLabel k.val upper) j.val =
        attach (move k.val).ext (period k.val upper) j.val := by decide +kernel
  have sz : side.transitions.size = 5 := by decide +kernel
  have he' : e < 5 := sz ▸ he
  obtain ⟨hl,hi,hs⟩ := h ⟨e,he'⟩ u
  funext n
  rw [digits_reduce _ hi, attach_reduce _ _ hl]
  exact hs ⟨reduceIdx n,reduced_lt n⟩

noncomputable def childTail (e : Nat) (u : Bool) : ℝ :=
  value 0 (attach [] (period e u))

theorem endpoint_transport (e : Nat) (he : e < side.transitions.size) (u : Bool) :
    tailMap root (raw (transitionLabel e u)) = tailMap (childWord e) (childTail e u) := by
  have hl : transitionLabel e u < 7 := by
    have hh : ∀ k : Fin 5, ∀ b : Bool, transitionLabel k.val b < 7 := by decide +kernel
    have sz : side.transitions.size = 5 := by decide +kernel
    exact hh ⟨e,sz ▸ he⟩ u
  have heq : Cell4.digits (transitionLabel e u) = digits (transitionLabel e u) := by
    funext n
    exact (digits_legacy _ n hl).symm
  unfold raw Cell4.raw childTail childWord
  rw [heq, digit_transport e he u, value_attach, tailMap_append]

noncomputable def childInterp (e : Nat) (p : ℝ) : ℝ :=
  (1-p)*tailMap (childWord e) (childTail e false) +
  p*tailMap (childWord e) (childTail e true)

theorem stepValue_actual_child (v : Vertex) (p : ℝ)
    (hl : (localInput.pairs[v.pair]?.getD default).left < side.transitions.size)
    (hr : (localInput.pairs[v.pair]?.getD default).right < side.transitions.size) :
    stepValue v p =
      3 + childInterp (localInput.pairs[v.pair]?.getD default).left p +
          childInterp (localInput.pairs[v.pair]?.getD default).right p := by
  let l := (localInput.pairs[v.pair]?.getD default).left
  let r := (localInput.pairs[v.pair]?.getD default).right
  change 3 + edgeLo l + edgeLo r + p*((edgeHi l-edgeLo l)+(edgeHi r-edgeLo r)) =
    3 + childInterp l p + childInterp r p
  have a := endpoint_transport l hl false
  have b := endpoint_transport l hl true
  have c := endpoint_transport r hr false
  have d := endpoint_transport r hr true
  change edgeLo l = _ at a
  change edgeHi l = _ at b
  change edgeLo r = _ at c
  change edgeHi r = _ at d
  rw [a,b,c,d]
  unfold childInterp
  ring

#print axioms endpoint_transport
#print axioms stepValue_actual_child
end Berstein.Mixed39.Grouped.FullPilot
