# One more alternate entrance, and a gap of the whole one-3 model

## Two successive entrance failures do not make a spectral gap

The first alternate entrance in [ADDENDUM.md](ADDENDUM.md) is itself
missing the entire closed interval
`[4.099999999876514138, 4.099999999876543644]` inside its proposed
depth-six physical band. A second exact JavaScript outer enumeration,
using residual tails in [0,1], rejects this box in 121 nodes. The
stock checker independently validates all 580 removal requests for
that proposed band and eliminates four of its 18 demanded atoms.
Those are two separate negative results: a gap of the particular
central sum and a rejection by the finite covering rule.

A third entrance, still in the same binary-tail language, is
`1212211221221111222122122 / 3 / 212212211221211222122222`.
It puts a compact set of Hausdorff dimension 1 in
the smaller hole, inside the directed hull
`[4.09999999987652411065…, 4.09999999987652538650…]`.
The third entrance is also different from the original. All this
shows that choosing a single entrance can hide an obstruction or
create an apparent one. None of the three entrances has been shown
to fill a whole neighborhood here.

Run `bash run-nested.sh MAIN_CHECKOUT EMPTY_OUTPUT_DIR`. It verifies
both new exact-geometric claims, regenerates the alternate candidate
with its hashes, and replays all 580 stock requests. The marked-height
and Hausdorff dimension arguments are the same as in the initial note.

## A distinct obstruction: no entrance with just one 3

Let $C_2$ be the binary Gauss–Cantor set. The **whole**
one-3 model $3+C_2+C_2$, with arbitrary independent binary tails, omits
the closed interval
`[4.099999999860228255235590, 4.099999999860228255236256]`.
The two-dimensional outer DFS starts from two empty prefixes, has
6,519 nodes, and separates every pair of tails from this box. It uses
integer rationals and [0,1] for the unknown exterior tails; no bans
beyond keeping both tails binary. Its independent discovery pass
targeted low-multiplicity regions of a coarse outer union: 1 out of
24 probes yielded an empty box. This small width was not detectable
at relative resolution 1/1024 in that coarse union.

The box is not a gap of L or M. Put the marked 3 between the outward
arms
`121221122122112321212212222121222` and
`2122122112212221111111221122211121211`, append sixteen 2s to each
arm, and choose the remaining binary tails independently. Exact
rational interval arithmetic places the marked heights **strictly**
inside the box and the one noncentral 3 below 3.753. All other
heights are at most 4 (digits at most 2, the two fractional tails at
most 1). The same finite bounds apply to periodic approximants made
by taking longer truncations and joining with 2s; hence the resulting
set lies in $L\cap M$. Each arm is a Möbius image of $C_2$.
The sum of the minimal square-root derivative bounds of the eight
three-digit maps on [1/4,4/5] exceeds 1 (independent exact lower bound
1.016237506782), so each arm has dimension $>1/2$.
[Moreira's dimension formula for Gauss–Cantor sums](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf)
gives dimension 1 for this compact subset.

Every Markov realization of any such height needs at least two 3s:
digits 4 or higher give a height at least (4+2/5=4.4) if the largest
digit is 4 (or at least 5 otherwise); with maximum digit at most 2
all heights are at most 4; and exactly one 3 would put the height in
the omitted binary sum. The constructed realizations have exactly
two. This is a lower-side analogue of the previously checked
one-3 obstructions on the upper side of 4.1, not a classical gap and
not an assertion of nonempty interior.

Run `bash run-global-binary-gap.sh EMPTY_OUTPUT_DIR`. The proof of
exclusion is `src/audit-binary-global-outer.mjs`; the independent
cylinder/guard check is `src/audit-two-3-cylinder.mjs`.
