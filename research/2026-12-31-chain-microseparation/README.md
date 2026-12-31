# The 3132-chain microseparation is populated by other finite defects

31 December 2026, base `92d338f73e217600475597cf36b237d01e5b2ee9`.
This is a new restricted-model obstruction and explicit common spectral
point result, not an interval inclusion or classical gap.

The [3132 occurrence and chain theorem](../2026-12-30-3132/README.md)
gives two successive minimum heights for configurations containing
`CVC` (C=313313, V=21322132223122312):

```
T_per = 4.1260425788288719341062133640135645469...
T_3   = 4.1260425788288719342678640235211092431...
T_3 - T_per = 1.61650659507544696... × 10^-19
```

No nonperiodic configuration containing CVC has its maximum strictly
between them. This alone says nothing about configurations avoiding it.
We explicitly find many such configurations strictly within this
microseparation (and nearby).

## Radius-four restricted obstruction

Let F≤r be the globally maximal marked heights at a 3 in a ternary
bilateral word with every other 3 at distance at most r; exteriors
beyond r use only digits 1 and 2. In particular F≤0 allows no other 3.
The entire closed interval

```
[4.12604257882887193410, 4.12604257882887193427]
```

containing both T_per and T_3 is disjoint from F≤4. This is sharper than
simply excluding CVC (much longer than radius four); it says **all**
such short finite defects cannot even account for one height in this
window. It does not exclude other representations in M.

The independent audit forms all 81 possible ternary four-digit
prefixes of each outward arm, hence **6,561** ordered pairs.
Each binary exterior tail lies in
[(√3−1)/2,√3−1]. This interval is invariant under the two binary
digit maps, and the endpoints are actually attained by alternating
binary tails. Directed rational brackets are obtained by integer
square root at scale 2^120. A central sum is enclosed by the sum
of the two exact prefix matrix hulls. Only 10 initial pair hulls
meet the window. Split the remaining rectangles alternating by
literal arm lengths, including both legal binary children; if
a noncentral 3 has an entire lower hull above the upper endpoint
then the center cannot be globally maximal. Both outward unknown
exteriors remain binary for each of these noncentral tests.
All 504 visited rectangles resolve (250 disjoint and 7 rejected by
a noncentral lower bound, the rest split); maximum prefix length 23.
This independently confirms the discovery code's different width-based
splitting and reciprocal rounding (402 visited nodes for radius four).
No limit or timeout is credited.

The same audit reconstructs T_per and T_3 directly using the previous
periodic fraction formulas and rational brackets, verifying both lie
strictly inside the excluded radius-four window.

## Explicit radius-five escape

Use arms written from center outward:

```
22132112111222211121122112221122121 | 3 | 12213211211111112122222221222112122
```

Both arms end in an infinite string of 2s; reverse the left arm to
write the physical bilateral sequence. There are just two other 3s,
at distances four and five. Neither 3132 nor 2313 occurs. The central
value is exactly

```
(11568834479585948829436574541269920090309
 + 120873406865957478000 sqrt(2))
 / 2803857269662404882591776643114103001999
```

and equals 4.126042578828871934140419725558218239112487760577979662…
The two noncentral 3 heights are respectively <4.097 and <4.090,
and every other position has a digit ≤2 and height <4. Thus the
center realizes the Markov maximum. The value is strictly between
T_per and T_3. It also belongs to L by the standard
[finite-defect return construction](../../theory/verified/finite-defects-and-returns.md):
concatenate longer and longer copies with increasing all-2 buffer
lengths. Every high site agrees on a radius tending to infinity
with one of the finitely many original marked positions; sites
outside the copies have digit ≤2. Uniform continued-fraction
continuity gives the central value as the exact limsup.
This directly refutes the possibility that the *whole*
(T_per,T_3) is a classical gap.

## 1024 explicit tiny-window witnesses

In fact, dividing the slightly larger span

```
[4.126042578828871934106, 4.126042578828871934268]
```

into 1,024 equal closed bins, each **open** bin contains an explicit
all-2-padded finite-defect value in L∩M, avoiding 3132 and 2313:
869 with radius five, 155 with radius six. The independent matrix
audit checks all exact coordinates, strict bin containment, and all
noncentral digit-3 heights; the maximum noncentral bound is
<4.096964. Only two marker pairs are used:

| radius | left outward prefix | right outward prefix | witness count |
|---:|---|---|---:|
| 5 | 22132 | 12213 | 869 |
| 6 | 221133 | 122211 | 155 |

All corresponding witnesses of each type share even longer fixed
prefixes, whose **arbitrary binary** continuation gives noncentral
height strictly below the target span. See common_prefix_groups
in `grid-audit.json`. Thus the remaining difficulty concerns
coverage by two normalized sumsets, not the guard for these
particular longer roots.

Every open classical spectral gap wholly inside this span
has width strictly less than twice the bin width,
3.1640625 × 10^-22, because consecutive bins contain distinct
verified common L/M values. The same is true between T_per and T_3.
This improves the available finite precision locally, **not**
the global bound over [4.1,4.52]. The witnesses do not prove
the subwindow is an interval subset, nor do they settle any
gap of smaller width.

## Exact radius-five gaps and their escape at radius six

Discovery did not merely fail to locate radius-five witnesses in the
155 remaining bins: the complete F≤5 search excludes every one of
those closed bins. Combining adjacent bins gives **19 certified closed
exclusion windows** of F≤5, including the 60-bin run 539…598. The
independent matrix audit in `audit_radius5.py` tests all 59,049
initial ternary five-digit pairs, followed by 34,790 recursive tests
over the 19 windows (209 noncentral-guard rejections, 17,357 disjoint
leaves, maximum prefix length 37). Each window is covered with exact
closed tests, and the already verified 155 radius-six witnesses lie
in their open bins. Thus upgrading the defect radius is
mathematically necessary for these particular windows, not just
helpful for the chosen search order.

The largest run can be expanded to an **exact maximal open gap of
F≤5**. At its rational midpoint the independent quadratic arithmetic
returns endpoints

```
a = (66224140757912454015290215777202815939
     − 8459192596338552418 sqrt(3))
    / 16050280503093932676263027335094055997
  = 4.12604257882887193419125913319249065263802119...
b = (1933446155735545536612450075048291903
     + 1500609655694084701 sqrt(3))
    / 468595783682952494639020214165119318
  = 4.12604257882887193420088447956041745326013936...
b − a = 9.62534636792680062... × 10^-21
```

The search starts with all 59,049 prefix pairs but need only retain
the 18 that intersect the outer bracketing window, whose adjacent
bins contain verified radius-five witnesses. A noncentral lower
bound above the whole bracketing window safely prunes; otherwise
split the larger arm hull until each is disjoint or strictly on
one side of the probe. Record the greatest attained upper hull
endpoint below and least attained lower hull endpoint above.
Both are actual maximal central heights, not just outer bounds:

| endpoint | left outward finite prefix | right outward finite prefix | binary periods appended |
|---|---|---|---|
| a | 22132112111222211121122112221111 | 1221321121111111212222222122212 | 12 / 21 |
| b | 2213211211122221112112212212111 | 1221321121111111212222221122122 | 12 / 12 |

The independent audit `maximal5_audit.py` evaluates the two binary
extrema by rationalized integer continued-fraction matrices over
Q(√3), not the discovery's reciprocal radical recurrence
(`q3.py` from the earlier model-gap audit). It verifies every
remaining rectangle is at or below a, or at or above b, or fails
the noncentral guard (1,792 visited nodes, 11 guard eliminations).
The two endpoint values are attained by the stated periods, with
all other digit-3 heights below a. Concatenate binary-buffered
copies as before to prove L membership. Hence this model gap is
maximal, and both endpoints belong to the ordinary L∩M.

There are 60 independently checked radius-six L∩M points
strictly between a and b. This directly demonstrates that the
exact maximal radius-five gap is **not** a gap in L or M.
It lies in the previously identified CVC-chain separation
(T_per,T_3), but no restriction on other unrestricted heights
is inferred from either exclusion.

## Replay

Use Python 3 with assertions enabled:
```sh
python3 -BS audit.py | diff -u audit.json -
python3 -BS audit_grid.py witnesses1024.jsonl | diff -u grid-audit.json -
python3 -BS audit_radius5.py | diff -u radius5-audit.json -
python3 -BS maximal5.py | diff -u maximal5.json -
python3 -BS maximal5_audit.py | diff -u maximal5-audit.json -
```

For discovery:
```sh
python3 -BS chain_escape.py 4.12604257882887193414 4.12604257882887193424 8
python3 -BS chain_escape.py 4.12604257882887193410 4.12604257882887193427 5
python3 -BS chain_grid.py 8 1024 > full.jsonl
python3 -BS compact.py full.jsonl | diff -u witnesses1024.jsonl -
# Optional raw radius-five discovery comparison:
cp full.jsonl chain-grid1024.jsonl
python3 -BS radius5_misses.py | diff -u radius5-misses.jsonl -
```
The saved discovery receipts are `chain-escape.jsonl` and
`chain-escape-wide.jsonl` (timings informational); the compact
grid witness list keeps every word and its exact bin ID, with no
rounding values reused by the independent audit. Each discovery
search splits the larger hull using directed 2^160 integer
reciprocal bounds; final verification uses independent
continued-fraction matrices and scale 2^120 square brackets.
No upstream, interval registry or figure changes.
