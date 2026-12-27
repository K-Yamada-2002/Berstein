import HazelRootSafety19
import HazelFlagCensus19

/-! Finite marked-start reduction. These lemmas separate the purely
combinatorial occurrence split from the inverse-parent geometry and the
global repaired policy. No assumption that a locally checked job already
provides a globally valid infinite path is made. -/
namespace Berstein.HazelCutSafety19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelMarkedWords35
open Berstein.HazelFlagCensus19 Berstein.HazelProtectOne19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem mark_length {i : Nat} {w : List Nat} (h : (i,w)∈marks) :
    10 < w.length := by
  simp only [marks,List.mem_cons,List.mem_nil_iff,or_false,Prod.mk.injEq] at h
  rcases h with h|h|h|h <;> rcases h with ⟨_,rfl⟩ <;> decide

/-- A short hand cannot complete a marked occurrence beginning anywhere
inside it. The matching suffix at its first outgoing cut must be a
proper prefix of the marked word. -/
theorem split_mark_at_cut {a hand tail mark : List Nat}
    (ha : a <+: hand) (hh : hand.length≤8) (hm : 10<mark.length)
    (hf : mark <+: hand.drop a.length ++ tail) :
    hand.drop a.length <+: mark ∧ mark.drop (hand.drop a.length).length <+: tail := by
  let s := hand.drop a.length
  have hs : s.length≤8 := by simp [s]; omega
  have hpre : s <+: mark :=
    List.prefix_of_prefix_length_le (List.prefix_append s tail) hf (by omega)
  have E : s++mark.drop s.length=mark := List.prefix_iff_eq_append.mp hpre
  rw [← E] at hf
  exact ⟨hpre,(List.prefix_append_right_inj s).mp (by simpa only [s] using hf)⟩

/-- At an interior start with a matching suffix the actual landing flag
fires, including after a canonical arm swap. -/
theorem internal_fires {row : RowData} {d : TraceDonor} {k : Int} {f : Flag}
    {start : Nat}
    (hstart : 0<start) (hpos : start < (added d (xor f.side (decide (0≤k)))).length)
    (hs : f.s = (added d (xor f.side (decide (0≤k)))).length-start)
    (hword : (added d (xor f.side (decide (0≤k)))).drop start = f.word.take f.s)
    (hwalk : walk (source row (xor f.side (decide (0≤k))))
      ((added d (xor f.side (decide (0≤k)))).take start)=some f.origin) :
    fires row d k f=true := by
  have hs0 : f.s≠0 := by omega
  have hslt : f.s < (added d (xor f.side (decide (0≤k)))).length := by omega
  have hcut : (added d (xor f.side (decide (0≤k)))).length-f.s=start := by omega
  simp [fires,hs0,hslt,hcut,hword,hwalk]

theorem zero_fires {row : RowData} {d : TraceDonor} {k : Int} {f : Flag}
    (hs : f.s=0) : fires row d k f=true := by simp [fires,hs]

/-- The actual data reader uses a zero default for unlisted width keys,
and rejects keys of length above six. This precise support condition is
what rules out an omitted long internal suffix, rather than the fact that
the flag census stopped at six. -/
def WidthSupport (bounds : WidthBounds) : Prop :=
  ∀ t b i w, 6<w.length → bounds t b i w=0

theorem supported_suffix_length {bounds : WidthBounds} (hs : WidthSupport bounds)
    {t b i : Nat} {w : List Nat} {r : ℝ} (hpos : 0<r)
    (hbound : r≤(bounds t b i w:ℝ)) : w.length≤6 := by
  by_contra h
  have E := hs t b i w (by omega)
  rw [E] at hbound
  norm_num at hbound
  linarith

/-- Completeness is deliberately stated for the actual atom rank,
selected canonical row and the complete flagged input. The replay of
residual masks and the independent flag census must establish this
premise. -/
def CensusComplete (bounds : WidthBounds) (flags : Flags)
    (rank : Nat → Nat → Nat) : Prop :=
  ∀ (c : CutCandidate), c∈cutCandidates →
  ∀ id z other side flip k,
    other<42 → z<208 → -419≤k → k<0 →
    id = ((if side then other else c.landing)*42 +
      (if side then c.landing else other))*2*419 + (if flip then 419 else 0) +
      (k+419).toNat →
    c.rankTest < rank id z →
    ratioPossible bounds c other side k=true →
    candidateHeight c other side flip k z=true →
    (⟨z,side,c.s,c.origin,c.word⟩ : Flag) ∈ (flags[id]?.getD [])

/-- An atom that would support an actual marked remainder must appear in
the complete flag input. The pre-existing height/width lemmas supply
the necessary inequalities; this theorem performs the exact join with
the census. -/
theorem flag_of_required {bounds : WidthBounds} {flags : Flags}
    {rank : Nat → Nat → Nat} (hc : CensusComplete bounds flags rank)
    {c : CutCandidate} (hm : c∈cutCandidates)
    {id z other : Nat} {side flip : Bool} {k : Int}
    (ho : other<42) (hz : z<208) (hk0 : -419≤k) (hk1 : k<0)
    (hid : id = ((if side then other else c.landing)*42 +
      (if side then c.landing else other))*2*419 + (if flip then 419 else 0) +
      (k+419).toNat)
    (hrk : c.rankTest < rank id z)
    (hw : ratioPossible bounds c other side k=true)
    (hh : candidateHeight c other side flip k z=true) :
    (⟨z,side,c.s,c.origin,c.word⟩ : Flag) ∈ (flags[id]?.getD []) :=
  hc c hm id z other side flip k ho hz hk0 hk1 hid hrk hw hh

/-- Local cut condition: a mark can start anywhere in the hand, including
its first digit. If its initial piece matches the entire suffix of the
hand, the residual must not prefix the future. This is the precise
consequence to prove from the accepted landing policy (or initial
root handling). -/
def CutSafe (i : Nat) (hand tail : List Nat) : Prop :=
  ∀ a j mark, a <+: hand → a.length<hand.length →
    (j,mark)∈marks → walk i a=some j →
    ¬ (hand.drop a.length <+: mark ∧
       mark.drop (hand.drop a.length).length <+: tail)

theorem append_avoid_marked {i j : Nat} {hand tail : List Nat}
    (hw : walk i hand=some j) (hlen : hand.length≤8)
    (hc : CutSafe i hand tail) (ht : AvoidMarked j tail) :
    AvoidMarked i (hand++tail) := by
  intro a b c k heq hm ha
  have hA : a <+: hand++tail := ⟨b++c,by simpa [List.append_assoc] using heq.symm⟩
  have hH : hand <+: hand++tail := List.prefix_append _ _
  by_cases hshort : a.length<hand.length
  · have hpre : a <+: hand := List.prefix_of_prefix_length_le hA hH (by omega)
    have E : a++hand.drop a.length=hand := List.prefix_iff_eq_append.mp hpre
    have e : a++(hand.drop a.length++tail)=a++(b++c) := by
      rw [← List.append_assoc,E,heq,List.append_assoc]
    have ht' : hand.drop a.length++tail=b++c := List.append_cancel_left e
    have hb : b <+: hand.drop a.length++tail := ⟨c,ht'.symm⟩
    exact hc a k b hpre hshort hm ha (split_mark_at_cut hpre hlen (mark_length hm) hb)
  · have hpre : hand <+: a := List.prefix_of_prefix_length_le hH hA (by omega)
    obtain ⟨v,hv⟩ := hpre
    have e : hand++tail=hand++(v++b++c) := by rw [heq,←hv]; simp [List.append_assoc]
    have e' : tail=v++b++c := List.append_cancel_left e
    have hwalk : walk j v=some k := by
      rw [← hv,walk_append,hw] at ha
      simpa using ha
    exact ht v b c k e' hm hwalk

/-- A sequence of physical chunks whose local cut conditions are checked
has no marked occurrence. Empty chunks are allowed: their cut condition
is vacuous. This theorem only needs the *physical* ordinary-state walk;
a restricted numerical state must separately be linked to it. -/
inductive SafeChunks : Nat → List Nat → Prop
  | stop (i : Nat) : SafeChunks i []
  | next {i j : Nat} {hand tail : List Nat} :
      walk i hand=some j → hand.length≤8 → CutSafe i hand tail →
      SafeChunks j tail → SafeChunks i (hand++tail)

theorem safe_chunks_avoid {i : Nat} {w : List Nat} (h : SafeChunks i w) :
    AvoidMarked i w := by
  induction h with
  | stop i =>
    intro a b c j heq hm ha
    have hlen := congrArg List.length heq
    simp at hlen
    have hb := mark_length hm
    omega
  | next hw hlen hc ht ih => exact append_avoid_marked hw hlen hc ih

/-- Neither of the two fixed roots has an untracked marked start.
The separately kernel-checked root-prefix condition handles the
first hand, without introducing a fictional parent flag. -/
theorem root_cut_safe {root tail : List Nat} {i j : Nat}
    (hr : Berstein.HazelRootSafety19.rootPrefixCheck root=true)
    (hi : i<42) (hw : walk i root=some j) : CutSafe i root tail := by
  intro a k mark ha hlen hm hwalk hbad
  have E : root.take a.length=a := by
    obtain ⟨v,hv⟩ := ha
    rw [← hv]
    simp
  exact Berstein.HazelRootSafety19.root_prefix_sound hr hi hw hlen hm (by rw [E]; exact hwalk) hbad.1

#print axioms mark_length
#print axioms split_mark_at_cut
#print axioms internal_fires
#print axioms zero_fires
#print axioms supported_suffix_length
#print axioms flag_of_required
#print axioms append_avoid_marked
#print axioms safe_chunks_avoid
#print axioms root_cut_safe
end Berstein.HazelCutSafety19
