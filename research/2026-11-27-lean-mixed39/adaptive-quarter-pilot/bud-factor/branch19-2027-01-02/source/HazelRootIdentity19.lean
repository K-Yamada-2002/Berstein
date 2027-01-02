import HazelSeedDecode19
import HazelRootedShape19

/-! A rooted physical shape determines its entire word history, not just
a cylinder interval. Consequently the pair's physical width ratio
is a function of the two exact shapes and the present chart states. -/
namespace Berstein.HazelRootIdentity19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open Berstein.HazelRootedShape19 Berstein.HazelSeedDecode19
open Berstein.HazelBranch19 Berstein.HazelLocalSchedule19

theorem rooted_history_injective {u v : List Nat}
    (hu : goodDigits u) (hv : goodDigits v)
    (hru : RootedWord u) (hrv : RootedWord v)
    (he : wordImage u.reverse 0=wordImage v.reverse 0) : u=v := by
  have expand : ∀ w : List Nat, goodDigits w → RootedWord w →
      ∃ b tail, Digits tail.reverse ∧
        w=(if b then leftSeed else rightSeed)++tail ∧
        wordImage w.reverse 0=wordImage tail.reverse (seed b) := by
    intro w hw hr
    rcases hr with ⟨t,rfl⟩|⟨t,rfl⟩
    · refine ⟨true,t,?_,rfl,?_⟩
      · intro d hd; exact hw d (List.mem_append_right _ (by simpa using hd))
      · rw [List.reverse_append,wordImage_append,left_seed_value]
        rfl
    · refine ⟨false,t,?_,rfl,?_⟩
      · intro d hd; exact hw d (List.mem_append_right _ (by simpa using hd))
      · rw [List.reverse_append,wordImage_append,right_seed_value]
        rfl
  obtain ⟨b,x,hx,ex,eqx⟩ := expand u hu hru
  obtain ⟨c,y,hy,ey,eqy⟩ := expand v hv hrv
  have eq := (eqx.symm.trans he).trans eqy
  obtain ⟨ht,hb⟩ := decode hx hy eq
  have hxy : x=y := by simpa using congrArg List.reverse ht
  rw [ex,ey,hb,hxy]

theorem rooted_pair_ratio_unique {rows : Rows} {s t : Cell}
    (hs : RootedPair rows s) (ht : RootedPair rows t)
    (hi : s.node.id=t.node.id) (ha : s.node.a=t.node.a) (hb : s.node.b=t.node.b) :
    s.node.ratio=t.node.ratio := by
  obtain ⟨u,hu,hul,hur⟩ := hs
  obtain ⟨v,hv,hvl,hvr⟩ := ht
  obtain ⟨hdu,hdur,hau,hbu,hru,_⟩ := hu
  obtain ⟨hdv,hdvr,hav,hbv,hrv,_⟩ := hv
  have hl := rooted_history_injective hdu hdv hul hvl (hau.symm.trans (ha.trans hav))
  have hr := rooted_history_injective hdur hdvr hur hvr (hbu.symm.trans (hb.trans hbv))
  rw [hru,hrv,hl,hr,hi]

#print axioms rooted_history_injective
#print axioms rooted_pair_ratio_unique
end Berstein.HazelRootIdentity19
