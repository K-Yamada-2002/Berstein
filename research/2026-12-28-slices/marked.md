# Choosing two tails at one scale

We use the [notation of the statements](README.md) and put
$F_k(x)=1/(k+x)$, with compositions $F_w$ in reading order. Take
$Q_u$ to be the continuant of $u$, $\ell_u=Q_u^{-2}$, starting with
$Q_\varnothing=1$. Then
$$
 \ell_u/4\le |F_u'(x)|\le\ell_u\quad(0\le x\le1),\qquad
 \ell_{uv}\le\ell_u\ell_v,\qquad \ell_u\le2^{1-|u|}.
$$
The first follows from the bottom row $(Q_{u^-},Q_u)$ where the
last letter is dropped. For the empty word the ratio of the two
entries is zero. The second follows by positivity and the third
by the two-step recurrence. Lengths after appending a digit are
at least $1/25$ times the old scale on our alphabet. An arm stops
at the first prefix with $\ell\le r$, thus $r/25<\ell\le r$
for $r<1$. All digits are at most 4. Every height of $M$ in our
range has a centered representation by compactness and shift.

## Uniform finite background choices

It suffices to prove the statements for $0<\epsilon<1/25$.
We use the continuity of $d$ and the equality of Hausdorff and
upper box dimensions of the projection of $X_t$. See
[Moreira, Theorem 1(i)](https://arxiv.org/pdf/1612.05782#page=3),
[the definition of the projected set and Lemma 2](https://arxiv.org/pdf/1612.05782#page=9)
and [the dimension identification](https://arxiv.org/pdf/1612.05782#page=14).
In that paper the quantity here is **capital** $D(t)$. Equivalently,
for identification with the Lagrange sublevel in that theorem,
$X_t$ projects into the sublevel, while a one-sided word with limsup
at most $t$ eventually follows each finite outer graph of slightly
larger threshold. In a finite graph it eventually stays in a component,
and adding a finite prefix does not change dimension. The upper
dimensions of these approximations decrease to $d(t)$ by the
[continuant argument](../2026-12-28-components/support.md#1-dimension-facts).

Cover $J$ by finitely many open intervals $(a,b)$ with closure
inside $I$. For each choose $v<a$ in $I$ with
$d(b)-d(v)<\epsilon/8$. We may work on a compact subset of each
$(a,b)$ still covering $J$, so that all heights at a bounded multiple
of a sufficiently small scale about the ones under study also lie
in $(a,b)$. Constants below may depend on these fixed choices.
By the [component theorem](../2026-12-28-components/support.md#2-principal-heights)
there is a finite strongly connected graph with the all-2 vertex
and self-loop, defining a shift contained in $X_{a-\delta}$ for
some $\delta>0$, with projection dimension at least $d(v)>11/20$.
Indeed use a sufficiently close outer approximation at $v$ and
its principal component.

Let $D=d(v)-\epsilon/8>1/2$. Use a finite collection of distinct
words $w$ on equal even length loops from the all-2 vertex to
itself such that
$$
                   Z=\sum_w m_w^D>1,\qquad
              m_w=\min_{x\in[0,1]}|F_w'(x)|.
$$
These loops exist by the
[loop count](../2026-12-28-conjugates/rates.md#1-counting-words-by-continuant),
since $m_w\ge\ell_w/4$. One can also start with all paths of
a given length. If the sum of their distinct words' $\ell_w^D$
were below 1 at any length, submultiplicativity and cylinder covers
would contradict the dimension bound. At an intermediate exponent
$D'>D$ this same argument and $\ell_w\le2^{1-|w|}$ give exponential
growth at $D$. Join the ends of one chosen path per word to the
base with a common bounded length on each side, using the self-loop
to adjust length. Use appended digits for path labels, a shift
of the centered reading. Distinct words remain distinct and
the extra cost in $m_w$ is bounded below by a fixed factor by
the chain rule. Take long lengths. We may include the all-2
loop. Give the words probabilities $m_w^D/Z$. Denote the attractor
by $\mathcal C$ and the Bernoulli probability on it by $\mu$.

An infinite sequence of these words preceded by constant 2s is
legal, also in the reflected direction with the whole sequence
reflected. Thus we can put any independent such **outward** tail
on either side after sufficiently many 2s. More precisely, with
a fixed long pad of 2s, every new site in the free tail has height
below $a-\delta/2$ by uniform contraction from the pad. Sites
in the pad have height below 4. Any marker between the pads with
maximum above $a$ and obeying these bounds gives a height in $S$.
Truncate both tails at loop boundaries and return to constant 2s.
On these truncated tails the same bounds hold even at the outer
joins, by the loop property. Heights in the fixed middle converge
uniformly as the tails grow. Apply the characterization by finite
words padded by 2s in the
[component proof](../2026-12-28-components/refinement.md#results).

## The cuts used here

Separate the ternary words of height below $4.49$ from the
four-digit calculation at or above $4.49$. Below the threshold
the only extra word is the constant 4 word, a single height
which can be included in the exceptional set. Indeed a mixed
transition to 4 forces height at least $310/69>4.49$. We recall
the strict interpolation tests in [checks.md](checks.md).
A cut at an arm prefix uses two continuations in its tree with
different next digits and one of a fixed list of words followed
by a pad of 2s. With **every** exterior in the appropriate
alphabet the inserted fraction is strictly between the two
witness fractions, at a distance at least $\tau>0$ from both.
The positions within the insertion have a uniform upper bound
strictly below $4.082$ or $4.49$ in the respective cases.
The previous digit may be needed for this bound.
In the lower range take $v<4.49$, and make the outer graph
close enough that its principal component is ternary. The free
tails and the old parts then only use three digits. Longer pads
preserve the comparisons. Throughout, a cut means that the node
admits this test, whether or not the particular path visiting
the node is one of the witnesses.

We use two uniform counts for each arm, conditional on any stopped
prefix of scale $r$ and within **any** subset of the possible
representations. For extension to the first stop at $r/B$, $B>25$,
the numbers of distinct stopped prefixes satisfy
$$
        N_{\rm all}\le C_0 B^{.72},\qquad
        N_{\rm no\ cut}\le C_0 B^{.16}.
$$
The second count is for paths visiting no cut node from the old
stop inclusive up to the new stop exclusive. In the proofs linked
in [checks.md](checks.md) the first bound uses fixed forbidden
words and a contracting sum of relative scales to power $.72$.
The second advances to the ends of forced extensions at a
cut-free split, whose relative $.16$ powers sum to at most 1.
Keep just paths not meeting a cut before stopping. If a further
split is examined inside a forced extension it need only be
examined when the stopping rule has not yet fired. If it has fired,
count the stopped prefix once. The details for this qualification
are given in the checks. The constants do not depend on $B$ or
the old prefix. No independence of actual left and right arms
is used in these counts.

## Successful blocks

Fix $B$, to be chosen large but then held fixed.
At scale $r$ group centered representations by center digit and
the two stopping prefixes. Form an arm tree in each direction
using all the continuations in that group. A representation is
successful if its paths in **both** trees meet cut nodes before
the next stop. There are at most
$2C_0^2 B^{.88}$ child prefix pairs from unsuccessful paths, and
at most $C_0^2 B^{1.44}$ from all paths. One child may of course
also be reached from another representation of the same height.
For these statements we keep all the prefix pairs.

Take a successful representation, its central value $t$,
and one cut on each arm, say after prefixes $U,V$.
Then $r/B<\ell_U,\ell_V\le r$ and the central values of **all**
witnesses in the group are in $[t-2r,t+2r]$. Insert both bridges,
pads and arbitrary free tails as above. The central value stays
within $2r$ of $t$. At a position $j$ on the right, $1\le j\le |V|$,
compare with the right witness giving the larger height there
when the inward tail is fixed. If $V=A_j D_j$ with $|A_j|=j$,
the gain downwards is at least
$$
    \tau\ell_{D_j}/4\ \ge\ \tau r/(4B\ell_{A_j}).
$$
This uses the gap to the two witnesses at the cut, not any
admissibility of mixed tails in the original group. The inward
tail of that witness differs in its left arm only beyond the
common left stopping prefix, so its contribution changes by at
most $r$. Its old height at this site was at most $t+2r$.
Thus the new height is at most
$$
                 t+3r-\tau r/(4B\ell_{A_j}).
$$
The same holds to the left. Choose a fixed $j_0$ so that this
is below $t-4r$ whenever $|j|>j_0$. The inserted and free sites
are below $t-4r$ for sufficiently small $r$, by their strict
uniform bounds. Consequently the new maximum is within
$[t-2r,t+3r]$, and is attained among the $2j_0+1$ positions
about the old center. Take $r$ small enough that all these positions
are within the two prefixes and center.

## Making one site strictly maximal

Let $x,y$ be the two variable tails after the prescribed bridges
and pads. At each of the remaining sites the height is a fixed
digit plus $f_j(x)+g_j(y)$, with $f_j,g_j$ continued-fraction
prefix maps. The absolute values of their derivatives on $[0,1]$
are between $c r$ and $C r$, with fixed positive constants.
Indeed we added fixed bounded lengths to $U,V$ and shifted the
origin by at most $j_0$. The second derivatives are $O(r)$ by
the same bottom row formula.

For $j<k$ the left tail at $k$ consists of $k-j$ extra digits
applied to the left tail at $j$. At its actual arguments each
extra digit has derivative of absolute value at most $25/36$
since all tails of our alphabet lie in $[1/5,5/6]$. This also
holds on the intervening real interval of variable tails within
that hull. Thus for fixed $y$ two different candidate heights,
as functions of $x$, have difference with derivative bounded away
from zero by $c' r$. Fix $y$ in $\mathcal C$ and take more distinct points
of $\mathcal C$ for $x$ than the number of pairs of sites. For a sufficiently
small common $\xi>0$ each pair can have absolute difference below
$\xi r$ at most at one of the points, by their minimum separation.
At another point all heights differ pairwise by at least $\xi r$.
By the upper derivative bounds we can fix a bounded number of
extra blocks on both sides and have the same unique maximum on the
entire product of these cylinders, separated from all other heights
by at least $\min(1,\xi/2)r$. This includes the more distant sites
by the preceding paragraph. In particular there was **no hypothesis
of uniqueness** at the original representation.

Recenter on this winning site. On the remaining independent
copies of $\mathcal C$ the maximum takes the form
$$
                        d_0+f(x)+g(y).
$$
Its image lies in $S$ within $3r$ of $t$ with all these
representations in the strict fibers. After rescaling output by
$1/r$, first derivatives remain bounded above and away from zero
in absolute value and second derivatives are bounded. This also
holds when rescaling to a containing interval of length a fixed
multiple of $r$. The tail-to-arm map $(x,y)\mapsto(f(x),g(y))$
is bi-Lipschitz for this fixed pair of prefixes. The constants
for this last assertion may depend on $r$.

## Upper dimensions, including variable ceilings

For $t$ on the chosen compact part of $(a,b)$, look at all
arm pairs with $t-r\le h_0\le H\le t+r$. Each arm belongs to
the projected set for $X_b$ at small $r$, by reversal if needed.
Cover its square by $O(r^{-2d(b)-\epsilon/8})$ grid boxes of
side $r$ using the box dimension. For each of four choices of
central digit, one box can be relevant for $t$ only on an interval
of length at most $4r$. Thus at dyadic $r$ the number of
height grid intervals of length $r$ with more than
$r^{-(2d(a)-1+\epsilon)}$ relevant boxes (taking the union over
$t$ in the interval) is at most
$$
          O(r^{-1+\epsilon-\epsilon/8-2(d(b)-d(a))})
                     =O(r^{-1+5\epsilon/8}).
$$
Cover the limsup of these intervals over dyadic scales to obtain
Hausdorff dimension at most $1-5\epsilon/8$. At other points the
claimed upper exponent follows for dyadic scales and hence for
all scales by rounding up, using monotonicity of the set with $r$.
This calculation does not require a successful interpolation.
