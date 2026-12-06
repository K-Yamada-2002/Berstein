import R43Pad
import R43C0
import R43C1
import R43C2
import R43C3
import R43C4
import R43C5
import R43C6
namespace Berstein.R43Guard
open Berstein.GuardCases Berstein.GuardedFamily
inductive Kind where | c0 | c1 | c2 | c3 | c4 | c5 | c6
def profileOf : Kind → Profile
  | .c0 => C0.profile
  | .c1 => C1.profile
  | .c2 => C2.profile
  | .c3 => C3.profile
  | .c4 => C4.profile
  | .c5 => C5.profile
  | .c6 => C6.profile
theorem readyOf (k : Kind) : Ready (profileOf k) := by
  cases k
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C0.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C1.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C2.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C3.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C4.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C5.noncentral⟩
  · exact ⟨nonempty_bans _ _, non_two_bans _ _, short_bans _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _, pad_legal _ _, C6.noncentral⟩
#print axioms readyOf
end Berstein.R43Guard
