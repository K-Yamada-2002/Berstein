import TernaryAnnulusWords

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.GraphCertificate Berstein.SemanticAtlas
open Berstein.TernaryGraphLift Berstein.SuffixTransport Berstein.CFPrefixBounds
open Berstein.TernaryAnnulus.Guard

structure RealSeedArm where
  base : Word
  pre : Word
  ending : Word
  state : ℕ

def realSeedArms : List RealSeedArm := [
⟨[one,two,one,two],[three,three,three],[two,one],11⟩,
⟨[one,three,one,one],[three,three,three],[three,one],17⟩,
⟨[one,two,one,two],[three,three,three,two],[one,three],14⟩,
⟨[one,three,one,one],[three,three,three],[three,one,two],18⟩,
⟨[one,two,one,two],[three,three,three,two],[one,three],14⟩,
⟨[one,three,one,one],[three,three,three],[three,one,two,one],28⟩,
⟨[one,two,one,two],[three,three,three,two],[one,three,one],23⟩,
⟨[one,three,one,one],[three,three,three],[three,one,two,one],28⟩,
⟨[one,two,one,two],[three,three,three,two],[one,three,one],23⟩,
⟨[one,three,one,one],[three,three,three],[three,one,two,one],28⟩,
⟨[one,two,one,two],[three,three,three],[three,three],13⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three,three],[three,three],13⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three,three],[three,three],13⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three,three],[three,three],13⟩,
⟨[one,three,one,one],[three,three,three],[three,three],13⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three],[three,three],9⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three],[three,three],9⟩,
⟨[one,two,one,two],[three],[three,three],13⟩,
⟨[one,three,one,one],[three,three],[three,three],9⟩,
⟨[one,two,one,two],[three],[three,three],13⟩,
⟨[one,three,one,one],[three,three],[three,three],9⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three,three],[three,one],17⟩,
⟨[one,two,one,two],[three,three],[three,three],9⟩,
⟨[one,three,one,one],[three,three],[three,three],9⟩,
⟨[one,two,one,two],[three,three,two],[one,three],16⟩,
⟨[one,three,one,one],[three,three],[three,one],15⟩,
⟨[one,two,one,two],[three,three],[two,one],7⟩,
⟨[one,three,one,one],[three,three],[three,one],15⟩]

def seedArmAccept (I : Input) (D : Atlas) (s : RealSeedArm) : Bool :=
  decide (s.state < I.states ∧ 2 ≤ s.base.length) &&
  allDigits s.base && allDigits (s.pre++s.ending) &&
  !hasBan profile (s.base.map Subtype.val) &&
  checkStep profile (s.base.map Subtype.val) [3,3] [3] &&
  checkStep profile [3] ((s.pre++s.ending).map Subtype.val) (desc D s.state).suffix &&
  (!hasBan profile ((s.base++(s.pre++s.ending)).map Subtype.val) &&
    checkSummary profile (desc D s.state).suffix ((s.base++(s.pre++s.ending)).map Subtype.val)) &&
  DirectChart.qSub (enclose s.ending.reverse ⟨1/4,4/5⟩) (desc D s.state).shape &&
  ((side I s.state).parity == decide ((s.base++(s.pre++s.ending)).length%2=1))

def seedArmsCheck (I : Input) (D : Atlas) : Bool :=
  realSeedArms.all (seedArmAccept I D)

theorem seedArm_sound {I : Input} {D : Atlas} (G : Good I D profile)
    (s : RealSeedArm) (h : seedArmAccept I D s = true) (n : ℕ) :
    WellWord I D profile s.state (seedWord s.base (s.pre++s.ending) n) := by
  simp only [seedArmAccept,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at h
  rcases h with ⟨h,pr⟩
  rcases h with ⟨h,bx⟩
  rcases h with ⟨h,⟨za,zs⟩⟩
  rcases h with ⟨h,e⟩
  rcases h with ⟨h,f⟩
  rcases h with ⟨h,a⟩
  rcases h with ⟨h,d2⟩
  rcases h with ⟨dims,d1⟩
  apply seed_wellWord G s.base s.pre s.ending s.state dims.1 _ _ dims.2 _ f
    (by decide +kernel) e (Bool.and_eq_true_iff.mpr ⟨za,zs⟩) bx pr noEmpty n
  · intro d hd
    exact of_decide_eq_true (List.all_eq_true.mp d1 d hd)
  · intro d hd
    exact of_decide_eq_true (List.all_eq_true.mp d2 d hd)
  · exact (noBan_iff _ _).mp (by simpa using a)

theorem all_seed_words_sound {I : Input} {D : Atlas} (G : Good I D profile)
    (h : seedArmsCheck I D = true) (s : RealSeedArm) (hs : s ∈ realSeedArms) (n : ℕ) :
    WellWord I D profile s.state (seedWord s.base (s.pre++s.ending) n) :=
  seedArm_sound G s (List.all_eq_true.mp h s hs) n

#print axioms all_seed_words_sound
end Berstein.TernaryAnnulus.Bands
