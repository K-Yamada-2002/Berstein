# Periodic pivots in the two fixed tangent sums

This follows [the common-entry reduction](../entry-atlas.md) in draft
#98 at `bba2df5958b077bbcdef1e76e824476cd259a1d0`. Main was
`ec5021cbbd0fdc652fffdc35e21f962a8f7d67ea`; upstream is unchanged.
This concerns a restricted tangent sum, not heights of the full
Lagrange or Markov spectrum.

## What was measured and what was proved

Let g=(sqrt(5)-1)/2, alpha=g², H(x)=(x-g)(1+g²)/(1+gx), and
K be the ternary tails in context 111 for the pinned 17 bans. Let
T_r = H(K)+r H(K) and C_ab(r) restrict the starting digits to a,b.
The old literal r=q is about 1.145865534967692.

Instead of increasing the total word length uniformly, sweep with a
maximum cylinder *width* and zoom only on slabs with the least
outer-cover multiplicity. At width 0.0005, 9,091 outer rectangles
reach [-0.281872,-0.015696] in C21(q). Only three open slabs have
multiplicity one. Each remains narrow and resolves to a pair of
eventually all-1 tails when zoomed to width 1e-22. For the new
C12(r) described below there are 7,725 rectangles on the narrower
test band [-0.281872,-0.0411], and two analogous single slabs, both
resolved to eventually all-1 pairs. These are finite observations,
not a global classification of all places where a cover could fail.

The five exact pivots and their local derivative ratios are:

| Sum | Tail prefixes before all 1s | Normalized pivot | New positive ratio r |
|---|---|---:|---:|
| C21(q) | 232 / 13 | −0.022144759887910829697 | r₁ ≈ 0.90467243608175309047 |
| C21(q) | 2 / 12 | −0.148413809422419709793 | exactly q |
| C21(q) | 23 / 132 | −0.029421530457672707076 | exactly q |
| C12(r₁) | 12 / 2 | −0.137958963879670989501 | exactly r₁ |
| C12(r₁) | 112 / 2 | −0.277279188881774025409 | exactly r₁ |

For each pivot two different directed-arithmetic checks using raw
cylinders prune *all* competitors outside the stated finite
rectangle (see `periodic.json`). An alternative split by prefix
length is also checked. The pruning has positive separation, so it
isolates a collar, not just a point. It does not rely on extremal
tails being greedy. The separate scouting sweep does use greedy
extrema, justified by strict ordering of the digit images on
[1/4,4/5]; all allowed finite prefixes extend since the context
graph has no dead state.

## Exact collar argument and the remaining obligation

For the aligned words a,b in the receipt, define
A_w = cg+d+g(ag+b), where the letters on the right are the entries
of the continued-fraction matrix of w. In the H-coordinate the
map w, measured from its value at g, is exactly
`sign(w) D_w H(x)/(1+B_w H(x))`, with
D_w=(1+g²)²/A_w², sign(w)=(-1)^len(w), and
B_w=(c+ga)/A_w-g/(1+g²). The words in each row have equal
parity, both end in context 111, and may append any equal number
n of 1s. The identity H(F_1^n x)=(-alpha)^n H(x) shows that the
limiting ratio is r D_b/D_a. On four rows A_a=A_b in Z[g]
(g²=1-g), so the ratio really returns to its input, not just to
the same numerical bin. For the other row, its exact ratio is
q(A_a/A_b)² with the first row's aligned words.

If a tail first leaves 1 at index m and the other later, the
first contribution dominates the other by more than 0.007 D_a
alpha^m. If both leave at the same index the contributions have
the same sign; the same bound holds. The checks use
0.191 < -H(x) < 0.416 on a first non-1 cylinder, alpha<0.382,
0.90<r<1.15, and |B_w|<0.000064. Therefore the point itself has
a unique pair of representations in the corresponding restricted
sum. Moreover for n≥15, any representation of a point at
distance ≤0.006 D_a alpha^n from the pivot lies in the isolated
rectangle and has at least n further initial 1s on both sides.
After scaling by sign(a) D_a (-alpha)^n the discrepancy from
T_r is at most 0.000028 alpha^n, in **both** directions (forward
for every pair of tangent tails, and reverse for every actual point
in that collar). In particular a certified open annular gap in T_r
would force holes arbitrarily close to that pivot **in the
restricted sum only**. The reverse direction is why finite
scouting cannot just ignore these collars.

Conversely, even an exact cover for the *limiting* ratio alone
would not settle the perturbed collars: B_a and B_b are nonzero.
A proof needs coverage uniformly for shape perturbations, or an
inductive cover that explicitly retains their transport. Treat
the two weights q and r₁ as a candidate small return network, not
a closed finite certificate. More pivots could appear elsewhere.

## New ratio: fixed-entry controls

For T_(r₁), both annuli 0.00229 ≤ |h| ≤ 0.006 are covered to
distance 2e-8 by attained points. The unrestricted run uses
111,014 and 111,060 witnesses. A second run uses only 4/12 for
negative h and 3/12 for positive h: 111,023 and 111,060 witnesses.
The directed finder, direct-rational verifier, and independent
matrix/word verifier are separate from the geometric argument.
Via the five pivot collars and the earlier q receipt, the relative
distance bound there is below 1e-5 at all sufficiently small scales
(use n≥15 and the 0.000028 alpha^n remainder).

An outer atlas (32 tiles per sign) retains 2/12, 4/12, 4/21
throughout the negative annulus and only 3/12 throughout the
positive annulus. Retention does not imply coverage. In fact
2/12 has an exact, attained-endpoint gap
(-0.002562776809072589914…, -0.002559812203385998584…),
width about 2.965e-6, inside its own hull. All 58 rectangle visits
agree in two arithmetic paths. A 4/12 witness lands strictly
inside its certified hole, so this is not a gap of T_(r₁).
It eliminates a plausible fixed entry that had passed the coarse
outer screen. The 3/12 and 4/12 inverse annuli overlap because
0.00229 < 0.006 alpha; the two fixed entries reduce to one interval
question in C12(r₁), with magnitudes from 0.00229/alpha³ through
0.006/alpha⁴. Its two presently detected narrow pivots return to
r₁ again. No interval or gap of either full spectrum is claimed.

## Replay

Run with assertions enabled, Python 3.10+, from this directory.
`bans.json` is a copy of the `bans` array in
`../../2026-12-15-wide-step/ridge.json`.

```sh
set -eu
python3 periodic_pivots.py | diff -u periodic.json -
python3 annulus_entries.py | diff -u annulus-entries.ndjson -
python3 entry_gap.py | diff -u entry-gap.json -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 new_annulus.py 2e-8 "$tmp/w.tsv" --negative 4/12 --positive 3/12 > "$tmp/fixed.log"
python3 new_annulus.py --verify 2e-8 "$tmp/w.tsv" --negative 4/12 --positive 3/12 >> "$tmp/fixed.log"
diff -u fixed4-8.log "$tmp/fixed.log"
python3 audit_annulus.py "$tmp/w.tsv" fixed4-8.log 2e-8 4/12 3/12
# Optional unrestricted control:
python3 new_annulus.py 2e-8 "$tmp/u.tsv" > "$tmp/full.log"
python3 new_annulus.py --verify 2e-8 "$tmp/u.tsv" >> "$tmp/full.log"
diff -u annulus8.log "$tmp/full.log"
```

To reproduce the scout: `python3 bottlenecks.py .0005`;
`python3 recurse.py` and `python3 second_pivots.py` replay the
two finite zooms. The cap is an exception, never an exclusion.
The focused scout intentionally samples only the low outer
multiplicity regions. A negative result there is not evidence
that branching complexity is exhausted globally.

Fast regression: `sh replay-smoke.sh` includes rejection of a
retagged witness. Timings from the December 18 evening run (JST):
cloud work started at 22:03; the unrestricted 2e-8 finder and
rational replay took 35.223 s and 6.533 s elapsed, and the fixed
finder, rational replay and separate word audit took 28.746 s,
6.431 s and 32.547 s. Some jobs overlapped; these values are not a
sum or an estimate of active session length. No external compute.
