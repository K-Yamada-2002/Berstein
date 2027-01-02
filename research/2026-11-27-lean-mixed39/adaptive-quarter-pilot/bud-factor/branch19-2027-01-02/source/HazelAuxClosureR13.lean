import HazelAuxLandingR13

/-! The entire ordinary auxiliary table can be assembled from per-row
local cover certificates. The resulting infinite parameter path
requires no separate rank descent or mark-protection census. -/
namespace Berstein.HazelAuxClosureR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
open Berstein.HazelAuxLandingR13

def LocalCertificateFamily (rows : Array (List (Nat × Nat))) : Prop :=
  ∀ id, id<2627968 → ∃ tree : CoverTree TraceDonor,
    check (checkAuxDonor (auxCanonicalRow rows id))
      (auxCanonicalBox (auxCanonicalRow rows id) id) (canonicalNeed rows id) tree=true

theorem aux_closure_of_family {rows : Array (List (Nat × Nat))}
    (hc : LocalCertificateFamily rows) : AuxClosure rows := by
  intro n hn
  obtain ⟨tree,ht⟩ := hc n.id hn.1
  exact check_aux_tree_sound ht hn.2.1 hn.2.2 hn.2.1.1 hn.2.1.2.1

theorem infinite_aux_path_of_family {rows : Array (List (Nat × Nat))} {n : Node}
    (hv : validRows rows=true) (hc : LocalCertificateFamily rows) (hn : AuxAdmissible rows n) :
    ∃ seq : Nat→Node, seq 0=n ∧ (∀ k,AuxAdmissible rows (seq k)) ∧
      (∀ k,AuxRel rows (seq k) (seq (k+1))) :=
  infinite_aux_rows hv (aux_closure_of_family hc) hn

#print axioms aux_closure_of_family
#print axioms infinite_aux_path_of_family
end Berstein.HazelAuxClosureR13
