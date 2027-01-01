# Full classical marked fiber at 4.2: strict dimension bounds and an exact-center obstruction

1 January 2027 JST. Baseline main `841cdc8` (PR #205). This is a new theorem about **all exact-center witnesses** at 4.2, not the assertion that 4.2 is an interior point, a spectrum gap, or a limitation of all interval-covering constructions.

For a two-sided sequence of positive integers define its Perron heights by

\[
h_i=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots].
\]

Write \(D_t\) for the set of left fractional values \([0;a_{-1},\ldots]\) of **all classical** two-sided sequences with \(h_0=t\) and \(\sup_i h_i=t\); the center is marked at index 0. Write \(D_t^*\) for the subset with \(\sup_{i\ne0}h_i<t\). No ordinary language restriction is part of either definition.

**Theorem.** For \(t=21/5=4.2\),

\[
0.441<\dim_H D_t^*\le\dim_H D_t\le\overline{\dim}_B D_t<0.442.
\]

Consequently the set formed by arbitrarily recombining left and right arms of exact marked 4.2 witnesses, **even ignoring every noncentral-height requirement on the recombined sequence**, has upper box dimension less than \(0.884\). In particular this exact-center-only construction cannot produce a nondegenerate interval. This does not rule out an interval around 4.2 from other representations, including arms whose original heights vary.

## 1. Alphabet and exact inner/outer height checks

Every classical sequence of maximal height at most 4.2 is ternary. A digit at least 5 is impossible by positivity. If all digits are at most 4 then each fractional tail is greater than 1/5, so a digit 4 gives height greater than 4+2/5>4.2. For ternary infinite tails use the invariant interval \(J=[5/19,19/24]\). To see this interval contains all such tails, start from arbitrary exterior tail in J and precompose each finite digit prefix. The three maps preserve J and diameters tend to zero, so the limit belongs to J. The maps' first-digit image intervals are pairwise disjoint with positive gap. At digit≤2 the height is at most \(2+2\max J<4.2\), hence the marked digit must be 3 and both fractional values satisfy \(x+y=6/5\).

For the upper graph we forbid the 387 words in `receipts/necessary-8.bans` **within** each arm. For every such word, `receipts/necessary-8.json` records a particular center 3 and a rational lower height bound, using arbitrary ternary exterior tails in J, strictly greater than 4.2. Thus these bans hold in every full classical sequence of maximal height≤4.2. The upper graph ignores extra restrictions crossing the marked center; this only enlarges the upper-model fiber. No equality of this outer model with the full fiber is assumed.

For a lower graph use the 679 reversal-invariant bans in `receipts/inner-8.bans` and the binary outward stems

    11211121112111211121112
    111112111211121112111211

`source/make_bans.py` generated these lists by an alternating left/right tree around a candidate 3, terminating branches when the lower bound exceeds threshold, the upper bound is strictly below threshold, or the depth reaches 16. For the inner list only, every unresolved depth-16 word is forbidden as well. Reversal closure and removal of words containing a shorter forbidden factor do not change the avoidance language. The necessary list and inner list are checked **independently** in `source/audit_guard420.py` by exact matrix products instead of digit recurrence. The audit verifies individually every necessary ban, and traverses every potentially legal ternary central-3 window up to radius 8, pruning only when a forbidden factor occurs. Every remaining branch is discharged by an exact upper bound less than 4.199999. In the independent audit 2,380 tree nodes are visited, 998 pruned and 589 leaves accepted; the maximum accepted upper bound is `2326670418/553969283`. (This is the bound on the ordinary language, not a bound on the marked height.) Every noncentral 3 farther than eight sites from the mark sees such a window wholly inside one arm. All noncentral 3s within eight sites of the mark are excluded by the two binary entrance stems. Thus every infinite lower-model equality path gives an actual **strict classical marked witness** in \(D_t^*\). This suffices for the lower dimension estimate; we make no Lagrange or padding claim for this full-fiber theorem.

The same longer binary stems are checked directly by the independent guard audit and both pressure implementations.

## 2. Complete finite equality graphs

For a fixed rational sum and finite language the exact graph mechanism is the previously verified rational fiber method, as in the [4.1](../2026-12-25-fiber-410/README.md) and [4.3](../2026-12-25-fiber-430/README.md) results. Here we spell out the finite graph and dimension implications.

Let \(C_k=\left(\begin{smallmatrix}0&1\\1&k\end{smallmatrix}\right)\), \(C_w\) the ordered product. At the mark the tail equation is represented by the invertible matrix

\[
H_0=\begin{pmatrix}0&5\\5&-6\end{pmatrix},\quad (x,1)H_0(y,1)^T=0.
\]

After finite prefixes \(u,v\), it has residual \(C_u^T H_0 C_v\) up to sign, determinant of absolute value 25. Each finite state tracks this integer matrix (or its equivalent Möbius relation) and the two longest proper-forbidden-prefix suffix states. A legal digit updates the selected suffix and residual; require that the residual has a zero on J², tested exactly by its four corner values (continuous bilinear form). The choice of arm is deterministic and depends only on the current matrix. The original code `source/fiber.py` uses a Möbius-relation representation and the slope at 1/2; the independent `source/fiber_alt_history.py` uses the bilinear form and slope at 5/7, and independently reconstructs the suffix automaton and sink removal. Both enumerate reachable exact states to exhaustion under the budget, then delete vertices that cannot reach a cycle. Neither relies on a conjectured matrix-size bound for this specific certificate.

Every actual pair in the designated (upper or lower) arm language follows the graph: at each vertex read its selected arm's actual next digit, respecting the suffix condition and the true zero condition. Conversely an infinite graph path extends both arms indefinitely. If one arm stopped, finiteness would force a repeat of a residual while reading only the other arm, hence a nonempty positive-digit CF product equal to ±I by invertibility, impossible. Both nested physical CF cylinders therefore shrink to points. At each prefix there is at least one zero in the remaining J²; by compactness the resulting physical pair has exact sum 6/5. Infinite paths exhaust the relevant language equality model (with fixed stems in the lower case). Every live finite path has an infinite continuation.

For comparability, at a zero of the tail relation \(y=T(x)=(ax+b)/(cx+d)\), \(|T'(x)|=25/(cx+d)^2\). The absolute determinant is constant, the matrices are finite, and \(cx+d\neq0\) at a zero because the matrix is invertible. Uniform boundedness above and away from zero also follows directly from \(|cx+d|\le |c|+|d|\) and \(|a-cy|=25/|cx+d|\le |a|+|c|\). Differentiating the physical equation \(F_u(x)+F_v(y)=6/5\) therefore bounds the two physical word derivatives' ratio above and below by fixed positive constants on every prefix admitting a zero. This gives comparability of the left and right cylinder scales, independently of any particular reading policy.

## 3. Exact finite pressure and dimension bounds

Start the denominator product for each arm with ratio 1/2 in J. Reading digit k multiplies the product by \(k+r\) and updates \(r\) to \(1/(k+r)\), remaining in J. For a word with matrix bottom row (C,D), initialize at 1/2 so the resulting product is \(B/2+D\) where B is its top-right entry; it is uniformly comparable to D (between D and 3D/2 for nonempty words). Fixed stem products are harmless constants. The derivative of its left or right map is \(1/(Cx+D)^2\), hence physical cylinder size is comparable to the corresponding product's reciprocal square. Comparability of the two derivative scales above makes the two products \(E_L,E_R\) comparable at every prefix.

Retain six recent digits of each arm; reversing that history and applying their CF maps to J encloses the current denominator ratio, including after a fixed stem. The independent alternate algorithm also uses the longer exact suffix context when available. At each edge digit k, use \((k+r)^{-s}\) with the lower ratio endpoint for the upper bound and the upper for the lower bound. Rational integer-power comparisons round this weight outward on the grid \(10^9\), never using floating fractional powers. The positive integer-vector iteration checks all finite row inequalities \(A_s v<v\) (upper) or \(A_s v>v\) (lower); only final strict integer comparisons count.

Stop an infinite path when \(E_LE_R\ge1/h\), for small h. The overshoot is at most 4; the two products remain comparable, so both rectangle sides are comparable to h. Distinct stopped rectangles have disjoint interiors: paths diverge first at distinct digits on the same selected arm at a common state, and these first-digit cylinder intervals are strictly separated. Each rectangle contains an actual point of the model equality line.

For the upper inequality, telescoping the positive vector along any stopping antichain bounds the total vector-weighted products of upper edge weights by the root vector entry. Each stopped path's true product weight is a constant times \((E_LE_R)^{-s}\), at least a uniform positive constant times \(h^s\), and the computed upper product dominates it. Hence \(O(h^{-s})\) rectangles suffice to cover the full outer model and its left projection. For the lower inequality, assign each edge probability proportional to its lower edge weight times the child's vector entry. The normalizing sums exceed the parent entry. Telescoping bounds each stopped cylinder's mass by a constant times \(h^s\). Only boundedly many stopped rectangles can project onto any interval of length h: all meet the equality line, so these rectangles lie in a common square of side \(O(h)\), are disjoint in their interiors and each has area bounded below by a positive constant times \(h^2\). The projected probability measure therefore has mass \(O(h^s)\) on such intervals, yielding the Hausdorff lower bound. Finite strict inequalities persist for slightly altered powers (use the unrounded exact extrema, continuous in s, and the same vectors), giving strict inequalities in both claimed directions.

The exact receipt table is as follows (the lower uses the longer binary stems).

| direction | implementation | base reached/live | history states | power | smallest strict integer slack |
|---|---|---:|---:|---:|---:|
| lower | original | 9997/8708 | 9290 | 0.441 | 69044312971443199204 |
| lower | independent alternate | 10072/8781 | 9129 | 0.441 | 43790505076141942902 |
| upper | original | 9159/8190 | 8730 | 0.442 | 2760416731207030022200 |
| upper | independent alternate | 9232/8260 | 8820 | 0.442 | 1370978940591044449680 |

Thus the full-fiber lower/upper bounds are independently certified by two different exact implementations, with separately audited necessary and strict ordinary guards.

## 4. Exact-center recombination obstruction

All exact marked 4.2 pairs have right fractional projection exactly \(6/5-D_t\); equality holds because every left member has some corresponding marked witness, and the right arm is then fixed by the sum. The recombined height set ignoring all guards is therefore \(4.2+(D_t-D_t)\). If \(N_h(D_t)\) denotes the number of intervals of diameter h needed to cover \(D_t\), the difference set is covered by at most \(N_h(D_t)^2\) intervals of diameter 2h. Hence its upper box dimension is bounded by \(2\overline{\dim}_B D_t<0.884<1\), proving it cannot contain an interval. This argument concerns only recombination of arms from exact 4.2 witnesses; arbitrary nearby-height generators are not excluded. There is no interval registry change.

## Replay

From `receipts/`, all proof checks use Python standard library only. The following re-runs the finite pressure calculations to generate their exact receipts.

```
python3 -BS ../source/audit_guard420.py 8 | diff -u audit-guard8.json -
python3 -B ../source/fiber.py 21/5 inner-8.bans 11211121112111211121112 111112111211121112111211 6 0 300000 .441 | diff -u lower8-441.json -
python3 -B ../source/fiber_alt_history.py 21/5 inner-8.bans 11211121112111211121112 111112111211121112111211 6 0 300000 .441 | diff -u alt-lower8-441.json -
python3 -B ../source/fiber.py 21/5 necessary-8.bans '' '' 6 1 300000 .442 | diff -u upper8-442.json -
python3 -B ../source/fiber_alt_history.py 21/5 necessary-8.bans '' '' 6 1 300000 .442 | diff -u alt-upper8-442.json -
```

Each recorded arithmetic success concerns an exact finite graph and the stated power. Earlier coarser successful receipts are retained as controls. The failed .442 lower test in the earlier alternate receipt is exploratory and gives no bound in either direction.
