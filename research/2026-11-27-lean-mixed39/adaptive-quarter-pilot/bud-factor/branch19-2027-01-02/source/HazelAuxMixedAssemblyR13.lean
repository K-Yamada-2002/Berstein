import HazelAuxMixedCoverR13
import HazelAuxLandingR13
import HazelAuxLiftR13

namespace Berstein.HazelAuxMixedAssemblyR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
open Berstein.HazelAuxConditionedR13 Berstein.HazelAuxMixedCoverR13
open Berstein.HazelAuxLandingR13 Berstein.HazelAuxLiftR13

theorem conditioned_bin_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {b : Box} {d : TraceDonor} {k : Int}
    {target : Band} {ds : List (Donated TraceDonor)}
    (hc : conditionedBinCheck row b d k target ds=true) :
    conditionedBinCheck {row with rows:=more} b d k target ds=true := by
  unfold conditionedBinCheck
  have he : conditionedBox {row with rows:=more} b d k=conditionedBox row b d k := rfl
  rw [he]
  unfold conditionedBinCheck at hc
  dsimp only at hc ⊢
  by_cases hn : (conditionedBox row b d k).ratio.2<(conditionedBox row b d k).ratio.1
  · simp [hn]
  · simp only [hn,if_false,Bool.and_eq_true] at hc ⊢
    refine ⟨List.all_eq_true.mpr (fun e hem => ?_),hc.2⟩
    have hh := List.all_eq_true.mp hc.1 e hem
    simp only [Bool.and_eq_true] at hh ⊢
    exact ⟨hh.1,table_mono h hh.2⟩

theorem conditioned_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {b : Box} {d : TraceDonor}
    {target : Band} {bins : Array (List (Donated TraceDonor))}
    (hc : checkAuxConditioned row b d target bins=true) :
    checkAuxConditioned {row with rows:=more} b d target bins=true := by
  unfold checkAuxConditioned at hc ⊢
  simp only [Bool.and_eq_true] at hc ⊢
  exact ⟨hc.1,List.all_eq_true.mpr fun i hi => conditioned_bin_mono h (List.all_eq_true.mp hc.2 i hi)⟩

theorem mixed_donor_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {b : Box} {don : Donated AuxMoveCert}
    (hc : checkAuxMove row b don=true) :
    checkAuxMove {row with rows:=more} b don=true := by
  obtain ⟨band,d⟩ := don
  cases d
  · exact donor_mono h hc
  · exact conditioned_mono h hc

theorem mixed_tree_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {b : Box} {need : List Band} {tree : CoverTree AuxMoveCert}
    (hc : check (checkAuxMove row) b need tree=true) :
    check (checkAuxMove {row with rows:=more}) b need tree=true := by
  induction tree generalizing b need with
  | leaf ds =>
    obtain ⟨hd,hr⟩ := Bool.and_eq_true_iff.mp hc
    exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mpr (fun d hm => mixed_donor_mono h (List.all_eq_true.mp hd d hm)),hr⟩
  | split ds ax k l r ihl ihr =>
    obtain ⟨⟨hd,hl⟩,hr⟩ := Bool.and_eq_true_iff.mp hc |>.imp_left Bool.and_eq_true_iff.mp
    exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
      ⟨List.all_eq_true.mpr (fun d hm => mixed_donor_mono h (List.all_eq_true.mp hd d hm)),ihl hl⟩,ihr hr⟩

def MixedCertificateFamily (rows : Array (List (Nat × Nat))) : Prop :=
  ∀ id, id<2627968 → ∃ tree : CoverTree AuxMoveCert,
    check (checkAuxMove (auxCanonicalRow rows id))
      (auxCanonicalBox (auxCanonicalRow rows id) id) (canonicalNeed rows id) tree=true

theorem mixed_closure_of_family {rows : Array (List (Nat × Nat))}
    (hc : MixedCertificateFamily rows) : AuxClosure rows := by
  intro n hn
  obtain ⟨tree,ht⟩ := hc n.id hn.1
  exact check_aux_mixed_tree_sound ht hn.2.1 hn.2.2 hn.2.1.1 hn.2.1.2.1

theorem infinite_aux_mixed_path {rows : Array (List (Nat × Nat))} {n : Node}
    (hv : validRows rows=true) (hc : MixedCertificateFamily rows) (hn : AuxAdmissible rows n) :
    ∃ seq : Nat→Node, seq 0=n ∧ (∀ k,AuxAdmissible rows (seq k)) ∧
      (∀ k,AuxRel rows (seq k) (seq (k+1))) :=
  infinite_aux_rows hv (mixed_closure_of_family hc) hn

#print axioms mixed_tree_mono
#print axioms infinite_aux_mixed_path
end Berstein.HazelAuxMixedAssemblyR13
