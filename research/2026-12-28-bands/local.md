# Local dimensions from one or two free arms

Use the notation in [the statement](README.md).
For a bilateral digit word $a$ put
$$
 h_i(a)=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots],
 \qquad H(a)=\sup_i h_i(a).
$$
The usual uniform continuity on any bounded alphabet is used throughout.
In particular a Markov value below $4.52173$ has a realization with
$h_0=H$, by shifting to sites approaching the supremum and passing to a
limit. The digits are in $\{1,2,3,4\}$ because a larger digit alone
would be too high.

## Two free arms

Let $t\in I\cap S$. The [principal component criterion](../2026-12-28-components/support.md#2-principal-heights)
gives periodic words with maxima approaching $t$ and arbitrarily long
runs of 2. Cut one period in the middle of such a run, putting
infinite 2 tails outside it. At the 2s the coefficient is strictly
below 4. Every other site agrees with the original word in a window
whose radius tends to infinity, so the new maxima still approach $t$.
These words can be taken ternary in the range below the lower bound
on a transition to 4. For the general range we detail the alphabet
qualification below.

Take any open interval $O$ about $t$, shrinking it inside $I$.
Fix one of these finite words $W$ with padded maximum in $O$.
Keep sufficiently many 2s at both ends, then let the remaining
left and right tails vary **independently** over all binary
continued fractions with digits 1 and 2. Every new site has
height below 4. At the old sites all changes can be made uniformly
as small as desired. Thus every resulting maximum lies in $O$
and is attained at one of the finitely many sites of $W$.
It is also a Lagrange value. Truncate the two binary tails farther
and farther out and separate successive blocks by longer runs of
2s. All sites off the copies of $W$ have height below 4. The
heights at corresponding sites converge to the prescribed ones.

Write $K$ for the full binary continued-fraction Cantor set. Its
Hausdorff dimension is greater than $1/2$. Indeed for each binary
word $w$ of length 5 let $q,q'$ be its last and penultimate
denominators, initialized with the pair $q'=0,q=1$. The minimum
absolute derivative of $F_w$ on $[0,1]$ is $(q+q')^{-2}$ and
$$
 \sum_{|w|=5}\frac1{q+q'}
   =\frac{162451897816017197}{158312406030292800}>1.
$$
Hence the sum of the minima to the power $s$ exceeds 1 at some
$s>1/2$. Giving each word probability proportional to this weight
and iterating gives mass at most $(\operatorname{diam}K_w/
\operatorname{diam}K)^s$ on any cylinder of these blocks, by the
chain rule. At first crossing a given scale the cylinders have
comparable diameters and disjoint hulls. This follows from bounded
distortion of $F_v$ (derivative ratio at most 4) and the fixed
finite block alphabet. Thus the same bound up to a constant holds
on intervals, proving the dimension claim.

For each candidate maximizing site the locus of the maximum being
attained there is closed in $K\times K$. These finitely many closed
sets cover the product, so one contains a product of nonempty
relative cylinders. In those cylinders the maximum, as a function
of the two further unconstrained tails $x,y\in K$, has the form
$$
                  j+F_U(x)+F_V(y).
$$
Here $F_d(x)=1/(d+x)$ and finite words denote compositions in
written order. Both partial derivatives are nonzero. The full
binary set is a smooth non essentially affine regular Cantor
set by [Moreira, Proposition 1](https://arxiv.org/pdf/1612.05782#page=7).
[Moreira's image theorem, Theorem 1](https://arxiv.org/pdf/1611.00933#page=1)
therefore gives Hausdorff dimension 1. This proves the lower
bound for $L$ and $M$ directly, without passing from one spectrum
to the other by a bound on their difference.

For $t\notin S$ one may take $O$ disjoint from $S$. The
[exceptional set estimates](../2026-12-28-components/README.md)
bound the packing dimension of $O\cap M$ by a number strictly below 1.
This proves all four equivalences. In particular $S\subset L'$.
Also $S$ has no isolated point inside $I$, since removing just a
point of $S$ from a dimension-one neighborhood would still leave
dimension 1, contrary to the exceptional set estimate.

**Alphabet.** The proof in $I$ uses at most the four digits of the
chosen block and the binary exterior. On $V$ the whole construction
can use just $1,2,3$. Below $B_1=4.324137906377829\ldots$ even one
4 would have height at least $4+2/5$. For the remaining points of
$V$ one can take $W$ from the [ternary closed cover](../2026-12-28-grouped/README.md)
and its overlap with the earlier span. Those constructions use
arbitrarily long 2 padding with their maxima tending to the specified
value. Equivalently, the ternary interval itself gives dimension
1 in each neighborhood there.

## One free arm

Fix $t\in V\setminus S$. By the preceding argument this excludes
the [whole upper inclusion](../2026-12-28-grouped/README.md).
Choose a graph $Y=A(u,k)$ from the [principal heights construction](../2026-12-28-components/support.md#2-principal-heights)
at $t$, with $u>t$ and $k$ sufficiently large. Write $P$ for the
component of $2^\infty$. We may require all of the following at once.

* The maximum $m$ over $P$ is strictly less than $t$.
* The one-sided projections of $P$ and $Y$ both have Hausdorff and
  upper box dimension $d(t)>11/20$. In fact $P\subset X_t\subset Y$
  as path shifts, and $P$ has the largest projection dimension in $Y$.
* The [split lemma](check.md#the-graph-argument) holds at every
  vertex of $Y$ on a bilateral path, with a common upper bound $c<t$
  on the newly inserted sites, in both reading directions.

Take a small open interval $O$ about $t$ inside $(\max(m,c),u)$.
All paths with $H\in O$ belong to $Y$. Center one of them at a
maximizing 3. Use as its vertex the length-$2k$ block on $[-k,k-1]$.
Only finitely many vertices can occur.

If a vertex can both be reached from $P$ and lead to $P$ it belongs
to $P$. A path through it can nevertheless have one or both ends
outside $P$. To obtain the required statement at the center, first
ensure that the **whole central block is forbidden in $P$**.
This follows by fixing the graph with $m<t$ first, then going to
a sufficiently fine graph in the nested sequence. On the old principal
component all central heights are at most this fixed $m$, whereas
the near-$t$ words have a central height separated above it.
Uniform decay in $k$ excludes the same central block. The finer
principal component projects inside the old one. The open interval
$O$ may be shrunk for the new graph while preserving the fixed
positive separation below it.

Now either there is no path to $P$, or there is no path from
$P$. In the first case the entire right continuation is unique.
Otherwise at the first differing digit the split lemma would
provide a path to $P$. For this use the same infinite past through
the vertex for both continuations. In the second case the reversed
argument fixes the left continuation. A unique infinite continuation
in a finite graph is eventually periodic, as repeating a vertex
must repeat its whole future in that reading direction. Including
the finite half of the central vertex gives a finite list of fixed
arms. This also proves that every nonprincipal component supporting
cycles is simple, since any internal branching in either direction
in a strongly connected component forces branching in both directions.
Thus $O\cap L$ is finite, by the
[eventual-component argument](../2026-12-28-components/support.md#4-the-exceptional-height-sets).
In particular $t\notin L'$. This completes $S=L'$ on $V$.

For the Markov values in $O$, the other arm belongs to the projection
of $Y$ in its reading direction. Taking the finite union of the
corresponding translates gives
$$
              \dim_P(M\cap O)\le d(t).
$$
If $t\in M'$ we next prove the matching Hausdorff lower bound in
every neighborhood, with the finitely many values of $L$ omitted.

Choose distinct $t_i\in M\cap O$ tending to $t$ and realizations
with $h_0=H=t_i$. Pass to a subsequence with a common central vertex
and a common fixed arm, say on the left. Let $b$ be the limsup
towards that end. It depends only on this arm, so $b\le t_i$ for
all $i$. Discard a possible equality. Given an arbitrarily small
open interval $O_1\subset O$ around $t$, take two of these values
in $O_1$, both strictly above $b$.

At the first differing right digit use the separator of the split
lemma. With the infinite separator the height at 0 is between the
two specified values, and every retained height is at most their
maximum. At all new sites the bound is $c$. Make the separator
finite with an all-2 ending. The new-site bound persists, and the
retained heights change uniformly by $o(1)$ by contraction through
the arbitrarily long common prefix at the cut. Thus the maximum
belongs to $O_1$ and the height at 0 is strictly above $b,m,c$.
These conclusions use strict margins to the ends of $O_1$, and
allow equality of the limiting central height with either value.

Finally, after sufficiently many 2s, continue from the constant
vertex along an arbitrary infinite path in $P$. The set $K_P$ of
these future fractional tails has dimension $d(t)$ since every
vertex of $P$ is reachable from that vertex by a finite path.
All new sites there are bounded by $m+o(1)$ by comparison with
the same path preceded by infinite 2s. The other changes tend to
zero uniformly off the run of 2s. On the far left the limsup $b$
gives a uniform bound below the height at 0 beyond a fixed distance,
since the whole left side is fixed. Hence for every free tail the
maximum is in $O_1$ and attained in a **fixed finite set of sites**
to its left.

Each site gives a fractional-linear function of the free fraction
with nonvanishing derivative. By the same closed-cover argument one
of the maximizing sites works throughout a relative cylinder in
$K_P$. That cylinder has dimension $d(t)$ by transitivity. The
resulting values contain a bi-Lipschitz image of a full-dimensional
Cantor cylinder. Indeed $P$ has branching and any finite prefix
can be followed by a return to a branching point. Shrink the cylinder
once more to avoid $O\cap L$, a finite set. This proves the lower
bound for $M\setminus L$ as well. In particular each neighborhood
of $t$ contains a perfect set in $M$, proving $t\in M''$.
For $t\in S$ use that $S\subset M'$ has no isolated points.
The reverse inclusion $M''\subset M'$ holds by closedness of $M'$.
