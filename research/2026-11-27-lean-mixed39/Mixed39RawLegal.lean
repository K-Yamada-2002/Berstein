import Mixed39RawCore
import Mixed39SpliceSeam

namespace Berstein.Mixed39.Raw
open HallRay.ContinuedFraction Guard
open Berstein.Mixed39.Splice (ban_infix_of_false hasBan_false_of_no_infix ban_len)

def periodicPrefix (p : Array Nat) (n : Nat) : List Nat :=
  natPrefix (attach [] p) n

theorem periodicPrefix_shift (p : Array Nat) (n m : Nat) (h : n ≤ m) :
    periodicPrefix p n <+: periodicPrefix p m := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
  unfold periodicPrefix
  rw [natPrefix_split]
  exact List.prefix_append _ _

theorem periodicPrefix_get (p : Array Nat) {n i : Nat} (hi : i < n) :
    (periodicPrefix p n)[i]? = some ((attach [] p i).val) := by
  unfold periodicPrefix natPrefix
  have hj : i < (List.range n).length := by simpa
  rw [List.getElem?_map, List.getElem?_eq_getElem hj, List.getElem_range]
  rfl

theorem periodic_value_reindex (p : Array Nat) (k i : Nat) :
    attach [] p (i+k) = attach [] p (i+k%8) := by
  have h : (i+k)%8 = (i+k%8)%8 := by omega
  simp only [attach, List.length_nil, Nat.not_lt_zero, if_false, Nat.sub_zero]
  rw [h]

theorem pure_legal (p : Array Nat) (h : hasBan (periodicPrefix p 16) = false) (n : Nat) :
    hasBan (periodicPrefix p n) = false := by
  apply hasBan_false_of_no_infix
  intro b hb hi
  obtain ⟨k,hkn,hk⟩ := List.infix_iff_getElem?.mp hi
  have hbn := ban_len hb
  have hkn' : b.length+k ≤ n := by simpa [periodicPrefix,natPrefix_length] using hkn
  have hm : k%8 < 8 := Nat.mod_lt _ (by decide)
  apply ban_infix_of_false h hb
  apply List.infix_iff_getElem?.mpr
  refine ⟨k%8, ?_, ?_⟩
  · rw [periodicPrefix,natPrefix_length]
    omega
  · intro i hi
    have h₁ : i+k < n := by omega
    have h₂ : i+k%8 < 16 := by omega
    rw [periodicPrefix_get p h₂, ← periodic_value_reindex p k i, ← periodicPrefix_get p h₁]
    exact hk i hi

/-- The tracked suffix contains every nonempty portion of a ban that could
cross the boundary between the physical prefix and the chosen tail. -/
def Captures (w ctx : List Nat) : Prop :=
  ∀ a b : List Nat, b ≠ [] → a++b ∈ banned → a <:+ w → a <:+ ctx

theorem attached_legal {w ctx : List Nat} (p : Array Nat)
    (hc : Captures w ctx) (hw : hasBan w = false)
    (hf : hasBan (ctx ++ periodicPrefix p 16) = false) (n : Nat) :
    hasBan (w ++ periodicPrefix p n) = false := by
  have hp : hasBan (periodicPrefix p 16) = false := by
    apply hasBan_false_of_no_infix
    intro b hb he
    exact ban_infix_of_false hf hb (he.trans List.infix_append_right)
  apply hasBan_false_of_no_infix
  intro b hb hi
  rw [List.infix_append_iff_ne_nil] at hi
  rcases hi with he | he | ⟨a,c,ha,hcne,rfl,has,hcs⟩
  · exact ban_infix_of_false hw hb he
  · exact ban_infix_of_false (pure_legal p hp n) hb he
  · have hlen := ban_len hb
    have hsmall : c.length ≤ 16 := by simp only [List.length_append] at hlen; omega
    have hsub : c <+: periodicPrefix p 16 := by
      by_cases hn : n ≤ 16
      · exact hcs.trans (periodicPrefix_shift p n 16 hn)
      · have h16 : periodicPrefix p 16 <+: periodicPrefix p n :=
          periodicPrefix_shift p 16 n (by omega)
        rcases List.prefix_or_prefix_of_prefix hcs h16 with hpre | hpre
        · exact hpre
        · exact List.prefix_of_prefix_length_le hcs h16 (by simpa [periodicPrefix,natPrefix_length] using hsmall)
    exact ban_infix_of_false hf hb
      (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,c,rfl,hc a c hcne hb has,hsub⟩)))

def checkCaptures (w ctx : List Nat) : Bool :=
  banned.all fun ban =>
    (List.range ban.length).all fun k =>
      !(ban.take k).isSuffixOf w || (ban.take k).isSuffixOf ctx

theorem checkCaptures_sound {w ctx : List Nat} (h : checkCaptures w ctx = true) :
    Captures w ctx := by
  intro a b hb hn hs
  have hk : a.length < (a++b).length := by
    have hh := List.length_pos_of_ne_nil hb
    simp only [List.length_append]
    omega
  have hrow := List.all_eq_true.mp h (a++b) hn
  have hstep := List.all_eq_true.mp hrow a.length (List.mem_range.mpr hk)
  have ht : a.isSuffixOf w = true := List.isSuffixOf_iff_suffix.mpr hs
  have ht' : (a ++ b).take a.length = a := by simp
  rw [ht', ht] at hstep
  simpa using hstep

theorem captures_step {w c c' : List Nat} (d : Nat)
    (h : Captures w c) (hn : Captures (c++[d]) c') : Captures (w++[d]) c' := by
  intro a b hb hban has
  apply hn a b hb hban
  rcases a.eq_nil_or_concat with rfl | ⟨a',v,he⟩
  · exact List.nil_suffix
  rw [List.concat_eq_append] at he
  subst a
  have hv : v = d := by
    exact List.singleton_suffix_append_singleton_iff.mp
      ((List.suffix_append a' [v]).trans has)
  subst v
  have hpre : a'++(d::b) ∈ banned := by simpa [List.append_assoc] using hban
  exact List.suffix_append_self_iff.mpr
    (h a' (d::b) (by simp) hpre (List.suffix_append_self_iff.mp has))

theorem hasBan_step {w c : List Nat} (d : Nat)
    (h : Captures w c) (hw : hasBan w = false)
    (hn : hasBan (c++[d]) = false) : hasBan (w++[d]) = false := by
  apply hasBan_false_of_no_infix
  intro b hb hi
  rw [List.infix_append_iff_ne_nil] at hi
  rcases hi with he | he | ⟨a,t,_,ht,rfl,has,htr⟩
  · exact ban_infix_of_false hw hb he
  · exact ban_infix_of_false hn hb (he.trans List.infix_append_right)
  · have hs : a <:+ c := h a t ht hb has
    exact ban_infix_of_false hn hb
      (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,t,rfl,hs,htr⟩)))

#print axioms attached_legal
end Berstein.Mixed39.Raw
