import UpperRelease
import PatchedSpine
import SecondCombined

namespace Berstein.Release452
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus
open Berstein.GuardedSpine

structure Table where
  I : Input
  D : Atlas
  A : ByteArray
  cells : Nat → List Cell

structure CoreOK (t : Table) : Prop where
  succ : ∀ g < t.I.states*t.I.states, SparseGrouped.checkGeometry t.I t.A g (t.cells g) = true
  ratios : ∀ i < t.I.states, SparseGraph.checkRatios (side t.I i) = true

structure NineOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ c ∈ FloorNine.guards,
    checkAtlas t.I t.D (FixedFloorGuard.profile false c.left c.right) = true
  entry : FixedFloorGuard.cover false FloorNine.guards FloorNine.rows FloorNine.span t.I t.D t.A = true

structure AtomicOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ c ∈ FloorAtomic.guards,
    checkAtlas t.I t.D (FixedFloorGuard.profile true c.left c.right) = true
  entry : FixedFloorGuard.cover true FloorAtomic.guards FloorAtomic.rows FloorAtomic.span t.I t.D t.A = true

structure ShortOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ c ∈ Short313Release.guardCases,
    checkAtlas t.I t.D (Short313Guard.profile c.left c.right) = true
  entry : Short313Release.cover t.I t.D t.A = true

structure AnnulusOK (t : Table) : Prop extends CoreOK t where
  dim : t.I.states = 30
  atlas : checkAtlas t.I t.D Guard.profile = true
  reuseAtlas : ∀ b : Bool, checkAtlas t.I t.D (AnnulusReuse.profileOf b) = true
  labels : Bands.atlasLabelsOK t.I t.D = true
  arms : Bands.seedArmsCheck t.I t.D = true
  addresses : AnnulusAddresses.allAddresses t.I t.A = true
  reuseEntry : AnnulusReuse.covered t.I t.D t.A = true
  oldEntry : WideRoot.coveredWide t.I t.D t.A Guard.profile FiniteGraft.span FiniteGraft.roots = true

structure UpperOK (t : Table) : Prop extends CoreOK t where
  atlas : ∀ i : Fin 3, checkAtlas t.I t.D
    (UpperGuard.profile i (UpperRelease.caseAt i).left (UpperRelease.caseAt i).right) = true
  entry : UpperRelease.cover t.I t.D t.A = true

/-- End-to-end *conditional* theorem. No existence of successful full
table replay is manufactured inside the kernel. Each premise is the
success condition of one numerical check on one fixed data input. -/
theorem to452
    (r46 r43 r39 seven five nine atom short ann upper : Table)
    (h46 : R46Guard.acceptSharp r46.I r46.D r46.A r46.cells = true)
    (h43 : GuardedFamily.accept r43.I r43.D r43.A R43Guard.p0 R43Guard.span R43Guard.roots r43.cells = true)
    (h39 : R39Guard.acceptMixed r39.I r39.D r39.A r39.cells = true)
    (h7 : SymmetricRoot.accept seven.I seven.D seven.A SevenGuard.p0 SevenGuard.span SevenGuard.roots seven.cells = true)
    (h5 : SymmetricRoot.accept five.I five.D five.A FiveGuard.p0 FiveGuard.span FiveGuard.roots five.cells = true)
    (h9 : NineOK nine) (ha : AtomicOK atom) (hs : ShortOK short) (hn : AnnulusOK ann) (hu : UpperOK upper) :
    Set.Icc (R46Guard.profile.cap : ℝ) (113/25 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  have left := patched_spine_sound r46.I r43.I r39.I seven.I five.I
    r46.D r43.D r39.D seven.D five.D r46.A r43.A r39.A seven.A five.A
    r46.cells r43.cells r39.cells seven.cells five.cells h46 h43 h39 h7 h5
  have b9 := FixedFloorGuard.nine_sound nine.I nine.D nine.A nine.cells h9.atlas h9.entry h9.succ h9.ratios
  have ba := FixedFloorGuard.atomic_sound atom.I atom.D atom.A atom.cells ha.atlas ha.entry ha.succ ha.ratios
  have bs' := Short313Release.capped_short313_sound short.I short.D short.A short.cells hs.atlas hs.entry hs.succ hs.ratios
  have bs : Set.Icc (4472137/1000000 : ℝ) (450929088/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
    norm_num [Short313Release.bandSpan,Short313Guard.cap,Short313Roots.span] at bs' ⊢
    exact bs'
  have bn := AnnulusReuse.joined_sound ann.I ann.D ann.A ann.cells
    hn.dim hn.atlas hn.reuseAtlas hn.labels hn.arms hn.addresses hn.reuseEntry hn.oldEntry hn.succ hn.ratios
  have right := Short313Release.joined_bands bs bn
  have join9 : (2234197653/500000000 : ℝ) ≤ (FiveGuard.span.hi : ℝ) := by
    norm_num [FiveGuard.span]
  have joinS : (4472137/1000000 : ℝ) ≤ (223607/50000 : ℝ) := by norm_num
  exact UpperRelease.join_to452 (FixedFloorGuard.Icc_join joinS
    (FixedFloorGuard.Icc_join le_rfl (FixedFloorGuard.Icc_join join9 left b9) ba) right)
    (UpperRelease.upper_sound upper.I upper.D upper.A upper.cells hu.atlas hu.entry hu.succ hu.ratios)

theorem rational_to452
    (h : Set.Icc (R46Guard.profile.cap : ℝ) (113/25 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    Set.Icc (218683839403/50000000000 : ℝ) (113/25 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  simpa [R46Guard.profile] using h

theorem exact53_to452
    (r53 r52 r7 w13 : Table)
    (h53 : SecondGuard.acceptSharp r53.I r53.D r53.A r53.cells = true)
    (h52 : OutwardGuard.acceptSharp r52.I r52.D r52.A r52.cells = true)
    (h7 : R7Receipt.accept r7.I r7.D r7.A r7.cells = true)
    (h13 : W13Receipt.accept w13.I w13.D w13.A w13.cells = true)
    (newRight : Set.Icc (R46Guard.profile.cap : ℝ) (113/25 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    Set.Icc SecondGuard.peakCap (113/25 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  exact FixedFloorGuard.Icc_join (by norm_num [R46Guard.profile,W13RootData.span])
    (SecondGuard.four_releases_sound r53.I r52.I r7.I w13.I r53.D r52.D r7.D w13.D
      r53.A r52.A r7.A w13.A r53.cells r52.cells r7.cells w13.cells h53 h52 h7 h13) newRight

#print axioms to452
#print axioms rational_to452
#print axioms exact53_to452
end Berstein.Release452
