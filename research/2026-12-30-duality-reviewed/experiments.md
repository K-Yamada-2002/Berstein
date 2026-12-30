# Experimental record and details of the integer checks

30 December 2026 UTC. Tree
`e9949a3826ef173c0f57595ca6fa55fd0b07c953`, fixed upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Local work in
`work/duality`. Times are seconds of user plus system CPU, with
the CPU cap after a slash. Standard-library Python 3.12 and
Apple Clang 21. A simultaneous replay in `2026-12-29-driven`
is independent. Neither the analytic criteria nor their finite
tests rely on success in that replay.

## Graphs

A preliminary check of the 41 words in cp35 showed reversal
symmetry. None of the seven lists of ordinary outer restrictions
from [the signed models](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-nearest/README.md) is
itself reversal-invariant (.03+.02/5). An early version of
[graph.py](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/graph.py) encountered a conflicting Python module
name `chart`. Use [the suffix generator](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-29-diagonal/threshold.py)
with the same graph conventions instead. In a second draft an
assertion demanded that digit 2 be legal everywhere. This was
too strong. Only paths **that can be read** have to end at
the same state after enough consecutive twos. The two failed
setup runs took .03+.02/8 and .03+.01/8.

The corrected run and the replay on [the saved result](graph.json)
took .05+.00/8 and .05+.00/6. Independently using
`levels.graph(levels.words("cp35"))` and checking the image
of the set of all states under ten legal 2 steps gave 128
vertices, 301 edges, singleton 75 (.04+.01/7). The graph
test checks the loop and connectivity hypotheses for all
fourteen additional graphs and 68 sample two-edge matrix
identities. It does not assert either of the relative
projection conditions on them.

## Measuring intervals with a positive tolerance

For scale $N=2^n$ and normalized tolerance $2^{-k}$ use
[images.py](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/images.py). Start with the 2 loop and stop at the
first denominator $\ge N$. Every cylinder is nonempty by the
essential graph. Compute outer endpoints of tail sets by
74 simultaneous iterations of digit maps on hulls, rounding
outwards on the $2^{-100}$ grid. A second recursion encloses
both endpoints separately, taking the correct minimum or
maximum after reversing the two endpoints under a digit.
Each endpoint lies within 1,024 units of the first recursion
by the checks. The invariant starting interval is $[1/4,4/5]$
with an outward rounding. The argument just needs the true
endpoints in the enclosure, not a rate of convergence as
the number of iterations increases.

The output grid unit is $Q^{-1}=2^{-55}$. Applying the prefix
to either endpoint has derivative in absolute value at most
one on $[0,1]$. Hence the endpoint obtained by integer division
is within 2 output ticks of the true one, including rounding.
For [forced.py](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/forced.py) also use all reversed edges and
the same decreasing recursions to bound the smallest past
at every vertex. On $0\le r,x\le1$, $r^2p_r(x)$ has derivatives
in magnitude at most 1 in $x$ and 2 in $r$. Thus even with
that extra transform the same 2-tick bound is valid. This
computation checks the smallest and second smallest **diameters**
among the single-arm minima, using strict separation of the
two and the ordered enclosures for all others.

Write $p=Q/2^{2n+k+1}$. We have
$$
 (E\pm F)^{2p/Q}=E^{p/Q}\pm F^{p/Q}.
$$
Within each initial cylinder continue to read digits until its
computed hull width plus four ticks is at most $2p$. The two
true extreme points alone now cover the entire padded hull by
their $p$-tick neighborhoods, so this is an exact interval
description up to the endpoint errors. Use both signs separately.
Before forming pairs, merge neighboring intervals of an arm only
when they still touch after removal of two ticks at each end.
Recorded endpoints of a merged group still have errors at most
two ticks. No separation claim for neighboring groups is needed.
The same rule is used on $Y$ of [the limit calculation](limit.md)
with $n=0$ and the extra transformation.

[width.cpp](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/width.cpp) sorts all pairwise interval sums or
differences by the left endpoints. A common shift by four
ticks inwards on both ends gives a subset, and moving out by four
gives a superset. There are no empty intervals after contraction.
Scan from left to right, starting a new component only when the
next left endpoint exceeds the largest right endpoint reached.
Minimum lengths over pairs of initial cylinders are kept by
cross multiplication, also when additionally divided by the
larger of the two original **unpadded** diameters (error at most
four ticks). Normalization by $N^{-2}$ has no denominator error.
The normalized positive ratios are rounded down or up at
$10^{-12}$ as appropriate. The elementary endpoints involve
fewer than $8Q$ units and the products used for comparison are
below $64Q^2<2^{127}$. Counts fit in signed 64 bits by the
input limits. Swapping the two words does not affect lengths,
also for subtraction since that reflects the answer.

Each line of [windows.txt](windows.txt) and
[critical.txt](critical.txt) gives $n,k$, number of initial
cylinders, total number of merged arm segments, sign $+1$ or
$-1$, number of unordered pairs including repeats, total number
of segment pairs, number of cylinder pairs with differing inner
and outer component counts, and number with connected inner
union. Finally there are four triples of a scaled bound
and the two words attaining that bound, in the order lower
and upper normalized by $N^{-2}$ then lower and upper normalized
by the larger diameter. The label `min` represents $Y$. The
window calculations enclose (11) at the **stated** tolerances.
Some early tolerances are larger than even the narrowest
arm, especially when $k=4$.

## Runs at finite precision

* Generating the five inputs $(2,12),(3,13),(5,12),(6,12),(4,17)$
  took .93+.02/9. Only sizes were needed at the three higher
  resolutions in this preliminary call. The first C++ draft omitted a closing brace and
  did not compile (.39+.32/12). The final build took .74+.27/12.
  For $(2,12),(3,13),(4,12)$ the Python and C++ times were
  .33+.02/6 and .69+.01/14. The final eleven inputs in
  [the replay](README.md#再現) took 1.15+.01/10 and 6.46+.02/22.
  In each case the inner and outer numbers of components agree.
  This agreement is not used to establish any estimate at
  smaller tolerances.
* After the pilot on state diameters and reverse extrema,
  (3 seconds CPU cap per diagnostic), the directed diameter
  bounds took .14+.02/5. Generation for $k=21,24,27,30,31$
  on `min` took .27+.00/7. The last two would generate 4,196
  and 6,610 segments for one arm, so the final list used 29
  at the upper end. Python .23+.00/4, C++ 1.17+.06/14. The
  diameter output was regenerated in .16+.02/5.
* [Independent check](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/independent.py). Use `levels`, including
  its numbering (the relevant three states were spot-checked
  first, .04+.02/5). For each minimum or maximum use sets of
  possible states and alternately choose the largest and
  smallest digit, in the required order, retaining all states
  after the chosen digit. This also works in reverse with
  multiple possible predecessors. Bound the final tail at 105
  digits by $[0,1]$ with rational arithmetic. The code checks
  the resulting width is less than a tick of $2^{-75}$.
  Use fresh intervals in that grid allowing 5 ticks for an
  endpoint, 10 for a sum or difference. Merge translated rows
  in a binary tree. At each union a gap or a required overlap
  must exceed or reach, respectively, the 20-tick allowance.
  Short contained intervals do not change the end of the union.
  Initially a one-row leaf was returned before merging, causing
  a failure when the entire product had one such row
  (1.33+.06/25). After including the leaf merge, 7.72+.04/25,
  all 44 indicated extremizing pairs and 8 numbers for the
  narrow pair, including both ends of each primary enclosure,
  passed. This independent check uses the indicated pairs,
  without testing their minimality over other pairs. The latter
  requires the full C++ union test.

## The determinant sequence

[seven.py](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/seven.py) implements (14). To normalize in the field
write $P^kM^{-2j_k}=aI+b(M-I)$ and maintain $2|b|<a$ starting
at $(1,0)$. Multiplication by $3+\sqrt2$ sends $(a,b)$ to
$(3a+2b,a+3b)$. If $2b>a$ at that step, multiply by
$3-2\sqrt2$ to restore the bound. This adjustment multiplies the
derivative multiplier by $(1+\sqrt2)^4$. One adjustment suffices since
$1<(3+\sqrt2)/(3-\sqrt2)<(1+\sqrt2)^4$.
This is exact at each step.

For the outer test take $n_k$ to be the binary digit length of
$k$. With norm below $1/2$ ensure the trace is positive, then
compare images of $[1/4,4/5]$ as rational intervals with positive
denominators. Start at $G_k$ on the first arm and the identity on
the second. Split the shallower prefix and stop at a disjoint
pair or equal full depths. It suffices to find one overlapping
pair to pass the outer test. The latter does not certify an
infinite contact.

On cp35 and nine, $1\le k\le1024$ took .18+.03/7 with four
misses apiece. The run up to 4,096 took 2.71+.01/12,
39,435 and 39,710 nodes respectively. Both have 16 misses among
763 indices in the half-ball. [seven.json](seven.json) records
the individual indices, minimum rejected norm rounded down in
units of $10^{-15}$, and digests of the triples of index, outcome
and number of visited nodes in this ball. The smallest recorded
norm is above .48233. Restricting to the $1/3$ ball leaves 511
tested indices, none rejected.

Pilot checks for the odd family used denominator stops at
4, 9, 19, 50 on cp35, nine, one and three (within a 7 second cap).
Checking the parameters of the 16 odd indices took less than
the 3 second limit. [pencil.py](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/pencil.py) gives a separate
integer-power and rational-hull verification on all 16 indices
and both continuous bands, .22+.04/7. Use the exact gap
argument of [the determinant proof](seven.md). In particular
the narrower band has a norm below .325, despite zero misses in
the smaller-radius finite table.

## Last cross-check

Keep the same inputs and build `width.cpp` with GNU 14.2.0
(`-O3 -std=c++17 -Wall -Wextra` using the local SDK 13.3 wrapper).
The build took .36+.31/10, with a linker warning for libstdc++
built for a newer target. Both outputs matched the Clang tables,
4.94+.02/15 and .86+.06/9. A repeat of the Python matrix
and diameter calls matched their JSON files as well
(2.73+.03/9 and .13+.00/5). The two compiler runs share
the C++ algorithm. The independent endpoint and band checks
above use different algorithms. No test here concerns the
entire infinite sequence.
