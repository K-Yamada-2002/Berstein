import FivePad
import FiveCase0
namespace Berstein.FiveGuard
open Berstein.GuardCases Berstein.GuardedFamily
inductive Kind where | c0
def profileOf : Kind → Profile
  | .c0 => C0.profile
theorem readyOf (k : Kind) : Ready (profileOf k) := by
  cases k
  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,
      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C0.noncentral⟩
#print axioms readyOf
end Berstein.FiveGuard
