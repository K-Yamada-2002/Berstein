import HazelAuxDonorR13

/-! A sparse replay may leave unreferenced rows empty. Enlargement of
the R13 supply mask cannot invalidate a verified local witness. The
parent target is kept fixed, not enlarged by this theorem. -/
namespace Berstein.HazelAuxLiftR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelAuxDonorR13

def SupplySub (rows more : Array (List (Nat × Nat))) : Prop :=
  ∀ (i : Nat) (p : Nat × Nat), p∈(rows[i]?.getD []) → p∈(more[i]?.getD [])

theorem table_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {d : TraceDonor} {k : Int}
    (hc : auxTableCheck row d k=true) :
    auxTableCheck {row with rows:=more} d k=true := by
  unfold auxTableCheck at hc ⊢
  dsimp at hc ⊢
  obtain ⟨p,hp,hcheck⟩ := List.any_eq_true.mp hc
  exact List.any_eq_true.mpr ⟨p,h _ p hp,hcheck⟩

theorem donor_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {box : Box} {d : Donated TraceDonor}
    (hc : checkAuxDonor row box d=true) :
    checkAuxDonor {row with rows:=more} box d=true := by
  unfold checkAuxDonor at hc ⊢
  simp only [Bool.and_eq_true] at hc ⊢
  refine ⟨hc.1,?_⟩
  apply List.all_eq_true.mpr
  intro i hi
  exact table_mono h (List.all_eq_true.mp hc.2 i hi)

theorem tree_mono {row : RowData} {more : Array (List (Nat × Nat))}
    (h : SupplySub row.rows more) {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    (hc : check (checkAuxDonor row) box need tree=true) :
    check (checkAuxDonor {row with rows:=more}) box need tree=true := by
  induction tree generalizing box need with
  | leaf ds =>
    obtain ⟨hd,hr⟩ := Bool.and_eq_true_iff.mp hc
    exact Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mpr (fun d hm => donor_mono h (List.all_eq_true.mp hd d hm)),hr⟩
  | split ds ax k l r ihl ihr =>
    obtain ⟨⟨hd,hl⟩,hr⟩ := Bool.and_eq_true_iff.mp hc |>.imp_left Bool.and_eq_true_iff.mp
    exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
      ⟨List.all_eq_true.mpr (fun d hm => donor_mono h (List.all_eq_true.mp hd d hm)),ihl hl⟩,ihr hr⟩

#print axioms table_mono
#print axioms tree_mono
end Berstein.HazelAuxLiftR13
