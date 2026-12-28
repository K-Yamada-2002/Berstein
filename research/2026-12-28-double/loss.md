# Dimension up to the lower endpoint

All multiplicative constants in the two dimension estimates are
uniform for small positive $r$. Use $C$, the 875-vertex component
of [the smaller graph](graph.md). A path $p$ of $n$ edges emits
two words $u,v$ in the $X,Y$ coordinates. Write
$$
          l_w=Q(w)^{-2},\qquad L(p)=l_u.
$$
For the empty word the scale is 1. The usual matrix multiplication
bounds give $l_w/4\le |F_w'|\le l_w$ on $[0,1]$ and
$l_a l_b/4\le l_{ab}\le l_a l_b$. Also $l_{w^{\rm rev}}=l_w$,
and $16^{-|w|}\le l_w\le 2^{1-|w|}$. Counts below use paths with
their vertices.

## Pressure and finite multiplicity

On any such path $l_u\asymp l_v$. In fact $m_i F_u=F_v m_j$
projectively. Extend at the right to an infinite path and
differentiate at its actual future. All $m$ derivatives there
have uniform positive lower and finite upper bounds. The
matrices are finite in number and send those arguments into
$J$, so the denominators are uniformly bounded away from zero.
The same reasoning with a difference quotient gives a uniform
Lipschitz bound on the allowed arguments. By the run bound,
$L(p)$ decreases at least exponentially in the number of edges,
up to constants.

For any specified $u$ there are at most a fixed number of
possible paths, even with variable lengths. For each initial
vertex all corresponding $Y$ values lie in an interval of length
$O(l_u)$, and $l_v\asymp l_u$. Such $v$ are bounded in number
by disjointness of the digit images. More explicitly, truncate
at the first scale below a fixed large multiple of $l_u$.
The stopped cylinders have comparable sizes by the one-digit
lower bound, are disjoint and meet an interval of comparable
length. There can be only boundedly many more digits after
stopping, by exponential decay. Given both words and the initial
vertex the path is unique, since the vertex chooses the stream
and its digit determines the edge. The same bound holds with
$v$ specified. In particular past segments with a specified
reversed word on one side also have bounded multiplicity.
A ball of radius $\rho$ meets only boundedly many paths stopped
when $L$ first reaches $\rho$, by the same argument.

Here are details of the pressure principle used below. It holds
for $C$ and any strongly connected part after finitely many
additional forbidden **edge** words (use windows of the fixed
required length to keep memory). For estimates concerning a
fixed refinement, constants may depend on the refinement.
The scale bounds still hold, and the initial vertex may carry
only a bounded number of additional memory states.
For $s\ge0$ sum $L(p)^s$ over paths of length $n$ from a vertex,
and let $Z_n$ be the maximum sum over vertices. All vertex sums
are comparable to $Z_n$. Indeed take a bounded-length connector
from each vertex to a maximizer at $n-b$, for $b$ a uniform
connector bound, and add arbitrary final edges up to length $n$.
Use $Z_n\le Z_{n-b}Z_b$ and bounded distortion. Consequently
$$
          c_s Z_n Z_m\le Z_{n+m}\le Z_n Z_m,\qquad
          Z_n\asymp\exp(nP(s)).
$$
The last assertion follows by subadditivity and iteration,
$P(s)=\lim n^{-1}\log Z_n$. It is continuous and strictly
decreasing, with slopes in absolute value bounded above and
away from zero in the sense of difference quotients. Use the
two exponential scale bounds for these comparisons.

The unique nonnegative root gives the dimension of the projection.
The upper bound uses level covers. At the root, distribute
probability on the length-$n$ paths from a given vertex in
proportion to $L(p)^s$ and extend arbitrarily. A subsequence
limit gives
$$
                     \mu([p])\asymp L(p)^s                    \tag{3}
$$
for every prefix from that vertex, by the uniform remaining sums
and bounded distortion. The stopping bound gives the Frostman
estimate on projection. Thus for $C$ the root equals $\delta$
by [the identification](attainment.md). We will use (3) at
$\delta$ only on the original $C$, so its constants are fixed.
In particular, conditionally on any past prefix, any specified
possible extension $p$ has probability comparable to $L(p)^\delta$.
If the ending vertex of the past is arbitrary, a bounded connector
to the start of $p$ suffices for a comparable lower bound for a
copy beginning somewhere in the next boundedly many edges.

## A small family of words around $A$

Put $\eta=r^{2\delta}$. A height greater than $A-r$ on a path
of $C$ must be at one of the four edges found in [the maximum
test](gap.md), for sufficiently small $r$. Both tails are within
$r$ of their respective maximal fractions because each is bounded
above by that fraction. For each side of each edge take the
prefix of that extremal tail stopped at scale $K r$ for a large
fixed $K$. These digits are forced. A first disagreement with
common prefix $w$ would separate the fractions by at least
$c l_w$ for an absolute $c>0$ by the disjoint one-digit images
and bounded distortion. Stop the edge path just when all required
digits on the indicated stream have been read on that side.

This gives a bounded list $\mathcal F_r$ of edge words, each
of length $O(\log(1/r))$, with $L(f)\asymp r^2$. Indeed the
one-arm multiplicity bound applies on each side, and both
coordinate scales are comparable. Every path avoiding these
words has all heights at most $A-r$. In the opposite direction
choose **one** path realizing $A$ and take both prefixes stopped
at scale $r/8$ instead. The resulting single edge word $f_*$,
of the same orders of length and scale, forces a height greater
than $A-r/2$ in every continuation. Its visible digits suffice
even with finite preceding tails.

## Loss of at most order $\eta$

On the original infinite path law (3) let $a_n$ be the probability
of avoiding completions of $\mathcal F_r$ inside the first $n$
edges. A union bound conditional just before the final word gives
$$
       a_{n-1}-a_n\le C_0\eta
                 \sum_{f\in\mathcal F_r,\ |f|\le n} a_{n-|f|}.
$$
For a fixed sufficiently large $C_1$, induction gives
$a_n\ge(1-C_1\eta)a_{n-1}$. Use the preceding inequalities to
relate each $a_{n-|f|}$ to $a_{n-1}$, with a factor at most 2
since $\eta\log(1/r)\to0$. Thus the surviving level sums at
$\delta$ are at least a constant times $\exp(-2C_1\eta n)$.
At $s=\delta-C_2\eta$ for large fixed $C_2$ they grow
exponentially by the upper exponential bound on $L$.

In a finite graph this forces a recurrent component with positive
pressure at $s$. Otherwise decomposing a path by its successive
strongly connected components bounds the sum by a polynomial in
$n$ using the component estimates above (for each fixed $r$).
The memory graph for the finite forbidden list represents every
surviving finite word after a bounded initial piece. Hence one
component gives dimension at least $s$. Its infinite paths extend
to the left and have all heights at most $A-r$, so their futures
give points in $E_{100}(A-r)$ after the fixed Smith change of
variable at the start. This proves $d_{100}(A-r)\ge\delta-C_2\eta$.

## Loss of at least order $\eta$

For any past prefix count occurrences of $f_*$ starting at the
next $n=\lceil1/\eta\rceil$ possible positions. The conditional
first moment is bounded above and below by fixed positive
constants, using (3) and the bounded connector argument on
successive blocks of a fixed length. The conditional second
moment is bounded too. Two starts separated by $j\ge |f_*|$
cost at most $C\eta^2$ by conditioning again. For
$0<j<|f_*|$, the second copy, if compatible, specifies its
last $j$ edges beyond the first. This costs at most
$C\eta\theta^j$ jointly for some fixed $\theta<1$. Summing
gives the bound. Cauchy–Schwarz now gives a uniform positive
chance of seeing the word within $n+|f_*|$ edges, after
any prefix.

Consequently avoidance for $k$ edges costs $O(\exp(-c\eta k))$
under (3), by conditioning on consecutive blocks. At
$s=\delta-c'\eta$ for sufficiently small fixed $c'>0$, the
weighted sums on avoiding paths still decay exponentially by
the lower scale bound. Every point of $E_{100}(A-r)$ eventually
has a path in $C$ avoiding $f_*$ or a periodic tail. Indeed
infinitely many occurrences would force limsup at least
$A-r/2$. Countably many discarded prefixes do not affect the
dimension upper bound. This proves the lower-end estimate.
