# Longer splices and the shared 4.182835296088381 bottleneck

For every t in [4.1,4.343896680136368212], two ternary words in
X_(t−2⁻⁵⁶) agree on 27 consecutive positions and splice to a word
outside X_(t+2⁻⁵⁶). Thus no list whose longest ban is at most 28
defines a shift between these two full sublevels. Compared with
draft #76 this is 4 extra digits and a larger threshold
separation (2⁻⁸⁰ to 2⁻⁵⁶). The 98,622,211 accepted advances
were separately replayed with explicit ancestor and directed
cross-multiplication checks. At length 27 rather than 28,
the threshold margin can be increased to 2⁻⁵².

As in #76, the common block is the frozen pair of prefixes and
the marked 3. Any factor through the common block of length at
most one more than the block occurs in one parent. The mixed
height inequalities in each advance hold with at least the
recorded outward-rounding margin. The guard from draft #74
bounds every rival below the mark or below the lowest height
in the window. This is a finite stage of an all-length criterion,
not an interval inclusion. A shift defined by any finite list
would be closed under sufficiently long splices; conversely
splice closure at a fixed length forces a presentation by
its permitted words at the next length. In the ternary height
range, an immediate right gap gives a finite-window description
of X_t by uniform convergence of the finite height bounds.
Conversely, on each forbidden cylinder the lower-semicontinuous
supremum of local heights has a strict minimum above t
(compactness); the finite list yields a common right gap.
Thus proving the splice property at every length and every
remaining t would imply the conjectured inclusion.

## Same stall, two unrelated checks

The whole-range 29-digit exclusion attempt and both 2×/10×
absolute-projection probes stalled at the exact same point
3+332938537419019/2⁴⁸ ≈ 4.182835296088381 for the five-ban menu.
Tighter dyadic precision (2⁵⁴) and exploring both recursion
directions at the old entries did not move that local failure.
Other projected windows also hit resource caps; the one-ban
projection stalled separately near 2+√5. No global improvement
of the gap-width bound is claimed here.

The old 16 entries all miss the closed window [t+2⁻⁴⁷,t+2⁻³⁸].
This is an exact outer cover using 731 visits and no undecided
leaves, with continuants applied to the full universal tail
interval [5/19,19/24], without the splice or level checker.
It is a **gap of the prescribed entry family only**.

Adding the single checked stem pair 1321/2232 bypasses it.
The two continued-fraction prefixes in the receipt, completed
by their checked pads and infinitely many 2s, give a common
L/M point strictly inside the missed window. The shared-tail
guard and periodic-cut argument justifying L/M are those in
the companion uniform-error proof. Keeping the new entry in the
17-entry menu also certifies the 29-digit splice stage on
[4.1828349,4.1828357] (669 advances, margin 2⁻⁷⁰).
This does not establish a spectral interval there or the 29-digit
stage elsewhere. Other stems can be screened at other precise stalls.

## Replay

```sh
d=research/2026-12-14-splice-continuation
python3 -B "$d/run.py" --common-arms 26 --margin-bits 8 | diff -u "$d/verification.json" -
python3 -B "$d/run.py" --common-arms 25 --margin-bits 4 | diff -u "$d/stronger-margin.json" -
python3 -B "$d/stall.py" | diff -u "$d/stall.json" -
python3 -B "$d/local.py" --common-arms 27 --margin-bits 16 | diff -u "$d/local.json" -
python3 -B "$d/audit_guards.py"
```

In the whole-range checker the denominator cap is 2³⁰; all
matrix entries are between zero and d, so the input numerator
and denominator are less than 2⁷⁹ and signed 128-bit direct
multiplication by 2⁴⁸ (including directed division) fits.
The local checker uses two 27-bit quotient/remainder steps
instead of forming the product by 2⁵⁴, and raises the
denominator cap to 2³¹. In both checkers any insufficient
ordinary rounding slack gets one extra outward unit; the
audit independently verifies the actual selected bounds and
the ancestry of both shared prefixes.
