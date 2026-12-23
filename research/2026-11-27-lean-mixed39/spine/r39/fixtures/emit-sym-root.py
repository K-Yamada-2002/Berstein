from pathlib import Path
src=Path('../lean_r7_20261205/RootBridge.lean').read_text()
a=src.index('def checkBandRoot ');b=src.index('theorem shapeQ_cast',a)
t=src[a:b].replace('def checkBandRoot','def checkSymRoot').replace('let c := B.chart','let c := widen B.chart')
t=t.replace('  ready p c &&','  ready p c && decide (l = r ∧ c.arms.left = c.arms.right) &&')
t=t.replace('  qSub c.ratioBin ⟨cutQ I k,cutQ I (k+1)⟩ &&','  qSub ⟨1,1⟩ ⟨cutQ I k,cutQ I (k+1)⟩ &&')
a=src.index('theorem entry_of_root ');b=src.index('def checkRoots',a)
u=src[a:b].replace('theorem entry_of_root','theorem entry_sym_root').replace('checkBandRoot','checkSymRoot').replace('let c := B.chart','let c := widen B.chart')
u=u.replace('obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨readyB,dim⟩,pl⟩,pr⟩,phys⟩,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,rows⟩ := H',
            'obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨readyB,sym⟩,dim⟩,pl⟩,pr⟩,phys⟩,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,rows⟩ := H')
a=u.index('  have cutlo');b=u.index('  have Hmono',a)
u=u[:a]+'''  have cutlo : G.model.cuts k ≤ 1 := by exact_mod_cast cut.1
  have cuthi : (1 : ℝ) ≤ G.model.cuts (k+1) := by exact_mod_cast cut.2
  have hl := wellword_intro I D p li c.arms.left hli ready.lt ready.ll sl wshape.1 wshape.2.2.1
  have hr := wellword_intro I D p ri c.arms.right hri ready.rt ready.rl sr wshape.2.1 wshape.2.2.2
  have sym₀ : li = ri := sym.1
  have sym₁ : c.arms.left = c.arms.right := sym.2
  have ratio_one : scale G.model ri c.arms.right / scale G.model li c.arms.left = 1 := by
    rw [← sym₀, ← sym₁]
    exact div_self (scale_pos G.model li c.arms.left).ne'
  have ratio : scale G.model ri c.arms.right / scale G.model li c.arms.left ∈
      Set.Icc (G.model.cuts k) (G.model.cuts (k+1)) := ratio_one ▸ ⟨cutlo,cuthi⟩
'''+u[b:]
u=u.replace(':= ratio_one ▸ ⟨cutlo,cuthi⟩',':= by\n    rw [ratio_one]\n    exact ⟨cutlo,cuthi⟩')
x='''import GuardedFamilyReceipt

namespace Berstein.SymmetricRoot
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels Berstein.ProfilePaths
open Berstein.RootBridge Berstein.GuardedFamily
set_option maxHeartbeats 1400000

/-- The chart proof's wide auxiliary ratio is used only for its enclosure.
When both arms are literally identical in the same atlas state, the
physical entry ratio is exactly 1, not a quotient of unrelated boxes. -/
def widen (c : Chart) : Chart := { c with ratioBin := ⟨1/25,25⟩ }

'''
x+=t+u+'''def checkAnyRoot (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile) (B : RootBand) : Bool :=
  checkBandRoot I D alive p B || checkSymRoot I D alive p B

theorem entry_any {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (B : RootBand) (H : checkAnyRoot I D alive p B = true)
    {x : ℝ} (hx : B.physical.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  rcases Bool.or_eq_true_iff.mp H with h | h
  · exact entry_of_root G B h hx
  · exact entry_sym_root G B h hx

'''
ref=Path('r43-delivery/GuardedFamilyReceipt.lean').read_text()
t=ref[ref.index('def checkGrafts'):ref.index('theorem rooted_both')].replace('checkBandRoot I D alive B.profile B.entry','checkAnyRoot I D alive B.profile B.entry')
u=ref[ref.index('theorem family_sound'):ref.index('#print axioms atlas_same_bans')].replace('checkBandRoot I D alive B.profile B.entry','checkAnyRoot I D alive B.profile B.entry').replace('entry_of_root G B.entry','entry_any G B.entry')
x+=t+u+'''#print axioms entry_sym_root
#print axioms family_sound
end Berstein.SymmetricRoot
'''
x=x.replace('open Berstein.RootBridge Berstein.GuardedFamily','open Berstein.RootBridge Berstein.GuardedFamily Berstein.TernaryMarkovReceipt')
# Resolve the local function name in the theorem head, without importing a duplicate theorem.
Path('SymmetricRoot.lean').write_text(x)
