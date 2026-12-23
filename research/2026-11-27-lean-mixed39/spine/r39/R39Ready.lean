import R39Pad
import R39Case0
import R39Case1
import R39Case2
import R39Case3
import R39Case4
import R39Case5
namespace Berstein.R39Guard
open Berstein.GuardCases Berstein.GuardedFamily
inductive Kind where | c0 | c1 | c2 | c3 | c4 | c5
def profileOf : Kind → Profile
  | .c0 => C0.profile
  | .c1 => C1.profile
  | .c2 => C2.profile
  | .c3 => C3.profile
  | .c4 => C4.profile
  | .c5 => C5.profile
theorem readyOf (k : Kind) : Ready (profileOf k) := by
  cases k
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C0.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C1.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C2.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C3.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C4.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C5.noncentral⟩
#print axioms readyOf
end Berstein.R39Guard
