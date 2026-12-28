# Which product trees can prove an interval by Hall splitting?

2026-12-28, from `d74f18d939a38edcf6bb8acdbcd5ff907ddc9152`.
This is a restriction on a proof method. It gives **no gap in a
spectrum or sumset**. In particular [the successful tables](../2026-12-28-shift/)
can discard parts of a product and use more than one projected landing
to cover a selected band.

* This page gives a necessary and sufficient test on two real Cantor
  sets. A successful branch-dependent tree always has a global
  interleaving of decreasing gap orders.
* [Three digits](ternary.md) rule out such a tree if even one side
  is presented by a finite graph and the other is **any** Cantor
  subset of the three-digit set. Both coordinates allow independent
  smooth changes of variables. The obstruction even tolerates a
  fixed small relaxation in the split rule.
* [Missing continuations](dimension.md) give a uniform loss of
  Assouad dimension inside any fixed irreducible finite graph for
  either coordinate of a hypothetical success. The other coordinate
  may be pruned arbitrarily.
* [Conditional elimination of interval pairs](pairs.md) rules out
  **arbitrary** Cantor subsets in both coordinates if both avoid
  `1313,3131,21312`, or if just one avoids `131`. The first case
  applies throughout the remaining part of Berstein's interval.
  All 890 jobs close in two implementations.
* [Tests](check.py) check the numerical inequalities and compare the
  criterion with direct recursion on finite trees.
  [Exploratory computations](experiments.md) are separate.

## The rule

Let $A,B$ be nonempty real Cantor sets (compact, perfect, nowhere
dense). A piece at the root is a whole set. At each node, cut one
piece at an internal complementary interval, retain **both** closed
pieces paired with the unchanged opposite piece, and require
$$
    \text{length of opening}\ \le k\cdot
          \operatorname{diam}(\text{opposite piece}).
$$
Here $k>0$ is fixed. Require both diameters to tend to zero along
every infinite branch. Choices at distinct nodes may depend on the
pieces on both sides and on the entire past. The pieces are
intersections with intervals, and every cut opens an original gap.

For $k=1$ the sum of the two convex hulls is covered at each step,
since the two projected children overlap or touch. Nested compactness
therefore puts the entire initial hull sum in $A+B$. Reflection,
translation and a nonzero relative slope can be included in the
initial sets. For $k>1$ we only use **impossibility** of the more
permissive rule.

Write $W_A=\operatorname{diam} A$, $G_A$ for the maximum gap length
in the hull, and $A[t]$ for the finite partition cutting all gaps of
length **at least** $t>0$. Put
$$
 w_A(t)=\min_{D\in A[t]}\operatorname{diam}D .
$$
Define $W_B,G_B,B[t],w_B(t)$ similarly. The maximum diameter in $A[t]$
tends to zero as $t\downarrow0$. Indeed surviving intervals of
uniformly positive length would have a subsequential limiting
interval of positive length containing no open gap in its interior.
All finite-stage pieces have positive width by perfectness.

## Interleaving theorem

The following are equivalent.

1. A tree exists.
2. $G_A\le kW_B$, $G_B\le kW_A$, and for **every** pair of original
   gap lengths $r$ of $A$ and $s$ of $B$,
   $$
       k w_A(r)\ge s\qquad\text{or}\qquad k w_B(s)\ge r. \tag{1}
   $$
3. Sort the gaps *within each set* by nonincreasing size, breaking
   ties arbitrarily. There is a global interleaving that works at
   every pair of pieces. At each stage cut the indicated one gap
   wherever it still occurs, skipping pieces unaffected at this
   stage.

**Necessity.** Every gap must be opened to obtain shrinking pieces.
This gives the initial inequalities. Choose $x,y$ in minimizing
pieces for $A[r],B[s]$ and follow the branch retaining $(x,y)$.
Both current pieces eventually lie in their selected pieces. Suppose
the $A$ piece first reaches this containment before the $B$ piece.
From that time on its width is at most $w_A(r)$. The still outstanding
separation on $B$ needs an opening of size at least $s$, proving
the first alternative. The reverse order proves the other one.
Containment cannot first occur simultaneously since only one
coordinate changes, and both partitions are nontrivial.

**Sufficiency.** After $i,j$ gaps in the given orders let the
minimum widths be $a_i,b_j$ and the next gaps $g,h$ respectively.
Maintain $g\le k b_j$, $h\le k a_i$. We may advance $A$ if
$h\le k a_{i+1}$, because the following $A$ gap is no larger than $g$.
If this test fails, then $k w_A(g)\le k a_{i+1}<h$ even in a tie.
By (1), $k b_{j+1}\ge k w_B(h)\ge g$, so we may advance $B$.
Neither counter can remain bounded forever, since then a fixed
positive next gap would be limited by a width tending to zero.
This proves 3. Deleting skipped stages on each branch gives 1.
$\square$

### A scale test

Suppose $A$ has a nonempty compact portion of diameter $d$ at
distance at least $r>0$ from its complement in $A$. Assume it is
a proper portion and $d<r$. It is a whole piece of $A[r]$
(two-sided separation is only needed when both sides are present).
Whenever each side has such a portion with
$$
 k\,d_A < t \le r_A,\qquad k\,d_B < t \le r_B,\qquad k\ge 1,
$$
there is no tree. One can apply (1) to the shortest adjacent
exterior gaps for the two portions. More generally it suffices that
$k d_A < r_B$ and $k d_B < r_A$. This last version
works even without $d_A<r_A$ or $d_B<r_B$. Follow the pair until
one piece lies entirely in the corresponding portion. On the
other side there must still be a cut of length at least its
separation, since the current piece contains points inside and
outside that portion. The test does not follow just from
having thickness below one on both sides. The bad scales must be
matched.

For example take the two-branch affine Cantor set $D$ with hull
$[0,1]$, contraction $3/10$ and translations $0,7/10$. Its first
gap already gives thickness at most $3/4$, as does the scaled copy
$D/2$. Yet $D,D/2$ admit successive full levels of cuts, first on
$D$ and then on $D/2$. The lengths $2/5,1/5$ fit the opposite
widths $1/2,3/10$, and each cycle scales by $3/10$.
For three-digit fractions the next issue is recurrence of scales.

### Status and next question

The arguments use the real line and elementary matrix estimates.
No infinite conclusion below relies on the floating-point probes.
Can two deeply pruned, non-graph-directed subsets of the three-digit
set pass (1)? Any such construction would still have to verify the
other positions and the connection to the Lagrange spectrum before
it could apply to Berstein.
