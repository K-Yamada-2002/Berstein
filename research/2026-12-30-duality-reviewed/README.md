# Stable projective contacts and one normalized sum limit

Independent review of [owner PR #152 at 7e71e208e583f62939ff9da9588a8bcbe26754d9](https://github.com/K-Yamada-2002/Berstein/tree/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality).
The proofs here are equivalent tests of the conditional stable transfer
hypothesis H, **not** a proof of H, 4.1 interior, or a spectral gap.

* [Relative-to-real contact theorem](balance.md): for symmetric ordinary
  cp35, nonmeagreness of individual interval sums over realizable
  past shapes and a real ratio is equivalent to H. The interval can depend
  on the triple. The argument uses Baire, incommensurable loop scales,
  exact conjugation to affine maps on an opposite contact, and the
  independence of two projective evaluation tangent planes.
  For nonsymmetric signed graphs, both directions' relative tests suffice.
* [One sum limit](limit.md): all pairs of stopped continuants q>=N
  at normalized padding delta_N>=2/N² decreasing to zero have a minimum
  longest interval with a common limit b_*, identical for plus/minus.
  The precise compact parameter infimum is in (12). b_*>0 iff H.
  [Local tangent criterion](width.md) gives a further equivalent
  positive-frequency test; no finite-resolution test suffices.
* [A single determinant-seven sequence](seven.md) gives bounded-gap
  detection in a fixed open ball whenever a true displacement exists,
  even with arbitrarily slowly increasing prefix precision. The
  first 4,096 terms have no rejections within radius 1/3, but an
  exact continuous pencil gives infinitely many rejections there.
  The proof does not rule out H at smaller radii.

The pinned full original graph, interval and determinant replays all
passed GNU C++17 with UBSAN, including the original independent
44-pair and pencil checks. The original source can be reproduced from
the pinned commit; all reported output files here are the actual
fresh outputs.

## A refined upper bound, new computation

The previous cutoff at padding 2^-29 gives b_*<=0.000324453105
using a single limiting pair. To refine without materializing every
pair of segments, use two independent streaming unions:

1. k-way heap merge of sorted translated rows, symmetric sum pairs
   processed only once.
2. merge each translated row with the already merged union, never
   keeping all atom pairs at once.

Both take the least realizable past r at state 100 and
Y=r² p_r(K_100). Directed hulls of K_i and r come from 74 fixed
iterations on a 2^-100 grid. For factors f>=1, a=f*r²<=1,
f<=16; r is enclosed within 1,024 ticks. The map
f*r²*x/(1+r*x) is monotonically increasing in x and r, and its r
derivative is bounded by 2f. Thus an endpoint computed using the
lower past bound differs due to r by less than one 2^-55 tick;
flooring and an additional two ticks per endpoint in an outward
hull contain every point. Each arm is padded by 2^(-k-1).
Finite cylinders are split until their computed hull width is no
larger than twice that pad; keeping the entire padded hull is a
valid outer approximation whether or not it is filled. The exact
longest component of the resulting finite union bounds the longest
component of the actual padded sum above.

At k=29, 31, 32 both implementations agree exactly. At k=32,
10,339 outer intervals produce 53,452,630 distinct unordered
index pairs for addition, and 106,894,921 for subtraction.
The maximum outer component for addition is 11,397,123,491,022
ticks on a 2^-55 grid, hence

**0 <= b_* <= 0.000316333722856.**

This improves the previous upper bound by about 2.5%, not a positive
lower bound or proof of H. The coarse screening of the 16 narrowest
individual states with nine scaling factors (18,906 signed tests at
k=18) and of 101 factors from 1 through 1.1 at state 100 (202 signed
tests at k=25) returned the same symmetric addition candidate.
They do not exhaust all parameter values in (12).

## Reproduction

First check out the pinned owner tree to a separate directory and
set BERSTEIN_OWNER to that directory. The original full reproduction
commands are in its duality README. Then in this directory:
```sh
set -e
g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all heap_outer.cpp -o /tmp/heap_outer
g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all row_union.cpp -o /tmp/row_union
for k in 29 31 32; do
  python3 -BS search.py "$k" 100:1:1 > /tmp/duality-outer.in
  /tmp/heap_outer < /tmp/duality-outer.in | cmp - "heap$k.out"
  /tmp/row_union < /tmp/duality-outer.in | cmp - "row$k.out"
done
g++ -O3 -std=c++17 search.cpp -o /tmp/search-duality
python3 -BS search.py 18 | /tmp/search-duality | cmp - search18.out
g++ -O3 -std=c++17 search_base.cpp -o /tmp/search-duality-base
python3 -BS search.py 25 $(python3 -c 'print(" ".join(f"100:{1000+i}:1000" for i in range(101)))') | /tmp/search-duality-base | cmp - search25.out
```

At k=32 the heap took 82.709s CPU / 107.255s wall and the
independent row union 6.099s CPU / 6.884s wall. No paid compute.
