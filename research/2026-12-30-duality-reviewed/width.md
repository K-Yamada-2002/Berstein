# Testing a single projection at small scales

Use a symmetric regular language of
[the one-test criterion](balance.md#one-test-for-a-symmetric-language).
For vertices $i,j$ let $D=K_i\times K_j$ with the maximum metric.
Let $d=\dim_H K_i$, and $\mu$ be a product of Ahlfors $d$-regular
path measures. Existence and equal dimension at every vertex follow
from the [pressure argument](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
or the statement in [the earlier criterion](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-28-boundary-fibers/criterion.md).
In particular balls centered on $D$ have mass comparable to
the radius to the power $2d$. Assume the derivative of a real
$C^1$ function $f$ defined near $D$ has both partials nonzero at
every point of $D$. Write
$$
 Q(f,z,h)=\frac{f(D\cap \overline B(z,h))-f(z)}h .
$$
Call a Hausdorff limit for $h\downarrow0$ a tangent image here.
In this definition the restriction to the small square takes
place **before** applying $f$. For compact $S\subset\mathbb R$
write $b(S)$ for the length of its longest interval, zero if
there is none, and $S^\delta=S+[-\delta,\delta]$.

## Dichotomy

1. If (H) holds, all tangent images, at every point of $D$,
   contain an interval of length at least $c>0$, for fixed $f$.
   For $f(x,y)=x+y$ or $x-y$,
   $b(Q(f,z,h))\ge c$ already at all sufficiently small scales.
2. If (H) fails, outside a countable union of relatively porous
   sets in $D$, **every point has a compact nowhere dense
   tangent image**. The exceptional union has $\mu$-measure
   zero and is meagre. For each $\eta>0$, apart from a null set,
   a positive lower fraction of dyadic scales satisfy
   $b(Q(f,z,h)^\delta)<\eta$ for some **fixed**
   $\delta=\delta(\eta,f)>0$.

In particular for the single, unperturbed addition function it
suffices for (H) to show that
$$
             \liminf_{n\to\infty} b(Q(f,z,2^{-n}))>0             \tag{8}
$$
on a set of positive product measure, or a nonmeagre set.
One may replace $Q$ in (8) by $Q^{\delta_n}$ for **any**
$\delta_n\downarrow0$. This allows arbitrarily slow growth
in the additional precision. All the statements in this note
are implications or equivalences. The sign of (8) on a positive
measure set in cp35 is still open.

## Basic scales

Write $[U]=\left(\begin{smallmatrix}a&b\\c&q\end{smallmatrix}\right)$
for a prefix, $\ell_U=q^{-2},\ r_U=c/q,\ e_U=\det[U]$.
On $[0,1]$ the absolute derivative of $F_U$ lies between
$\ell_U/4$ and $\ell_U$. We have
$$
              F_U(x)=F_U(0)+e_U\ell_U p_{r_U}(x).              \tag{9}
$$
One digit changes $\ell$ by a factor between $1/16$ and one.
Two digits reduce it uniformly, and
$\ell_{UA}=\ell_U\ell_A/(1+r_U F_A(0))^2$.
Distinct one-digit hulls on $[1/4,4/5]$ are separated. Thus the
cylinder of $U$ is separated from all other addresses by at
least $c_0\ell_U$ for some $0<c_0<1$, using the first different
digit and monotonicity of $\ell$ under extension. This also gives
unique addresses in our deterministic graph.

For two prefixes $U,V$ at comparable scales with terminal states
$p,q'$ use the complete rectangle
$F_U K_p\times F_V K_{q'}$. Expand $f$ at $z$ in the rectangle.
After translation and division by $e_U\ell_U\partial_1 f(z)$
the image is, in Hausdorff distance, within $o(1)$ of
$$
       p_{r_U}(K_p)+ T p_{r_V}(K_{q'}),\qquad
       T=\frac{e_V\ell_V\partial_2 f(z)}
               {e_U\ell_U\partial_1 f(z)} .                    \tag{10}
$$
Here the translation may be taken to subtract $f(z)$ and
add back the linear terms from the two coordinates of $z$
relative to the respective $F_W(0)$. Equivalently the centering
value is $f(z)+Df(z)((F_U0,F_V0)-z)$. The signs of this
normalization do not affect interval lengths. The error is
uniform by uniform continuity of the derivative, and vanishes
identically for affine $f$. The ratio stays in a compact subset
of $\mathbb R^*$. These assertions hold also when the scales of
the rectangles are bounded fractions of a starting ball and the
derivative at a different point of the ball is used, with the
expansion still centered at the rectangle.

## Success and failure at a single pair

Under (H), the interval transport of
[(4)](balance.md#transport-on-actual-paths) works at **all** initial
shapes in $[0,1]$ since the target hypothesis now holds on a real
neighborhood. Updated shapes need only be close to the desired ones.
A finite subcover gives a common positive lower bound on interval
lengths for all the parameters of (10) when
$1/16\le\ell_U/\ell_V\le16$. For each $z$ take its two first
prefixes stopping at $\ell\le h$. Both scales exceed $h/16$,
so the rectangle is inside the square and the interval lengths
after scaling by $1/h$ have a uniform positive lower bound.
Limits of approximations to such intervals contain an interval of
that length, by taking a subsequence of endpoints. This proves
the first part, including the exact assertion for addition and
subtraction.

Now assume failure. By the [relative test](balance.md), fix a
single pair of end states $p,q'$, two realizable shapes $r_*,s_*$
and a nonzero ratio $T_*$ such that
$$
              S_*=p_{r_*}(K_p)+T_*p_{s_*}(K_{q'})
$$
has empty interior. We show how to visit any neighborhood of
this triple uniformly in a starting rectangle. The neighborhoods
can shrink arbitrarily slowly. For each **fixed** tolerance the
number of appended digits needed below is uniformly bounded.

Start with any two prefixes whose scales have ratio in $[1/16,16]$,
any point in their rectangle for the choice of the two derivatives,
and the associated ratio in (10). Extend both paths to the required
end states, with the updated triple in the specified neighborhood.
Indeed the two-loop argument first forces the shapes by fixed
final words and then chooses the ratio by the two free repetition
counts and parities. All starting shapes in $[0,1]$ are allowed
for this approximation. For fixed states each strictly successful
pair of extensions works on an open neighborhood of the starting
data. Take a finite subcover by compactness of those data. These
extensions also work, with slightly larger tolerance, with the
derivative evaluated anywhere in the small starting rectangle.
The final ratio being close to $T_*\ne0$ means that the final
scales are comparable with constants independent of tolerance,
if tolerances are small enough. The comparison to the **initial**
scales is allowed to depend on tolerance.

## Visits on the tree

Use successive partitions into rectangles formed by stopping
both arms at $\ell\le 2^{-k}$. They refine, and all rectangle
masses are comparable to $2^{-2dk}$ since the rectangles contain
balls of uniformly comparable radius about their points. For
one tolerance fix a block length $m$. It may be chosen so large
that in **every** rectangle at level $k$ a rectangle at level $k+m$
lies inside the two extension cylinders just built. Indeed the
extension scales are at least a fixed fraction of $2^{-k}$.
For each starting rectangle choose one such descendant, called a
visit. Membership has conditional probability at least a fixed
$c_m>0$ with respect to this partition.

At a visit let $U,V$ now denote the two extended prefixes, prior
to any extra digits used to reach the end of the block. For any
point $z$ of the selected descendant, take a dyadic $h$ in
$$
     [c_0\min(\ell_U,\ell_V)/4,\ c_0\min(\ell_U,\ell_V)/2].
$$
The ball at $z$ meets only the extended rectangle. By further
increasing $m$ if needed we may have
$2^{-k-m}<h<2^{-k}$ in every block. Thus $Q(f,z,h)$ is contained
in a small neighborhood of a translate of $sS_*$ where $|s|$
is bounded above and away from zero by fixed constants independent
of tolerance. The translations are uniformly bounded, since
$Q$ contains zero. The neighborhood radius tends to zero as
tolerance tends to zero and $k\to\infty$, by (9)–(10) and continuity
of the compact sets in the three parameters.

For any fixed tolerance use the blocks starting at $k$ a multiple
of $m$, ignoring a finite initial part. The set missing all visits
from some fixed block onwards is relatively porous. Indeed inside
any sufficiently small ball centered on that set take the block
rectangle through the center at the first block scale smaller
than the radius. Its selected descendant contains a relative
ball of comparable radius, with constants allowed to depend
on $m$. These exceptional sets are nowhere dense and null, the
latter also following by multiplying the conditional failure
bound $1-c_m$. Take a countable sequence of tolerances tending
to zero and omit these countably many sets. At every remaining
point choose a visit for each tolerance on successively smaller
scales. By compactness of the hyperspace of nonempty compact
subsets of a bounded closed interval, take a convergent subsequence,
also taking limits of the translations and multipliers. The limit
is a subset of a translate of a scaled $S_*$ and so is nowhere dense.

For the frequency statement, $b(S_*^\delta)\to0$ as $\delta\to0$.
Otherwise limit a sequence of nondegenerate intervals of lengths
bounded below to get such an interval in $S_*$. This applies
uniformly to our bounded translations and scalings. Fix a small
enough tolerance and $\delta>0$ for the requested $\eta$. For
all large blocks each visit gives the required inequality at a
dyadic scale in that block. If $N_n$ counts visits among $n$
successive blocks then
$$
           \int e^{-N_n}\,d\mu\le(1-c_m(1-e^{-1}))^n
$$
by conditioning on the start of the last block and iterating,
normalizing $\mu$ to a probability. Thus the probabilities
$N_n\le c_m(1-e^{-1}) n/2$ are summable. This gives the
claimed positive lower frequency, first for countably many
$\eta\downarrow0$, then for every $\eta>0$. This proves (8)
and its version with added tolerances.

In particular failure of (H) forces small relative component
lengths along every sequence of local finite approximations
at these dyadic scales having error $o(h)$. It is essential
here to follow the product point and restrict both prefixes.
The same interval globally can be filled by much more distant
representations.
