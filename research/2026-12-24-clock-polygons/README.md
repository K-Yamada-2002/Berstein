# Return-clock graphs and correlated projective image certificates for Short13

24 December 2026. Based on the previously checked Short13 first-return list and
physical projective coordinates of PR #111, head
`b170d90b3ecb736333d06b3f4dec11b8c13a3f15`.
The Short13 forbidden language and its noncentral cap have not been changed.

**Verified results here:** compact, shape-compatible graph presentations of
unchanged finite first-return alphabets; exact graph/shape/language audits; an
exact strict local separation between a correlated sloped-polygon cover rule
and a specified uniform-across-shapes rectangular rule on the **same** frozen
candidate; and an exact checker for a complete triangulated candidate and its
convex image-hull proof. Positive closure replay here is the earlier affine
toy control, **not** a continued-fraction/spectral theorem. No new spectral
interval, endpoint, gap, or proof of (H) is being claimed.

## 1. Stop at branch points, not just complete first returns

Let $W$ be a finite prefix-free list of first-return words to the all-2
Short13 hub. The previous one-state return IFS consumed an entire word of
$W$ on each nontrivial move. This can make the left/right width-ratio
adjustment coarse: one whole return may have many more digits than another.

Use the **proper-prefix trie** of $W$ instead. Its root is the hub; an
edge appends one digit; finishing a return word goes back to the root.
Every infinite path is exactly an infinite concatenation of words of
$W$. The first-return property implies prefix-freeness; every proper
prefix can reach the root in bounded length. Retain the proper-prefix
clock rather than immediately merging all states with equal future
languages. If $p$ is the current proper prefix, a possible past
shape is the image of an admissible root-past shape under the
reverse-prefix matrix. The images are often much narrower than the
union over all future-equivalent prefixes.

For the 18-word subsystem, the ordinary future-only quotient has 13
states and maximum past-shape box width **0.157994269753**; keeping
29 raw prefix states reduces the maximum to **0.029557078096** and
mean width from about 0.02565 to about 0.002215. This is not a change in
the allowed future language.

A state with exactly one next digit need not be a stopping point.
Starting at a branching state, follow a chosen first digit through all
forced single-successor states until the next branch. This always stops:
the raw trie must finish the word in bounded length and the root is a
branch. Treat this whole forced segment as a block move. An arbitrary
legal path of the original trie has an identical block path. The
hull and past-shape bounds are still valid under block composition.

After contraction, identify only block-future-equivalent states. Split
such classes by the width of the joined actual past-shape enclosure
(greedy cap .02, root kept separate), and refine these classes until the
block-labelled transitions are congruent. This is a deterministic
language quotient: labels of equivalent classes and their destination
classes agree for each block word, so all finite and infinite future
paths lift to the original graph. Taking the rational convex hull of the
constituent bounds preserves the inclusions, since each map is monotone.

At a branch with three available first digits, additionally allow
restrictions to 12 or 23. They consume no digit and land in a different
partial layer; a partial state must consume at least one digit on its
next actual move. If two partial states have identical block words and
destination states, merge their past hulls only up to cap .04. The exact
next-tail hulls must agree, and shape invariance on all incoming and
outgoing transitions is then checked independently.

The final graphs retain all branch-point moves, as well as legal
compositions of two such moves up to a 9-digit total (a mandatory first
block is retained even if longer). Additional positive-length moves
or restrictions do not enlarge the original Short13 language.

| first-return words | raw proper prefixes | ordinary branch states | total with partial states | exact max ordinary shape width (decimal) | legal block moves |
|---:|---:|---:|---:|---:|---:|
| 18 | 29 | 9 | 23 | 0.029557078096 | 648 |
| 40 | 61 | 19 | 41 | 0.029705854079 | 1044 |
| 80 | 122 | 36 | 71 | 0.029705854079 | 1819 |
| 225 | 344 | 66 | 139 | 0.029705854079 | 3644 |

See [graph generation](trie_chart.py), [exact raw-language and invariant
bounds](graph-audit.jsonl), [full return-language audit](clock-language.jsonl)
and [dimension audit](clock-dimension.jsonl). The checker
`trie_audit.py` reconstructs the unminimized suffix automaton directly
from the explicit forbidden words, enumerates all reachable pairs of
graph state and raw suffix context starting with an all-2 past, checks
every block path and both rational interval inclusions, and checks that
the root past enclosure strictly contains $\sqrt2-1$. The separate
`clock_language_audit.py` reads the emitted graph, independently takes
the shortest ordinary outgoing block for each first digit, compares that
graph with the literal prefix trie, and verifies every original return
word ends back at the root. It checks that compression did not discard
old returns, not merely legality of the retained words.

For the same finite one-state IFS, the invariant tightened root hull and
strict separation of all first-return cylinders give lower dimension
bounds $>1/2,>.53,>.56,>.58$, respectively for 18,40,80,225 words.
The exact lower sums of the minima of absolute derivatives to these
powers are stored in [the dimension receipt](clock-dimension.jsonl).
The last calculation uses integer powers and downward rounding to
$10^{-15}$; no numerical root or fitted transfer operator enters the
test. For completeness, if $m_w=\min_I |F_w'|$ and
$\sum m_w^d>1$, choose $d'>d$ still satisfying it, weight branches
by $m_w^{d'}/\sum m_v^{d'}$, and iterate. A cylinder has mass at most the
product of these powers and length at least $|I|\prod m_w$.
The composition distortion is uniform for CF branches (positive
bottom-row coefficients), and the finite branch set gives a positive
minimum contraction. At a stopping scale $h$, first cylinders of
diameter $\le h$ have diameter bounded below by a fixed multiple
of $h$, disjoint interiors, and only a bounded number meet any radius
$h$ ball. The Frostman bound at exponent $d'$ follows. These are
dimension lower bounds, not interior or thickness-product claims.

## 2. Correlation of q and z survives an exact Möbius transition

Fix two normalized rational invariant tail hulls $x,y\in[-1,1]$.
For a past-shape parameter $r$ on a real tail hull with midpoint $m$
and half-width $h$, put $\rho=rh/(1+rm)$; similarly $\sigma$ for
the other tail. The projective form for a physical additive equation is

$$
 H=\begin{pmatrix}A&1-q\\
 \epsilon q&z-\epsilon A\end{pmatrix},
 \qquad A=\frac{\sigma(1-q)+\rho\epsilon q-\rho\sigma z}
                  {1-\epsilon\rho\sigma}
$$

with $0<q<1$, $|z|<1$, $\epsilon=\pm1$. This is the same physical
two-dimensional chart as the previous evening's report. The denominator
$p=1-\epsilon\rho\sigma>0$. The strict conditions
$|A|<\min(q,1-q)$ give a nonzero derivative in each normalized variable
on the whole hull, and the two signed diagonal corners give values of
opposite signs $(z-1,z+1)$. In particular each admitted configuration
has a zero somewhere inside the product of tail hulls.

For chosen legal prefix maps $L,R$ in normalized coordinates, the
child form is $H'=L^{\mathsf T} H R$. If the move orientations are
$e,f\in\{1,-1\}$, then $\epsilon'=\epsilon e f$.
Writing $H'=(A',B';C',D')$, put
$$
 d=e(B'+\epsilon' C'),\quad n=e\epsilon' C',\quad
 h=e(D'+\epsilon' A').
$$
The child coordinates are $q'=n/d,\ z'=h/d$ provided $d>0$.
The exact physical shape update is inherited from the checked
graph: $r'=(ar+c)/(br+d_0)$ for a word matrix
$(a,b;c,d_0)$; the normalized child's physical coefficient relation
is preserved by substituting the prefix maps into the original additive
equation.

### Convex image-hull lemma

Let $P$ be a closed convex polygon in parent $q,z$ coordinates,
and let $\rho,\sigma$ independently run over closed shape intervals.
Multiply every entry of $H'$ by $p$. The result is affine jointly
in $q,z$ at fixed shapes, and affine in each shape at fixed values of
the other shape and $q,z$. Thus at any such configuration the
unnormalized triple $(pd,pn,ph)$ is a convex combination of its values
at all polygon vertices and the four shape-box corners. If $pd>0$
at those vertices, it is positive everywhere. Taking the child ratios
then yields a convex combination of the corresponding vertex images,
with weights reweighted by their positive denominators. Therefore

$$
 (q',z')\in \operatorname{conv}\bigl(\text{images of polygon vertices
 at the four shape corners}\bigr).
$$

In particular a child convex polygon described by rational linear
half-planes can be certified at just these parameter vertices; the
image does **not** have to fit a rectangular block of q-bins with a
common horizontal z-band. More generally the rational convex hull of
the vertex images can be required to lie inside the whole union of
admitted child triangles. This is an exact sufficient condition,
not generally a necessary one.

For our finite triangular grid, a rational convex image hull of
positive area lies in the admitted finite closed union if every
grid triangle meeting its interior in positive area is admitted.
The interiors of grid triangles partition the chart away from finitely
many grid edges, which have empty interior. Thus the union covers a
dense subset of the image hull, and closedness gives all edges and
vertices as well. Convex polygon interiors are tested for intersection
by the exact separating-axis criterion (a separating edge line of
one of the polygons). No floating computation is used in the verifier.

### Finite closure theorem (conditional on *whole* mask acceptance)

Take a finite set of admitted q,z triangles for all state pairs and
signs, each satisfying the strict inequalities above over its shape
intervals. For each admitted parent triangle:
1. partition the shape rectangle into finitely many closed rectangles
   covering it;
2. for each shape rectangle, subdivide the triangle into a finite
   closed triangular family covering it (the verifier uses recursive
   four-way midpoint subdivision);
3. for each leaf choose a legal pair of prefix/restriction moves, not
   both identities, whose convex image hull is contained in admitted
   triangles for the child state pair and orientation.

Then every parent configuration has a child configuration in the same
admitted family; iterate legal choices. At every finite stage the
child equation has a zero in its hull, so the original equation has a
zero in the corresponding nested prefix product. Finite strict
monotonicity margins bound the zero-point ratio of partial derivatives
away from zero and infinity. At a zero, differentiating the conjugated
form introduces no derivative term from the denominators (the numerator
vanishes). Consequently the ratio in the successive normalized child
coordinates equals the original derivative ratio times the ratio of
the two prefix-map derivatives, including only the finite, nonzero
state-hull normalizations. Since a legal nontrivial zero-digit
restriction always goes ordinary to partial and a partial state has no
zero-digit restriction, at least one arm grows indefinitely. If the
other stopped, the ratio of prefix-map derivatives would tend to zero
or infinity by uniform CF contraction on the invariant hulls, a
contradiction. Both arms grow without bound; the corresponding nested
hulls shrink to actual legal infinite tails and the initial equation
holds by continuity.

To use the complete closure for the earlier transfer theorem, require
an admitted triangle with an interior point corresponding to a
physical additive equation at two **realizable past shapes** lying
strictly inside their checked shape intervals. The corresponding
physical coefficient ratio must be nonzero. Here that requirement
can be checked directly rather than by guessing a q-bin:

For a chosen interior $(q,z)$ and chosen lifted shapes
$\rho,\sigma$, let $B=1-q,C=\epsilon q,D=z-\epsilon A$ and put
$u=B-\rho D,\ v=C-\sigma D$. The physical coefficient relation
gives the exact identity
$$
  (x,1)H(y,1)^{\mathsf T}
  =(1+\rho x)(1+\sigma y)
        \bigl[u P_{\rho}(x)+v P_{\sigma}(y)+D\bigr],
  \qquad P_r(t)=t/(1+rt).
$$
There is a zero in the normalized rectangle, and at that zero
$\partial_x H(x,y)=Ay+B>0$ and
$\operatorname{sgn}(\partial_y H(x,y))=\epsilon$.
Differentiating the displayed identity at the zero (the additive
expression vanishes) proves $u>0$ and $\operatorname{sgn}(v)=\epsilon$.
Thus this point is a genuine normalized additive equation with
coefficient ratio $v/u\ne0$ and target $-D/u$.

Undoing the two affine tail normalizations gives an actual equation
$P_r(\xi)+tP_s(\eta)=T$ with $t\ne0$: indeed, for
$\xi=m+hx$, one has
$P_r(\xi)=m/(1+rm)+[h/(1+rm)^2]P_{\rho}(x)$,
and similarly on the right. Its projective point is the chosen
interior point. The forward coefficient/height transformation is
continuous near this physical configuration (the signed coefficient
normalization is nonzero). Since the past shapes and projective
point are strictly interior, a sufficiently small product of
open real neighborhoods in $(r,s,t,T)$ maps into the same
admitted triangle and shape intervals. Fix a nondegenerate closed
height subinterval inside that product neighborhood. Complete closure
therefore proves (H) with exactly the required robustness, rather
than just membership at one parameter value.

For our reachable graph states, a realizable past is obtained by
appending a finite legal path after the infinite all-2 past; this CF
shape is irrational, so membership in a rational shape enclosure is
strict. For a partial state use its ordinary predecessor past and
the specified future subset. The resulting sublanguage is contained
in Short13 for the raw suffix state reached by this path, by the
independent raw-context audit. A stable band for the subset is also
one for those full Short13 states. Together with the previously
verified Short13 background cap below 4.1, its all-2 hub and connecting
paths, this meets the hypotheses of the existing transfer argument.
This paragraph requires all accepted triangle proofs, not just one
successful one-step example.

## 3. Exact strict gain on a frozen Short13 candidate

This is a comparison of two *finite sufficient tests*, **not** an
interval or gap proof. Use the previously dimension-verified
18-return-word one-state graph `subset18.graph`. Its fixed
`tri18.mask.r0` is the set of triangles retained after a preliminary
floating iteration; it is **unclosed** and used only as candidate data.
Its generating mask is in `tri18.mask.initial` (5,376 monotone candidate
triangles, independently checked). The comparison uses exact rational
arithmetics for the fixed later mask, not trust in the discovery log.
The chart cuts are $q=.04+.92 X/16,\ z=-.99+1.98Y/96$.
Each integer lattice square is divided along its rising diagonal.

Consider the same whole parent rectangle
$$
 \epsilon=-1,\quad q\in[177/400,1/2],\quad
 z\in[99/800,231/1600]
$$
uniformly over the full two shape intervals. Its two triangles (grid
state sign=1, X-bin 7, Y-bin 54) lie in the frozen candidate.
The single allowed move "left unchanged, right append 2" sends the
whole rectangle into the admitted **sign+ parallelogram**
$$
       2\le X'\le7,qquad X'+59\le Y'\le X'+81.
$$
The child parallelogram is a union of portions of the frozen
triangulated mask, checked slab by slab. The two shape intervals and
four parent rectangle vertices give 16 exact image checks. The
strict positive minimum margins in lattice coordinates are about
0.05979, 4.37659, 17.29612 and 0.01553 for the four inequalities.
The independent [direct vertex audit](slope-direct.json) and
[rational polygon proof](poly-1-7-54-0.json), together with the
[second triangle](poly-1-7-54-1.json), certify the whole rectangle.
The separate [convex hull replay](hull-local.jsonl) verifies exactly
which child triangles the images touch (10 per parent triangle);
removing one touched child triangle is rejected.

At a point strictly inside the same parent rectangle, e.g. the short
rational witness $(q,z)=(1243/2500,1409/10000)$ listed in
[slope-direct.json](slope-direct.json), the
old specified rectangular child test fails: enumerate all 360 ordered
pairs of return words or identity (both identities excluded), and all
grid-aligned q spans and common horizontal bands contained in the same
frozen triangular mask. There is **no one donor** that sends the point
to such a rectangle for the full independent shape box. In each
possible q slab, the retained triangles form vertical runs with piecewise
linear boundary. Any common horizontal band over whole slabs must lie
in one run in each slab, hence the complete maximal intersections of
those horizontal bands cover all possible rectangular donor choices.
The negative result is checked once by exact 2D polygon subtraction
over the complete donor library, and again by direct four-shape-corner
evaluation of every move at the rounded rational witness. The
latter finds the minimum grid-aligned child rectangle containing all
its corner images; if even that is not in the mask, no larger rectangle
can work. Boundary-only zero-width q cases are treated on both adjacent
slabs. See [negative first triangle](rect-1-7-54-0.json),
[negative second triangle](rect-1-7-54-1.json).

This proves a strict benefit from accounting for the correlated child
coordinates on an actual continued-fraction configuration: it is not
merely a different candidate grid or more decimal precision. It does not
rule out smaller shape boxes, other masks, unrestricted real cut
positions, other moves, deeper paths, or actual realizability at the
negative witness. In particular it is not evidence of a true spectral
gap. No all-cell closure has been certified on Short13 here.

## 4. Independent exact complete-mask verifier and control

[hull_check.py](hull_check.py) consumes a fixed triangular mask and
a proof receipt giving, for each admitted triangle, a complete shape
partition and midpoint-subdivision tree. It checks the finite tree
coverage, every active parent (no omissions or duplicate IDs), all
strict monotonicity conditions, positive child denominators, and all
child convex image hulls against the same fixed mask. It uses exact
Python Fraction arithmetic. The state-graph admissibility and
shape/bounds proof is separate and must also be audited by
`trie_audit.py`.

The positive control is exactly the prior evening's two affine maps
of contraction 2/5, not a CF system. A demand-discovered finite mask of
20 recurrent triangles is independently replayed with 20 leaf-image
checks and 118 intersected child triangles. Its fixed inputs
`toy.graph`, `toy.closed`, `toy.proof` and
[receipt](toy-hull.check.json) are included. The new exact procedure
can prove an actual finite recurrent family on this positive control;
the fixed-failure control above catches removal of a genuinely touched
child triangle. The complete-mask verifier also rejects a corrupted
affine receipt using both identities. No claim is made that this affine example realizes
any spectral height.

## Replay

All verified parts use Python 3 standard library, and the archived
return list uses xz compression. Run `bash replay.sh` from this
directory. Candidate production (including current floating
demand experiments) is separate and is not used as proof.
