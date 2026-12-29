# Physical support for mixed-coefficient return cells (F4)

29 December 2026. Based on the exact F4 projective geometry of the
12/28 mixed-projective-slicing draft (base
`d5e72329918810d1e5167b3db1b202c044108632`). F4 forbids
`1312,1313,2131,3131` and uses a seven ordinary-state automaton plus
eight zero-digit restriction states. The comparison is on the same
frozen W16 D64 full-G mask `four-fast6-at22-23.mask` and the same
total move cap six as the earlier 38-parent local slicing study.
**No new contained spectral interval or closed table is claimed.**

## Exact physical support identity

Use chart coordinates X=C_i(x), Y=σ C_j(y), where C_i has matrix
(a,b;c,d), and σ is ±1. Let U,V be the two already consumed digit
prefixes, with raw past ratios ρ_U=c_U/d_U and ρ_V=c_V/d_V where
M_U and M_V are their CF matrices. After substitution through the
inverse charts, the left and signed-right physical prefix maps have
denominator coefficients

    A=(ρ_U d_i-c_i)/(a_i-ρ_U b_i),
    B=σ(ρ_V d_j-c_j)/(a_j-ρ_V b_j).

They have the forms constant + scalar·X/(1+AX) and
constant + scalar·Y/(1+BY). Clearing denominators from the physical
height equation gives PX+QY+GXY=Z; independently of the height and
common nonzero normalization, it satisfies

    G = BP + AQ + ABZ.

This follows by multiplying the original equation by
(1+AX)(1+BY): if the two scalar numerators are f,g and the right
constant is h, then P=f-hA, Q=g-hB, G=fB+gA-hAB, Z=h.
The identity is homogeneous and compatible with exchanging arms
(P,Q,G,Z)↦(Q,P,σG,σZ). It is not a condition on an arbitrary
bilinear equation, only on the actual additive CF equations carried
from a physical root.

For a state, take all reverse paths of m digits in the ordinary
graph, apply the reversed word to [0,1], and merge the rational
intervals. A genuine past of length at least m+maximum ban length-1
belongs to that union, by retaining the last m digits. Partial
states inherit the union from every ordinary source. Intersect
with the old invariant shape hull then apply the above rational
map ρ↦A; store each interval rounded outward to 2^-48 and padded
by 10^-6 in coefficient. The shape hull must be checked at the
root; the exact check proves it is invariant under legal ordinary
moves and partial-state transitions. If a root is shorter than the
suffix bound, explicitly check every possible shorter actual
history until this length is reached. Thus the condition is
preserved by admissible continuations; it is not a relation inferred
from a floating sampled mask.

Writing P+Q=1 with P,Q>1/6 and |Z|<1, the padded A,B coefficients
lie in (-1/30,1/30). The function BP+AQ+ABZ is strictly increasing
in each coordinate (derivatives Q+BZ and P+AZ). Therefore for a
rectangle [A0,A1]×[B0,B1], its possible G interval at fixed P,Q,Z
is precisely

    B0 P+A0 Q+A0 B0 Z ≤ G ≤ B1 P+A1 Q+A1 B1 Z.

Each inequality is linear homogeneous on the four projective
coefficients. Their intersection is a physical-support tube. The
union over possible past rectangles gives an outer approximation
of all actual configurations.

The independently reconstructed literal graph auditor verifies
all stored tube bounds from literal legal suffixes with the
invariant original hull, with strict spare room of 10^-7 in each
endpoint. It also checks 3,072 physical coefficient identities
by direct lifted equation arithmetic on ordinary binary roots.
No numerical fitted relation enters the proof.

## Matched exact local comparison

For each of the 38 parent atoms with a previous exact nonreturn
point against the fixed donor and total digit length ≤6, condition
only on the above necessary physical support. The original atom is
not subdivided in G, Q or height. The frozen donor is unchanged.
For a physical point the chosen legal move may depend on the
point. The finite move lists are in receipts/local3.txt and
local4.txt. They were found by the new point-directed floating
search but **every positive claim below** is checked by two exact
implementations.

Of the former 64 exact nonreturn witness points, depth 3 excludes
19 (as unattainable with any compatible past), depth 4 excludes
25. The earlier nonreturn argument therefore applies outside the
physical parameter manifold for some important cases.

**12 whole parent atoms** (of the same 38) are completely covered
after conditioning on the depth-3 physical-support tubes, and the
same 12 pass depth 4. These 12 parents each have a previous exact
nonreturn point. Each such point is among the 19 independently
excluded by depth 3. Thus the full-G obstruction at each of these
12 atoms was caused by impossible past coefficients. This is
stronger on these rows than the previous finer-G partial local
cover: no G subdivision is required for the physically admissible
set. For remaining parents no cover or impossibility conclusion
is inferred from this attempt.

The first C++ GMP checker removes the union of all pullback donor
cells using the exact clipped-vertex algorithm. It tests leftover
polytopes against every padded physical-support tube. The second
Python checker derives pullbacks independently via homogeneous
corner evaluation and reconstructs clipped regions by independent
three-plane intersections. Both accept all 12; the second uses
532 intermediate fragments and every final leftover fragment is
separated from every support tube by at least one plane, so no
nontrivial support intersection has to be computed. The exact
move cap six includes all terminal restrictions; no identity
or cyclic zero move is allowed.

Only full-dimensional regions are retained by the clipping rule.
This is sound for physical points because the tubes were padded:
every actual coefficient point has strict inequalities for at least
one tube. In any source cell or leftover closed full-dimensional
piece, such a point would be a limit of its interior also lying
strictly in that tube. The accepting child cells are closed. An
empty full-dimensional intersection with every padded tube thus
cannot hide a missing physical boundary point.

The statement is relative to the *same unclosed donor*. A global
certificate still requires a whole retained source collection
satisfying this conditional recurrence for every physical point.
If such a collection closes and an actual root enters it, the
physical past ratios remain valid after any selected legal move;
each move is literal substitution and the original normalized
equation is preserved. Terminal moves do not grow digits but at
most two can occur in a row. Uniform ratio and projective
nondegeneracy in the finite cell family force both arms to grow
without bound, as in the prior strict projective cover. Additional
exact noncentral cap and padding checks would still be necessary.

## Reproduction

From the root of the Berstein repo:

    bash research/2026-12-29-physical-support/replay.sh

This regenerates outward-rounded support files and checks them byte
for byte, audits the literal graph and identities, and replays
both local proofs independently. Add `--full` to re-execute the
old 64 no-return proof covering 1,827,207 legal move evaluations.
The proof uses Python standard library and exact GMP integer
arithmetic. The local floating discovery program is included
separately and is not used by the proof.

The comparison inputs come from the prior archived F4 study,
including unchanged chart and donor mask, old exact witness
data and old independent exhaustive checker. SHA256SUMS pins all
files in this package.
