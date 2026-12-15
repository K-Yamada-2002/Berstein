# Finite menu and ratio diagnostic for the 17-ban ridge

Status: **exploratory**. No new interval, no spectral gap, and no change to
the interval ledger. This follows the failed closure pilot in
[wide-step](../2026-12-15-wide-step/experiments.md) and the separate
[bridge](../2026-12-15-bridge/) analysis. It does not use either search mask.

Use the same 17 bans and physical entry `12211 / 11132` as in
[the ridge receipt](../2026-12-15-wide-step/ridge.json). On the physical
window [4.343461952988399153, 4.343891464532065090], consider only
representations obtained by continuing those two arms. A **fixed menu**
lists ordered pairs of two further digits, with all legal infinite
continuations then allowed. Four rational targets in receipt.json have
pairwise-disjoint sets of possible menu entries, even allowing all the
outward cylinder hulls at depth six past the original pair. Consequently
no menu of three or fewer entries can cover this window by this
construction. This does not say all four targets are realized.

Eight four-entry menus pass the finite outer test over the entire window
(47 at depth two; eight at depths four and six). One keeps a single
left prefix, `1221111`, and uses the four right prefixes `1113211`,
`1113212`, `1113221`, `1113222`. The receipt gives a four-piece
schedule for its finite *outer* union. This is a shortlist for an
inner-closure attempt, not evidence that any particular piece is an
interval. At depth six the test used 118,818 contributing rectangles.

## Physical ratio conditioning

Write a prefix map as (a x + b)/(c x + d), with determinant ±1, and
write y for its output. The continuant factor c x + d is
1/|a - c y|. At the new seven-digit pair both determinants are negative.
For the left output u, the right output v, and the cut u + v = q - 3,
the squared left/right continuant ratio is
`((a_R - c_R v)/(a_L - c_L u))^2`.
It decreases in u and increases in v. Intersect a rectangle of possible
outputs with the cut before taking the ratio bounds. This retains the
physical anticorrelation that is lost if the two arms are bounded
independently. At q = 4.343690085488828 the branch
`1221111 / 1113211` occupies only bins -42, -41, -37, -36 at the
depth-six outer level, versus -63 through -9 without height conditioning
(pitch 509/500; closed bins include ties). At the other three controls
the unique representatives of the displayed menu have three, six, and
seven surviving bins. These bins describe the **instantaneous** factor at
the target, not the kernel's normalized ratio at the extremal tails;
the indices must not be substituted directly into the current kernel.

## Falsification of the literal four-piece schedule

A finer directed grid run near the three proposed switches found
holes in the outgoing branch on the first two assigned pieces.
[seam-check.py](seam-check.py) independently certifies two **closed
excluded intervals** strictly inside those assigned pieces, by
exact rational cylinder pruning to 17 total digits on each arm.
An inward subset of each exclusion is:

* `1221111 / 1113212`: [4.3434854285603, 4.3434854285639].
* `1221111 / 1113211`: [4.3437070494101, 4.3437070512286].

The literal coarse schedule is therefore impossible. The incoming
branches had no hole in the directed grid window of radius about
5 × 10⁻⁹ around each switch. This supports trying earlier switches
or local patching, but does not establish that the schedule can
be repaired. These are exclusions for the named restricted branches
only, not for the four-entry union or either spectrum.

## Replay and next step

From the repository root:

```sh
d=research/2026-12-15-ridge-menu
python3 -B "$d/ridge-menu.py" | diff -u "$d/receipt.json" -
python3 -B "$d/physical-bins.py" | diff -u "$d/bins.json" -
python3 -B "$d/seam-check.py" | diff -u "$d/seams.json" -
```

All projections and comparisons are rational. The proper-prefix
automaton has no dead states; the free tail enclosure [1/4,4/5] is
invariant and its one-digit images are disjoint, allowing greedy
extremal tails. The menu checker also independently sweeps the actual
interval list for every winning menu. A temporary different
fixed-point DFS with directed rounding at 59 bits, stopped at 17 total
digits per arm, reproduced the four support sets (871 / 1436 / 2773 /
2833 surviving rectangles, in control order). No claim of inner
coverage follows from the latter either.

The next closure trial can use the four scheduled physical windows and
recompute their prefix-specific bands, retaining height and the state
ratio together through each child. Before attaching a whole fixed mask,
test a small physical band immediately after each switch and check exact
overlap. If using the current checker unchanged, transport the ratio
back to its original normalization first. Guard, complete certified
successor closure and infinite realization are still required.

Input: main 47a99548931e97a56a1080ac0fe3f8acc6139a6f; upstream
3d149dc34f94e67fee0bd2a9a51642a9ba8fd537 read-only. The final exact depth
atlas and ratio replay took about 9 and 1 seconds wall respectively.
A broad adaptive DFS was capped for the finer depths; no conclusion
uses a prematurely stopped traversal.
