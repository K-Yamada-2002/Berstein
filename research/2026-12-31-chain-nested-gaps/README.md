# The two guarded roots cannot cover the 3132 microseparation

31 December 2026, base main `92d338f73e217600475597cf36b237d01e5b2ee9`.
Follow-up to the independently verified [microseparation](../2026-12-31-chain-microseparation/README.md) and the [3132 chain theorem](../2026-12-30-3132/README.md).
This is an exact obstruction for a specified two-root cover and for
the full bounded radius-six defect model, not a classical spectral gap.

## The proposed local cover

The 1,024 finite witnesses in the previous microseparation experiment
fell into two common-root groups, with arbitrary binary continuation
permitted and noncentral height uniformly below the target window:

| Root | Left outward fixed prefix | Right outward fixed prefix | Actual left/right width ratio |
|---|---|---|---:|
| A (radius 5) | 221321121112222111211221 | 122132112111111121222222 | 0.81562614405… |
| B (radius 6) | 221133111121111111111112 | 12221111221112111222112 | 2.09388975088… |

Here a prefix u fixes the image of the full binary continued-fraction
Cantor set by its exact prefix Möbius map. The normalized past shape
is the bottom-left/bottom-right coefficient of its matrix. From the
exact matrices, these shapes are
7602227/10786248 and 4548445/10980729 for A, and
627337/1642388 and 917195/2371509 for B. The actual ruled widths and
normalized probe coordinates are recorded in `geometry.json`.

One could try a table with refined physical shape/ratio bins, but
that does not solve the essential problem here: **the actual union
of these two rooted sumsets has a nonempty exact gap** within the
proposed target. Thus a continuous cover of the entire
(T_per,T_3) using only these roots cannot exist, even with arbitrarily
fine adaptive geometry and complete infinite-tail arithmetic.

## Exact maximal gap at each root

A deterministic rational probe was selected by exact recursive
hull pruning, and both roots excluded it. The actual value is about
4.12604257882887193417594699. Full rational probe:
`5806888693915158753397295358494991/1407374883553280000000000000000000`.
The probe is strictly in both gaps.

The binary Cantor tail extrema are (√3−1)/2 and √3−1, attained by
alternating periods 21 and 12 respectively. Split each pair of
prefix hulls until it is strictly on one side of the probe, retaining
both children. Record the greatest upper and least lower endpoint;
these endpoints are attained by the exact binary extremes. This gives
the following **maximal** gaps of the two actual rooted sumsets:

| Root | Left gap endpoint | Right gap endpoint | Width |
|---|---|---|---:|
| A | 4.12604257882887193417465911561690466065… | 4.12604257882887193417778320869754810249… | 3.12409308064344…×10^-21 |
| B | 4.126042578828871934175946987578727801642237958… | 4.126042578828871934175946993742987236249457350… | 6.16425943460722…×10^-27 |

The B gap is strictly inside the A gap. Thus the exact maximal gap
(a,b) of the union is simply the B gap. Both endpoints are in
Q(√3), with exact coefficients, attaining prefix pair and
alternating tail periods in `exact-roots.json`. Endpoint
periodicity and lower/upper rectangle geometry are independently
checked. The discovery pass visits 83 rectangles at A and 283 at B;
the independent radical-matrix test with a different split policy
visits 99 and 743 respectively. The arithmetic check is exact on
endpoint equalities, not a comparison of truncated decimals.

This is a true *union geometry obstruction*: a failure due to an
inadequate ratio-grid resolution would not provide exact disjoint
hulls at every complete leaf. Here both root gaps are verified directly.
Adding more return moves while retaining only these two rooted
binary sumsets cannot cover the missing open interval.

## The whole radius-six model has the same gap

Let F≤r denote the globally maximal marked values with central 3,
all other 3s inside radius r of that center, and binary digits
elsewhere. Both endpoints above belong to F≤6 and attain strict
central maxima (the radius-six fixed root has its noncentral
guard below the whole window).

The full F≤6 exclusion is independently checked: start with all
729 ternary prefixes of length six per arm, hence 531,441
ordered pairs. The single-arm convex hulls are sorted and strictly
separated, so exact bisection enumerates every pair intersecting
the directed rational enclosure of (a,b). The exclusion of omitted
pairs is certified by the adjacent bisection comparisons.
34 initial pairs survive. On each retained pair independently
evaluate its exact radical matrix hull; prune only if the interval
lies at or below a, at or above b, or a noncentral 3 has a lower
bound strictly above b. Otherwise split alternating literal lengths,
including both legal binary successors. All 6,516 visited
rectangles resolve (3,255 disjoint leaves, 20 noncentral guard
eliminations), maximum prefix length 50. No timeout or depth
cutoff is credited. Equality of each endpoint to the periodic
extremizer is checked separately. Therefore (a,b) is a maximal
gap of **F≤6 itself**, not just of the two chosen roots.

## A third marker realizes a point in the missing window

The radius-seven model produces an explicit all-2-padded witness
strictly inside (a,b), with outward arms:

```
2212132121211111221121221211122222112212122122 |3| 12212331211122112222112121222222112211122221
```

Its value is
4.126042578828871934175946991995362801427153271356341057…,
exactly

```
(104127380549835488198858207321824026527207352516977947
 − 291644633510698054537967682 sqrt(2))
 / 25236622880268677581257124341549287055891529196734919.
```

The three noncentral 3 heights are respectively <4.097, <3.639
and <4.022, and all other positions have digit ≤2 and hence height
<4. The value is in M, and concatenating increasingly long copies
with increasing binary buffers gives L by the finite-defect return
argument (every late high site agrees on increasing radii with
one of these finitely many original high sites; uniform continuity
gives the exact limsup). The same construction applies to the
gap endpoints. The new finite defect also avoids 3132 and 2313.

Thus the fixed two-root cover fails, and enlarging to radius six
still fails. A genuinely different marker, requiring radius seven,
does enter the gap. This does **not** establish any interval
inclusion near this third marker, nor a classical gap anywhere.

## Nested maximal gaps and forced changes of marker

The exact gap of A is also a maximal gap of the **full** F≤5 model,
and contains the B/F≤6 maximal gap strictly. More strikingly, the
same probe belongs to a maximal gap of the full F≤4 model (and
of F≤0 through F≤4, since both endpoints have no further digit 3).
Independent radius-five and radius-four tests use respectively
59,049 and 6,561 initial prefix pairs. They evaluate exact radical
matrix hulls and stop only at disjointness or an impossible
noncentral height, as above. The endpoint gap formulas are in
`maximal4.json` and `exact-roots.json`.

| Model | Exact maximal gap width (decimal guide) | Independent visited |
|---|---:|---:|
| F≤0…F≤4 | 8.03444401047139185679…×10^-14 | 504 |
| F≤5 | 3.12409308064344183296…×10^-21 | 1,820 |
| F≤6 | 6.16425943460721939241…×10^-27 | 6,516 |

The first gap contains the whole (T_per,T_3) microseparation.
Each successive gap is strictly inside its predecessor. Each
endpoint is attained by opposite arms with explicitly stated
alternating period 12 or 21; it satisfies the noncentral guard
and belongs to L∩M by the finite-defect return construction.
The ratio of successive gap widths is approximately 2.57×10^7
then 5.07×10^5, not a stable geometric progression.

There is more structure than just a decreasing list of model
gaps: **all** realizations with one additional allowed defect
radius in the preceding maximal open gap are forced to the same
marker pair, up to reflection. These are complete finite
necessary exclusions; any remaining rectangle with the
specified marker pair is conservatively retained without
claiming that it realizes every height.

| Open gap of preceding model | Next model | forced outward marker pair | initial prefix pairs | initial retained / visited |
|---|---|---|---:|---:|
| F≤4 | F≤5 | 22132 / 12213 | 59,049 | 18 / 1,052 |
| F≤5 | F≤6 | 221133 / 122211 | 531,441 | 34 / 1,806 |
| F≤6 | F≤7 | 2212132 / 1221233 | 4,782,969 | 62 / 6,558 |

For each level use exact bisection over strictly ordered ternary
prefix hulls as before, then exact radical matrix hulls and
noncentral lower bounds. All other marker pairs are eliminated;
edges on the gap endpoints are excluded by exact non-strict
comparisons to the interval boundary. Here the marker pairs
change (one more ternary radius does not merely enlarge the
same binary tails); all share the initial left 22 and right 12,
but there is no claimed periodic or unbounded sequence of such
switches.

### Physical shape multiplicity at each nested scale

Starting from the forced marker in each preceding gap, refine
each arm by binary digits, preserving all rectangles meeting
the target, until the sum of its two hull widths is at most the
width of that target. The directed 2^160 recurrence and the
independent exact radical-matrix verifier agree on all split
counts, leaves, common prefixes and depth ranges (`scale-geometry*
.json`). At this matched relative scale:

| Next radius | Retained possible rectangles (one orientation) | Arm lengths | Common prefix lengths |
|---|---:|---|---|
| 5 | 10 | 21–23 / 23–25 | 13 / 15 |
| 6 | 8 | 38–41 / 35–37 | 24 / 23 |
| 7 | 188 | 43–49 / 42–49 | 12 / 12 |

At radius seven the actual root opens up many more possible
return shapes (at the same relative scale) rather than forcing
a still longer unique common prefix. The common prefixes are
221213212121 and 122123312111; both append arbitrary binary
tails with every noncentral height below 4.097. Their actual
left/right hull width ratio is 0.788369811… and normalized
width fraction 0.440831536…, well away from either degeneracy.
The candidate rectangles at each scale and shape/ratio ranges
are only necessary outer geometry, not actual distinct fibers.

No exact fourth nested gap was found in 1,000 deterministic
radius-seven point probes within the last open gap; the bounded
probe loop completed with no closed exclusion (`nested.jsonl`
is intentionally empty). At finite relative outer subdivisions
64 and 512, the full radius-seven projected hull union has no
hole (18,082 and 165,166 retained rectangles respectively,
including the reflected orientation); the longer 4096 run was
interrupted and is not credited. This is not interval inclusion.

### Closed table attempt on the forced binary tails

We also used the existing verified-positive-control macro-return
discovery test (`macro_bernstein_width.cpp`, copied unchanged)
on the full binary language, with exact forward hull and
past-history boxes allowing an arbitrary earlier ternary or
binary finite past. All legal macro moves of length 1…M are
generated, and their hull/past inclusions are checked by exact
fraction arithmetic. Test settings:

| Past history | Macro length M | Ratio/height grid | Initial mask cells | Empty after rounds |
|---:|---:|---|---:|---:|
| 2 | 2 | 16/128 | 65,536 | 9 |
| 2 | 4 | 16/128 | 65,536 | 9 |
| 3 | 4 | 32/256 | 1,048,576 | 11 |
| 4 | 3 | 16/128 | 1,048,576 | 9 |

All four final masks are identically zero, independently
checked for the expected exact byte length and SHA-256.
At every setting the actual three longer common prefix
pairs above have their physical projective past shapes
inside the generated history boxes and true normalized hull
width ratios inside the grid (`macro-audit.json`). Thus
these matched tests were directly applicable to the three
actual guarded roots, rather than arbitrary shape points.
These are **failed sufficient covering searches**, using the
existing floating discovery predicates; they neither give an
exact necessary obstruction to all such tables nor prove failure
of the third root itself. No empty mask is claimed as a Lean or
exact interval certificate. The exact geometric gaps above, unlike
the table failures, are definitive for the two original rooted
sets and for the full radius≤6 model.

## Reproduce

All scripts use Python 3 standard library, assertions enabled.
Run from this directory:

```sh
python3 -BS roots.py 2000 | diff -u random-probes.jsonl -
python3 -BS exact_roots.py | diff -u exact-roots.json -
python3 -BS independent.py | diff -u independent.json -
python3 -BS geometry.py | diff -u geometry.json -
python3 -BS maximal4.py | diff -u maximal4.json -
python3 -BS nested4.py | diff -u nested4.json -
python3 -BS nested5.py | diff -u nested5.json -
python3 -BS forced5.py | diff -u forced5.json -
python3 -BS forced6.py | diff -u forced6.json -
python3 -BS forced7.py | diff -u forced7.json -
python3 -BS scale_geometry.py | diff -u scale-geometry.json -
python3 -BS scale_geometry_audit.py | diff -u scale-geometry-audit.json -
# Optional witness discovery (elapsed timing fields differ):
python3 -BS chain_escape.py 4.126042578828871934175946989 4.126042578828871934175946992 10
```

The deterministic probe search checks up to 2,000 seeded rationals
with directed 2^192 reciprocal hulls; it found the first jointly
excluded probe at index 155. All unresolved probes carry no claim.
The exact endpoint reconstruction uses the earlier quadratic
arithmetic helper `q3.py`; independent proof `independent.py`
uses rationalized matrices over Q(√3) and directed Q=2^120 square
brackets. Its witness check uses direct exact matrix substitution
over Q(√2), not the discovery's numerical coordinates. Shared
`audit.py` supplies rational matrix bounds and independently
reproduces the chain-separation endpoint brackets. The new width
and shape computation comes from these actual prefixes, not from
assuming nominal ratio bins are realized.

For optional failed macro control replay (timing fields will differ):
```sh
g++ -std=c++17 -O3 macro_bernstein_width.cpp -o macro
python3 binary_graph.py 2 2 binary-k2-m2.graph
python3 binary_graph.py 2 4 binary-k2-m4.graph
python3 binary_graph.py 3 4 binary-k3-m4.graph
python3 binary_graph.py 4 3 binary-k4-m3.graph
./macro binary-k2-m2.graph 16 128 .10 100 macro-binary-k2-m2 2 4 7 > macro2.log
./macro binary-k2-m4.graph 16 128 .10 100 macro-binary-k2-m4 2 4 7 > macro4.log
./macro binary-k3-m4.graph 32 256 .05 100 macro-binary-k3-m4 2 4 7 > macro-k3m4.log
./macro binary-k4-m3.graph 16 128 .10 100 macro-binary-k4-m3 2 4 7 > macro-k4m3.log
python3 macro_audit.py
```
The final zero mask raw bytes are deliberately omitted because the
header and count determine them; the replay checks the actual
generated masks, not recreated counts. Logs and measured times
are retained. For the finite outer experiment run
`python3 -BS outer_mesh.py 64 512` (time fields differ); for the
bounded unsuccessful nested search run `python3 -BS nested.py 1000`.
Neither is credited as an interval proof.

No upstream, interval-registry, or figure changes.
