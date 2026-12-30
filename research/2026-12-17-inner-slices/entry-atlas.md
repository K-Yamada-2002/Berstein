# Literal tangent annulus: isolate the entry problem

Base: main `ec5021cbbd0fdc652fffdc35e21f962a8f7d67ea` and
the literal tangent experiment `a270a1f26a834ecd8d10e7767a5c0bf773aa5aa0`.
This is the single chart at the point near 4.34354298332611543, not
the left frontier or a statement about all of either spectrum.

## Outer atlas, with a faster independent comparison

Write an entry as `k/ab`: the two tails have the same initial
`1^k`, followed by digits `a,b`, at least one of which is not 1.
Let h denote the coordinate of the literal tangent model. For
`0.00229 <= |h| <= 0.006`, the first departure criterion and sign
reduce the list to even k=2,4,6 on the negative side and odd k=1,3,5
on the positive side. For the criterion, check all legal 3-digit
prefixes starting with 2 or 3 using the raw enclosure [1/4,4/5].
Let m,M uniformly bound the magnitude of their H values below
and above. The checker verifies
`m - q_max * alpha_max * M > 0.006` and
`(1 + q_max) * M * alpha_max^7 < 0.00229`.
The first bound handles a possible opposite sign after at least
one more initial 1; the second handles seven common 1s and
all-1 tails. The sign is that of the earlier departure.

Split each of the two closed bands into 128 equal closed tiles.
For each tile and entry, split the larger possible contribution
until the rectangle is disjoint from the tile or the total
prefix count reaches 34. With a work cap of 15,000 rectangles
per test, an unfinished test **retains** its entry; it does not
discard it. A negative result is therefore a genuine exclusion
for that entry over the whole tile. Cylinder bounds use all tails
in [1/4,4/5], not just the greedy extrema. Replacing fixed-point
backwards rounding by rational endpoint arithmetic gives the
same ordered tile masks and visits (44,224 total).

Only 8 of 23 legal negative entries and 10 of 24 legal positive
entries remain anywhere. Negative `2/21, 4/12, 4/21` remain in
every tile; positive `3/21` is the only entry remaining in every
positive tile. “Remaining” does not assert an actual witness
nor a proof of exact coverage.

## Switches are not needed at the finer certified radius

Run the finder with each of these four entries fixed throughout
its entire sign band. A different verifier recomputes each word's
attained greedy minimum, sorts its guaranteed intervals, and
checks the union. Each **single fixed entry** suffices for distance
at most 2e-8 on its entire sign band. There are respectively
108,644, 108,657, 108,642 and 108,638 witnesses (434,581 total);
no switch among entries is needed even at the finer radius. The
2e-7 control uses 10,861, 10,863, 10,861 and 10,869 witnesses. That does not say the corresponding
root covers an interval with zero error.

As a separate breadth control, exhaustive split to total count 18
in eight tiles per band leaves no outer holes, with minimum open-cell
outer multiplicities 1, 1, 1, 3 in the same order. At total depth 25
all 32 controls hit a 500,000-rectangle cap: adding depth uniformly
proved less informative than narrowing the tiles or using a graph
of reusable certified transitions. Neither breadth control proves
inner coverage.

## Physical check and next step

An independent check pins the physical prefix parities and
denominator shapes, verifies the nonlinear remainder constant
0.004 and physical radius, and checks that the whole outer hull
after 15 extra 1s on both sides exceeds the original guard.
The two existing guard implementations pass again for the common
root: radius 30, 60 noncentral positions, 278/1,274 ordinary visits,
4,096 joins. The original literal annulus finder and independent
witness verifier were also rerun, including both ordered SHA-256
receipts.

The useful next exact test is to start with the common 21 chart
described below, rather than requiring the first witness's
six-entry menu.
Try an inductive cover with directed overlap margins; a cap or
finite hull cover still does not resolve exact closure. No new
interval, spectral gap or interval endpoint is claimed.

## Replay

From the repository root, Python 3.10+ with assertions enabled;
Node is needed for the second full guard check.

```sh
d=research/2026-12-17-inner-slices
python3 -B "$d/entry_global.py" 128 34 15000 | diff -u "$d/entry-global.json" -
python3 -B "$d/entry_global.py" --fraction 128 34 15000 | diff -u "$d/entry-global.json" -
python3 -B "$d/restricted_entry.py" 2e-7 | diff -u "$d/restricted-7.ndjson" -
python3 -B "$d/restricted_entry.py" 2e-8 | diff -u "$d/restricted-8.ndjson" -
python3 -B "$d/transport_check.py"
python3 -B "$d/shape_pressure.py" 18
```

See [the original note](literal-annulus.md) for the full two-band
2e-8 witness replay and
[the guard code](../2026-12-15-bridge/corner.py) for the root check.

## One common chart for three entries, and a limit on Hall's shortcut

For the `21` entries put
`C21 = H({tails starting with 2}) + q H({tails starting with 1})`,
where both tails start in context 111. Adding any number k of
initial 1s keeps this context, and
`H(F_1^k x)=(-alpha)^k H(x)`. Thus the contributions of `2/21`,
`3/21`, and `4/21` are exactly the same sum scaled by
`(-alpha)^k`. Their three inverse target bands overlap because
`0.00229 < alpha * 0.006`. It suffices to solve **one** connected
target in C21, ranging in absolute value from
`0.00229/alpha^2` to `0.006/alpha^4` (both original endpoints and
the seams matter in an exact proof). Verified rational values
[0.015696, 0.281872] lie strictly inside that target. The three
2e-8 receipts for the 21 entries imply distance less than
9.4e-7 from C21 throughout that rescaled rational interval.

Do not try to show the entire convex hull of this C21 is inside
the sum: the closed interval [-0.010980,-0.010704] is excluded.
It is strictly inside that hull but outside the reduced target.
Both the outward integer and direct rational check exhaust the
same 77 rectangles. This is a gap in the **restricted tangent
sum only**, not a spectrum gap.

For each of the four fixed entries, two explicit cylinder gaps
certify thickness upper bounds 0.257961 and 0.255391, possibly
swapped. The gap-to-boundary bridge can be shorter than its
distance to the hull edge but not longer; hence their product is
less than 0.066. The classical sufficient threshold of the
Newhouse gap lemma cannot be obtained just by applying it to
these two whole arm sets. This does not exclude interval
inclusion in their sum, or a different proof using subsets
or local splits. Replay the eight displayed gap witnesses
and the restricted-sum exclusion independently with:

```sh
python3 -B "$d/thickness_control.py" | diff -u "$d/thickness.ndjson" -
python3 -B "$d/common_entry_check.py"
```
