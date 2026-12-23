import TernaryAnnulusPoint
import TernaryAnnulusShape
import RootBridge

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.SuffixTransport Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.GraphCertificate Berstein.CFPrefixBounds

def inserted (n : ℕ) : Word := List.replicate (2*n) three
def seedWord (base tail : Word) (n : ℕ) : Word := (base ++ inserted n) ++ tail

theorem inserted_step (n : ℕ) : inserted (n+1) = inserted n ++ [three,three] := by
  unfold inserted
  rw [show 2*(n+1) = 2*n+2 by omega,List.replicate_add]
  rfl

theorem prefix_stable (p : Profile) (base : Word)
    (h : Avoids p (base.map Subtype.val))
    (first : checkStep p (base.map Subtype.val) [3,3] [3] = true)
    (again : checkStep p [3] [3,3] [3] = true)
    (ne : ∀ b ∈ p.bans, b ≠ []) (n : ℕ) :
    let w := (base ++ inserted (n+1)).map Subtype.val
    Avoids p w ∧ Summary p [3] w := by
  induction n with
  | zero =>
    have self : Summary p (base.map Subtype.val) (base.map Subtype.val) :=
      ⟨List.suffix_rfl,fun _ _ h => h⟩
    simpa [inserted,show three.val = 3 by decide] using checkStep_sound _ _ _ _ _ first h self ne
  | succ n ih =>
    simp only [inserted_step (n+1),←List.append_assoc,List.map_append]
    have H := checkStep_sound _ _ _ _ _ again ih.1 ih.2 ne
    simpa only [List.map_append,List.map_cons,List.map_nil,show three.val=3 by decide] using H

theorem seed_legality (p : Profile) (base tail : Word) (desc : List Nat)
    (h : Avoids p (base.map Subtype.val))
    (first : checkStep p (base.map Subtype.val) [3,3] [3] = true)
    (again : checkStep p [3] [3,3] [3] = true)
    (enter : checkStep p [3] (tail.map Subtype.val) desc = true)
    (zero : (!hasBan p ((base++tail).map Subtype.val) &&
      checkSummary p desc ((base++tail).map Subtype.val)) = true)
    (ne : ∀ b ∈ p.bans, b ≠ []) (n : ℕ) :
    let w := (seedWord base tail n).map Subtype.val
    Avoids p w ∧ Summary p desc w := by
  cases n with
  | zero =>
    have z := Bool.and_eq_true_iff.mp zero
    have bad : hasBan p ((base++tail).map Subtype.val) = false := by simpa using z.1
    simpa [seedWord,inserted] using And.intro ((noBan_iff _ _).mp bad) (checkSummary_sound _ _ _ z.2)
  | succ n =>
    have h := prefix_stable p base h first again ne n
    simpa only [seedWord,List.map_append] using checkStep_sound _ _ _ _ _ enter h.1 h.2 ne

theorem shape_of_ending (u w : Word) (hlen : 2 ≤ u.length)
    (hd : ∀ d ∈ u, d.val ≤ 3) :
    (enclose w.reverse ⟨1/4,4/5⟩).mem (denominatorRatio (u++w)) := by
  induction u using List.reverseRecOn with
  | nil => simp at hlen
  | append_singleton u b _ =>
    induction u using List.reverseRecOn with
    | nil => simp at hlen
    | append_singleton u a _ =>
      simpa only [List.append_assoc,List.singleton_append] using keep_shape u w a b (hd _ (by simp)) (hd _ (by simp))

theorem inserted_length (n : ℕ) : (inserted n).length = 2*n := by simp [inserted]

theorem seed_parity (base tail : Word) (n : ℕ) :
    (seedWord base tail n).length%2 = (base++tail).length%2 := by
  simp only [seedWord,List.length_append,inserted_length]
  omega

/-- A single check identifies each seed's actual state at every scale.
Tail legality, parity and the reversed-continuant enclosure do not rely
on the derivative-ratio or the cover checker. -/
theorem seed_wellWord {I : Input} {D : Atlas} {p : Profile}
    (_G : Good I D p) (base pre ending : Word) (i : ℕ) (hi : i < I.states)
    (d1 : ∀ d ∈ base, d.val ≤ 3) (d2 : ∀ d ∈ pre++ending, d.val ≤ 3) (len : 2 ≤ base.length)
    (h : Avoids p (base.map Subtype.val))
    (first : checkStep p (base.map Subtype.val) [3,3] [3] = true)
    (again : checkStep p [3] [3,3] [3] = true)
    (enter : checkStep p [3] ((pre++ending).map Subtype.val) (desc D i).suffix = true)
    (zero : (!hasBan p ((base++(pre++ending)).map Subtype.val) &&
      checkSummary p (desc D i).suffix ((base++(pre++ending)).map Subtype.val)) = true)
    (box : DirectChart.qSub (enclose ending.reverse ⟨1/4,4/5⟩) (desc D i).shape = true)
    (par : (side I i).parity = decide ((base++(pre++ending)).length%2=1))
    (ne : ∀ b ∈ p.bans, b ≠ []) (n : ℕ) :
    WellWord I D p i (seedWord base (pre++ending) n) := by
  have legal := seed_legality p base (pre++ending) _ h first again enter zero ne n
  have digits : ∀ d ∈ seedWord base (pre++ending) n, d.val ≤ 3 := by
    intro d hd
    simp only [seedWord,List.mem_append] at hd
    rcases hd with (hb | hn) | (hp | he)
    · exact d1 d hb
    · have eq := (List.mem_replicate.mp (show d ∈ List.replicate (2*n) three from hn)).2
      simpa [eq] using (show three.val ≤ 3 by decide)
    · exact d2 d (List.mem_append.mpr (.inl hp))
    · exact d2 d (List.mem_append.mpr (.inr he))
  have e : ((base++inserted n)++pre)++ending = seedWord base (pre++ending) n := by simp [seedWord,List.append_assoc]
  have M := shape_of_ending ((base++inserted n)++pre) ending (by simp; omega) (by
    intro d hd
    exact digits d (by rw [←e]; exact List.mem_append.mpr (.inl hd)))
  rw [e] at M
  have bound := of_decide_eq_true box
  have M' : (desc D i).shape.mem (denominatorRatio (seedWord base (pre++ending) n)) :=
    ⟨(Rat.cast_le.mpr bound.1).trans M.1, M.2.trans (Rat.cast_le.mpr bound.2)⟩
  exact ⟨digits,legal.1,legal.2,by rw [seed_parity]; exact par,M',hi⟩

#print axioms seed_wellWord
end Berstein.TernaryAnnulus.Bands
