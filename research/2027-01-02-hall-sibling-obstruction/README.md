# An obstruction to first-return Hall presentations for two short languages

January 2, 2027. The pinned ordinary one-state induced return menus have
58 words (220 blocks, cap <4.2) and 12 words (222 blocks, cap
4 sqrt(10)/3). Their literal quotient and invariant tail hulls were
independently verified in
[the induced-return study](../2026-12-31-induced-return-obstruction/README.md).
Despite one-arm Hausdorff dimension >3/5 in both cases, neither menu admits
a Hall binary presentation of the following restricted kind:

* select any subset of at least two complete first-return cylinders;
* use contiguous group splits, with each selected entire cylinder a leaf;
* at every split, require each of the two children to have hull length at
  least the intervening gap, in the same parent normalized CF coordinate.

**Stronger consequence:** the same obstruction applies to every finite
prefix-free menu of composite return words (arbitrarily many first
returns concatenated), not just subsets of one-step returns. See the
common-prefix argument below.

This statement holds even if the past shape is allowed to vary arbitrarily
from split to split in [0,1], even if each individual cylinder has a
smaller true hull, and without requiring the chosen subset to be symmetric.
The claim concerns only this whole-first-return-cylinder grouping rule;
it is not an upper bound for arbitrary Newhouse thickness, an obstruction
to presentations grouping disconnected pieces or cutting across the
return-cylinder hierarchy, or a gap of either spectrum.

## Proof

Let [a,b] be the original verified outer tail hull in the supplied graph.
Every selected leaf cylinder has hull contained in the original image
of [a,b] under its word. All such images have pairwise disjoint outer hulls
with strictly positive gaps, directly checked using rational matrix
arithmetic and independently by applying the literal digits to each
endpoint.

Every finite binary tree of at least two leaves has two sibling leaves.
For a proposed tree choose such siblings, in increasing order with
original outer hulls [A,B] and [C,D] (A < B < C < D). For the actual
possibly smaller hulls, increasing either hull to its full outer
interval cannot reduce its length or increase their intervening gap.
It thus suffices to upper bound the ratios for the outer intervals.

A normalized continued-fraction parent coordinate has the form
A_r(x)=(x-a)(1+rb)/((b-a)(1+rx)) with r in [0,1].
Subtraction gives

    left  = (B-A)/(C-B) * (1+r C)/(1+r A),
    right = (D-C)/(C-B) * (1+r B)/(1+r D).

The left ratio is increasing in r, the right decreasing. Consequently,
the minimum is bounded above by the minimum of the two independently
optimistic quantities

    U_left  = (B-A)/(C-B) * (1+C)/(1+A),
    U_right = (D-C)/(C-B).

This bound allows the two sides to optimize at different pasts; it is
only an upper bound, not necessarily a sharp thickness.
If min(U_left,U_right)<1 for every possible pair, no two leaves
can be siblings in a valid binary presentation. Every tree is then
excluded, independently of the selection and grouping order. No
finite-depth digit enumeration is assumed.

### Arbitrarily long composite return cylinders

Take two different leaves from a prefix-free finite family of
concatenations of the given first-return words. Strip their longest
common prefix of complete return words. Their remaining first returns
are distinct: the original menu is prefix-free, so each return
concatenation has unique parsing. The two remaining cylinder hulls
are subsets of the two distinct first-return outer images used in the
finite pair audit. The stripped common prefix acts by a continued-fraction
Möbius map. After this common prefix, the normalized shape is still
in [0,1]: a newly appended digit d replaces r by 1/(d+r); parity may
reverse the orientation, which only swaps the two bridge ratios.
The normalized affine scaling cancels from both ratios. The previous
bound therefore applies at the divergence, uniformly in the length
of the common prefix, with the same U. No disjoint pair of composite
return cylinders can be a valid sibling pair. Any finite tree assembled
from such leaves necessarily contains siblings, so it is excluded.
This proves the stronger statement for arbitrary finite prefix-free
composite menus without enumerating longer words. It does not exclude
presentations whose leaves are not whole such cylinders.

## Exact finite audit

| Menu | Distinct pairs | Maximum optimistic min ratio | Maximizing pair |
|---|---:|---:|---|
| 220 blocks / 58 return words | 1,653 | 0.164020355173061... | 2, 12 |
| 222 blocks / 12 return words | 66 | 0.822642353763063... | 3, 2 |

Both are strictly less than 1, by exact integer comparison of the
rational numerators and denominators. A separate subset/grouping dynamic
program uses the full outer intervals and optimistically maximizes the
minimum of all split ratios over all subsequences of the first-return
list; its maxima agree exactly with the pair test. The independent
pair check evaluates the words digit-by-digit and computes the normalized
length ratios directly at r=1 and r=0, without the simplified formula.
The two methods agree in the exact maxima and maximizing pair.

Reproduce:

    python3 -BS hall-subseq.py 220.graph | diff -u hall-subseq220.json -
    python3 -BS hall-subseq.py 222.graph | diff -u hall-subseq222.json -
    python3 -BS hall-pair-independent.py 220.graph | diff -u hall-pair220.json -
    python3 -BS hall-pair-independent.py 222.graph | diff -u hall-pair222.json -

The graph files are byte-identical to the pinned main source
`research/2026-12-31-induced-return-obstruction/n5-{220-loop6,222-loop5}-0.graph`.
Both replays check strict separation of the original images and use only
exact Fraction arithmetic. No interval registry, Lean or upstream change.

## Consequence for further search

For these menus, choosing a different subset of the return words or
a different binary grouping of the entire first-return cylinders cannot
fix the Hall criterion above. Even replacing the return menu by a finite
prefix-free family of longer concatenations of those same returns cannot
fix it. To use Hall-type arguments at these
heights, one must change the presentation, e.g. allow future subcylinders
to be grouped across first-return boundaries, use a different return
section/multistate language, or use a genuinely two-arm moving-band
criterion instead.

## Last-return-conditioned uniform cell test (Q16, Z2048)

A separate exact necessary test allows each arm to remember its last
nonzero return word in the 12-loop menu. In label j, the abstract
past-shape hull is F_j^T([l,h]) where the original invariant past
enclosure is [l,h] and F_j^T is the transposed literal word matrix.
All these hulls lie in [l,h], as checked exactly. A nonempty extension
sets the new label to the chosen word; an identity retains the label.
Hence the 12 label hulls are sufficient for histories that have made at
least one return. This is a different chart from the previously tested
unconditioned Q32/Z8192 chart, not an exclusion of every memory refinement.

For each of the 2·12²·16=4,608 rows, both past-shape endpoints and both
ratio-bin endpoints give eight exact samples. At each sample, union
the projected child bands for all legal choices and every closed
receiver ratio bin containing the exact child ratio. Outward round
the two endpoints of each affine projection and then interpolate them
outward at each child-band endpoint. Retain a parent grid cell only
when the full closed cell is covered by this enlarged union at
all eight samples. Starting from the full mask, this is necessary
for every closed uniform table of the stated fixed-cell type, by
monotonicity. The labels of identity and nonidentity moves are
checked as above; the sign changes by the xor of the word parities.

Direct-matrix GMP rational geometry (dyadic 2^-48) with difference-array
coverage and independently coded digitwise geometry (dyadic 2^-52)
with a merged-interval per-cell scan agree in every round:
8,811,876; 8,581,940; 8,211,670; 7,658,570; 6,891,862;
5,682,006; 3,754,196; 1,212,900; 22,568; 0.
Both terminal sparse files are empty. There are 3,767,024
exact sample-move records. The ratio bins include both boundary
bins when applicable. This does not rule out arbitrarily fine height
cells, broader moves, or further shape- or history-conditioned
representations.

    g++ -O3 -std=c++17 -fopenmp context-necessary-exact.cpp -lgmpxx -lgmp -o direct
    g++ -O3 -std=c++17 -fopenmp context-necessary-independent.cpp -lgmpxx -lgmp -o independent
    ./direct 222.graph 16 2048 0 40 0 3 > direct.sparse 2>direct.log
    ./independent 222.graph 16 2048 1 40 0 3 > independent.sparse 2>independent.log
    cmp direct.sparse independent.sparse
    diff -u lastword-exact-full-0.log direct.log
    diff -u lastword-independent16.log independent.log
