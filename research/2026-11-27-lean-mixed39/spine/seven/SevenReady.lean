import SevenPad
import SevenCase0
import SevenCase1
import SevenCase2
import SevenCase3
import SevenCase4
import SevenCase5
import SevenCase6
import SevenCase7
namespace Berstein.SevenGuard
open Berstein.GuardCases Berstein.GuardedFamily
inductive Kind where | c0 | c1 | c2 | c3 | c4 | c5 | c6 | c7
def profileOf : Kind → Profile
  | .c0 => C0.profile
  | .c1 => C1.profile
  | .c2 => C2.profile
  | .c3 => C3.profile
  | .c4 => C4.profile
  | .c5 => C5.profile
  | .c6 => C6.profile
  | .c7 => C7.profile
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
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C6.noncentral⟩
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C7.noncentral⟩
#print axioms readyOf
end Berstein.SevenGuard
