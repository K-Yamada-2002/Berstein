# Getting the full exponent with a strict maximum

Here we prove the lower bounds in [the finite formula](finite.md).
Use any qualifying pair $C,D$ of (2) for $M$, or take $D=C$
with $p_C>a$ for $L$. We can assume $d_C+d_D>0$.

## Large loop families with smaller maxima

For each branching end $E$ we need a full shift of loops in $E$
whose projection dimensions in both directions are at least
$d_E-\epsilon$ and whose bilateral maxima are bounded by
$q_E<p_E$. We can take $\epsilon>0$ as small as desired.

There are only finitely many words realizing $h_0=p_E$ in $E$.
Indeed at each central vertex both arms must be optimal and the
values determine the digit sequences. They have eventually periodic
ends by [the finite graph description](notation.md#finite-graphs).
Together they contain $O(n)$ distinct length-$n$ subwords. A
branching component has exponentially many words along a sequence
of lengths, by taking powers of two different equal-length loops
to form arbitrary concatenations. Fix a finite word occurring
inside $E$ but missing from every one of those extremal words.
At a fixed base vertex choose a fixed loop containing it.

Use a [common-length family](notation.md#dimension-facts-used-below)
at that base vertex and append the fixed loop to every member.
The resulting words remain distinct and have a common length.
For the chosen large scale $r$ the logarithms of their continuants
are $r+O(1)$, and the number $N$ still satisfies
$\log N=(2d_E+o(1))r$. The compact union of the concatenation
shift and its finitely many translates omits every extremal word,
since the chosen marker occurs with bounded gaps. It therefore
has maximum $q_E<p_E$. The bound is for this particular family,
with no uniformity in $r$ needed.

For completeness, in a one-sided concatenation the uniform
independent measure gives mass $N^{-m}$ to $m$ specified loops.
Two continuations differing in their next loop have separation
at least a positive constant for the family times the scale of
the common loops. By $Q(uv)\le2Q(u)Q(v)$ that scale is at least
$\exp(-2m(r+O(1)))$. This gives the claimed lower dimension in
both directions, since reversal preserves $Q$. Loop labels can
be grouped on either side of a return time using half-open intervals.
For a simple end take just its orbit and put $q_E=p_E$.

## The central block and strictness

By the strict test in (2),
$$
                   p_{CD}>\max(a,q_C,q_D).
$$
For $L$ this follows from $p_C>a$ and branching. In this case
use the **same** family and base vertex on both sides. Choose
a path with these ends and a site strictly above the right side.
Retain a sufficiently long central word about this site so that
the inequality holds with positive margin for all continuations,
by uniform continuity on the bounded alphabet. Extend into the
two end components and connect within them to the chosen base
vertices. All backward and forward sequences of loops there can
now be used independently. For $L$ the finite middle goes from
the common base vertex back to itself.

Outside a fixed larger central word the heights lie uniformly
below the forced height, since far enough out the local windows
belong to the two loop systems. This follows from the same
uniform continuity and the strict margin above $q_C,q_D$.
Enlarge the fixed part by prescribing initial loops on both
sides beyond all remaining candidate sites. The supremum is
the maximum of finitely many functions of the two free tails,
of the form
$$
                     b+F_U(x)+F_V(y),                        \tag{4a}
$$
where a simple end is fixed. These $x,y$ are the fractions of
the tails beyond the fixed part.

On any varying side the derivatives of two distinct site
functions are different. For example, toward a free right arm,
the farther site sees the same right fraction as the nearer one
with an additional nonempty CF prefix. Its derivative in that
coordinate has strictly smaller absolute value since
$|F_j'(z)|<1$ for $z>0$. The same argument works from the left.
Fixing the other coordinate, a tie can occur at most once for
each pair by strict monotonicity of the difference. There is
at least one freely varying coordinate. Choose a point avoiding
all ties, then small closed loop cylinders about it. Throughout
their product one site gives the maximum with a **uniform strict
margin** over all the other sites. Shift that site to zero.

For $L$ these centered words really occur as high limits.
Concatenate copies of the fixed middle with their first $n$
chosen loops on each side in the correct time order, for
$n\to\infty$, at the common base vertex. Take any infinite
allowed past. Viewed near each fixed middle the paths converge
to the desired bilateral word. Any sequence of sites escaping
all the middles has limits in the loop shift, including at
junctions, because both sides use the same full loop family.
Their heights have limsup at most $q_C$. The limsup on the
entire ray is exactly the strict maximum of the prescribed
word and the word is a two-sided limit there. Dropping the
initial past changes no limsup.

## Dimensions and external inputs

The centered triples contain the images of the chosen products
by coordinatewise fixed CF prefixes. These maps are bi-Lipschitz
on the bounded hulls. Fixing the extra initial loops also preserves
dimension. The product lower bound follows, for example, by
taking products of the loop measures above. This gives
$d_C+d_D-2\epsilon$ for the strict centered set.

If just one arm varies, (4a) is bi-Lipschitz in that arm.
When both vary we use the following two results.

1. [Moreira, Proposition 1, page 7](https://arxiv.org/pdf/1612.05782#page=7)
   gives non-essential affineness for Gauss–Cantor sets of
   complete shifts. The different equal-length words form a
   complete block alphabet with no prefix ambiguity, in either
   reading direction. The corresponding continued-fraction
   Cantor sets are smooth regular Cantor sets. The inverse
   branches are the fractional-linear prefixes, contracting
   on a compact positive interval with disjoint images.
2. [Moreira, Theorem 1, page 1](https://arxiv.org/pdf/1611.00933#page=1)
   gives the dimension of the image of a product of regular
   Cantor sets, one $C^2$ and non essentially affine, for a
   $C^1$ function with both partial derivatives nonzero at a
   point of the product. Apply it before the fixed prefixes,
   with those prefixes included in the function. Both partial
   derivatives of (4a) are nonzero everywhere on the product.

The image thus has Hausdorff dimension at least
$\min(1,d_C+d_D-2\epsilon)$. Letting $\epsilon$ tend to zero
proves the lower bounds. The formulas do not assert that the
supremal exponent is achieved on a single product.
