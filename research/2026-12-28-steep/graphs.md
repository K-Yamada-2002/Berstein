# From exact integer tests to graphs of infinite pairs

Write $s=d(q)$. Call a test **upper** if it bounds dimension
from above, and **lower** if it bounds dimension from below.
The two separate tests per row in [the table](README.md)
always have opposite directions. The target exponent $e$ is
$s_*$ on single words and $D_*$ on paired words.

## 1. Single words and forbidden factors

Use $F_k(x)=1/(k+x)$, $F_{uv}=F_u\circ F_v$ and
$\ell_u=Q_u^{-2}$ with $Q_u$ the continuant. On $[0,1]$,
$$
 \ell_u/4\le |F_u'|\le\ell_u,\quad
 \ell_u\ell_v/4\le\ell_{uv}\le\ell_u\ell_v,\quad
 25^{-|u|}\le\ell_u\le 2^{1-|u|}.
$$
Here the alphabet has size at most four since a digit $\ge5$
is excluded near every $q$. The intervals
$J_3=[5/19,19/24]$, $J_4=[1/5,5/6]$ are invariant under the
respective digits and the first-level images are separated.
For $q\le40/9$ take a small neighborhood below $4.45$.
Any 4 with a neighbor different from 4 gives a height of at least
$$
          4+1/(3+5/6)+1/(4+5/6)>4.45 .
$$
The all-4 word has height $\sqrt{20}>4.45$. Thus three digits
suffice for upper tests here. Use four at $9/2$, including
both centers 3 and 4 in the paired test. Lower tests use only
three digits throughout. Digits at most 2 give height below 4.

The graph of a word reads digits starting with the empty word,
forbidding finitely many factors. One can keep the longest suffix
which is a proper prefix of a ban, or keep the set of all
nonempty remainders of unfinished bans. In the former case
all shorter active prefixes are suffixes of the longest. In
the latter case start a new possible ban at every letter.
Completion of any ban kills the transition.

* In the upper test, each ban has a site with minimum height
  over its two exterior $J_k$ tails strictly above $q$. For all
  sufficiently small $r$ the bans cannot occur in $X_{q+r}$,
  in either reading direction by reversal of height.
* In the lower test, for each legal nine-digit window centered
  on 3, the maximum height at that center for all exterior
  $J_3$ tails is strictly below $q$. This can be checked on
  all $3^8$ choices of the other letters. Equivalently, one
  may grow the two sides up to radius four, stopping early
  if the upper bound is already strict and banning any
  undecided leaf. In generating bans one may also prune
  words containing an existing ban and ban both orientations.
  Remove from paths any vertex from which one cannot get to
  a state with a self-loop labeled 2. This leaves a fixed
  finite exit from each retained vertex.

For single words we take reachable vertices, then delete sinks
recursively. Every surviving path reads a legal word. Any
bilateral concatenation of loops at a common reachable vertex
is legal in every finite window, so it obeys the lower test's
strict bound when that test is used.

## 2. The paired state and its geometry

For upper tests start with empty entrances and each allowed
center $a_0\ge3$. For lower tests take $a_0=3$ and the prescribed
outward entrances of eight digits on either side. Read those
digits in the respective single graphs. For prefixes $u,v$
including the entrances, store their two machine states and
the equation
$$
              a_0+F_u(x)+F_v(y)=q,\qquad (x,y)\in J_k^2.
$$
Multiplication by the denominator $n$ of $q$ and the bottom
rows' linear factors gives a bilinear form with determinant
of absolute value $n^2$. Substituting a digit in one argument
multiplies a matrix on one side by a unimodular matrix, up to
transpose and sign. We identify overall signs. Equivalently
store $y=(a x+b)/(c x+d)$. Neither partial derivative of the
bilinear form vanishes at a zero, by the determinant.
There is a zero on the square exactly when the four corner
values straddle zero inclusively, by bilinear interpolation
and continuity.

At each resulting state choose one side deterministically and
try **all** allowed digits on that side. Keep a child exactly
when it still has a zero. Omit the whole graph if its entrance
has no zero. The first implementation takes the left side
when $|c+2d|<2n$ in the fractional-linear convention. The
second chooses the larger absolute partial derivative at
$(1/2,1/2)$, left in ties. Either rule suffices **because**
the queue of every reachable state is exhausted in each replay.
A state budget failure would be inconclusive.

At any surviving zero the ratio of absolute partial derivatives
equals $|F_u'(x)|/|F_v'(y)|$. Compactness and the finite list
of forms now give $\ell_u\asymp\ell_v$ at every reached
vertex, even before trimming sinks. Thus both sides grow to
infinite length on every infinite path. The nested closed
rectangles shrink to a pair with the prescribed exact sum.
Also on each segment of a path, the two *added* scales
are comparable by division using the product bounds.
This includes closed walks starting inside the graph.
Deterministic side choice and digit transitions imply that
a pair of emitted words from a fixed state determines the
path. In the upper test every actual exact pair passes
the successive tests.

In the lower test the [entrance calculation](verification.json)
bounds all sites within four digits of the mark, except
the mark itself, using arbitrary outer $J_3$ tails.
Every farther site on a legal continuing arm has its full
nine-digit window in that arm. These statements remain
true when **independently** taking any two finite paths
in the respective single graphs after the entrance, then
their exits and 2s forever. The fixed entrance remains
unchanged in that operation. The finite list of strict bounds
gives one common margin. Truncate after sufficiently many
additional 2s and allow arbitrary four-letter exteriors.
At the last 2s the height stays below 4, and at all earlier
sites up to the start of the 2s the change is uniformly
exponentially small in the padding length. Hence we still
have a common bound $c<q$ off the center in the finite word.


## 3. The weighted tests

Delete sinks recursively, keeping every edge between surviving
states. For the single graph or each separate side of a paired
path start at $p=1/2$ after the entrance. On reading $a$ replace
$p$ by $p'=1/(a+p)$. The product of $(p')^2$ over a word
$w$ from any starting $p\in[0,1]$ equals $|F_{w^{\rm rev}}'(p)|$,
hence is comparable to $\ell_w$.

Keep finite histories with most recent digit first. In
[check.py](check.py) keep up to and including the first digit
at which the reversed continuant reaches the row's threshold.
The history applied to $J_k$ encloses the actual ratio by invariance.
Use weights $(p')^{2e}$ for a single graph, $(p')^e$ on **both**
sides of a paired graph. In [independent.py](independent.py)
keep a history on the first side alone, with exterior $[0,1]$,
dropping oldest digits whenever the resulting cylinder width
is at most $1/450$ ($1/1350$ for $33/8$). Use $(p')^{2e}$ on
the first side and 1 on the other. In either case the true
product on any segment is comparable to $\ell_w^e$ for its
first word $w$, by Section 2 in the paired case.

Enrich reachable states by these histories. For each transition
take a directed bound on its weight over the history interval,
then round outwards. The integer tests for $g/L$ bracketing $z^{a/b}$
between $g/L$ and $(g+1)/L$ compare
$g^b,\ L^b z^a,\ (g+1)^b$ after clearing denominators. Here
$L=10^{11}$ or $2^{32}$. Floating point only proposes a cut.
For the resulting nonnegative weighted adjacency matrix $A$,
summing parallel edges, exhibit a positive vector $v$ with
$$
           Av<v\quad\text{(upper)},\qquad
           Av>v\quad\text{(lower)}
$$
componentwise. Either inequality persists for the unrounded
extremal weights at a slightly **smaller** exponent $e'$ in
the upper case or a slightly **larger** one in the lower case,
by finiteness and continuity. No new integer rounding at $e'$
is required. An empty graph in an upper test means no surviving
paths, so needs no vector.

## 4. Upper consequences

On any prefix-free collection of paths from the initial vertex
the sum of products of the upper weights at $e'$ is bounded by
$\max v/\min v$, by multiplying each weight by the child/parent
ratio of $v$ and iterating. The single graph at a fixed length
therefore covers the projection of $X_q$ at bounded total
$e'$-cost, so $s\le e'<s_*$. In the paired case we obtain
a stronger assertion for $e'=D'<D_*$ (choose one exponent
for all centers).

Every marked pair of an actual sequence in $X_{q+r}$ with
$|h_0-q|\le r$ is covered by $O(r^{-D'})$ squares of
side $O(r)$ **in total**. To see this first follow the two
actual arms in the untrimmed graph. The upper bans always
hold for small $r$. At a reached state, any choice of next
digit failing the corner test has absolute bilinear residual
bounded away from zero on that digit rectangle in $J_k^2$.
Take the minimum over the finite list of such failed choices.
Undoing the multiplication by the two bottom rows and $n$
shows that the actual error in height is then at least
$$
         c/(Q_u Q_v)\asymp\ell_u ,
$$
since a bottom row on $[0,1]$ is between $Q$ and $2Q$.
An impossible root excludes a fixed neighborhood. Thus the
path continues until the first scale $\ell_u\le C r$ for a
large constant $C$, and there $\ell_u,\ell_v\asymp r$.
Such stopping is finite by the segment estimates.

Any part lost to recursive sink deletion is a final segment
of bounded length, since the deleted states carry no cycle.
The remaining prefix is a live path of scales comparable to
$r$. If the whole graph was deleted this is impossible for
small $r$. Otherwise the live prefixes in this fixed band
are a union of boundedly many prefix-free sets. Indeed the
two emitted scales on any subpath are comparable and their
product decays exponentially in the number of edges.
Apply the vector inequality to get $O(r^{-D'})$ prefixes.
Their rectangles already give the cover. In particular
$\delta\le D'<D_*$.

## 5. Lower consequences

The lower weighted matrix at $e'$ has spectral radius above
one since $Av\ge(1+\epsilon)v$. Some reachable strongly
connected component has that property. At a fixed vertex in
it the sum of products of lower weights on returns of length
$m$ grows exponentially along multiples of the period.
Attach one fixed initial path to that vertex. Thus the current
ratios on arrival are compatible with its histories and each
return product is at most a constant times $\ell_w^{e'}$.
Here $w$ excludes the fixed path, and the constant is independent
of the length of the return. For paired words select a common
pair of output lengths, losing at most a factor $m+1$. Both
lengths tend to infinity by the segment estimates.

On the single graph all these returns have distinct digit
words. In the paired case, **each projection** has distinct
words. Indeed attach a common infinite path after a return.
Equality of first outputs gives equality of full first
coordinates, hence equality of second coordinates by the
exact sum. The irrational second expansion is unique, the
second lengths agree, and determinism gives the same return.
The other projection works in the same way.

Choose $m$ large enough that $\sum_w(\ell_w/4)^{e'}>1$.
The finite maps $F_w$ have separated images of $J_k$, with
a common word length and minimum derivative $\ge\ell_w/4$.
Use independent symbols with probabilities proportional to
$(\ell_w/4)^{e'}$. Cylinder masses are bounded by a constant
times the $e'$ power of their lengths. Indeed the normalization
only decreases products and the minimum derivatives multiply.
Stopping at an interval scale gives a ball bound by separation
and the fixed minimum child ratio. This proves dimension at
least $e'$ also after a fixed entrance.

Single returns can be extended bilaterally using the same
loops and so give $s\ge e'>s_*$. Paired returns can be freely
concatenated with a common code, giving the exact sum.
To stop after **independent** finite codes, each single
vertex has returned to its original state. Use a fixed exit
to 2 on each side as in Section 2. Thus these are
[finite paired families with exits](../2026-12-28-rational-growth/families.md)
and $\delta\ge\delta_2\ge e'>D_*$. Their exact infinite
members satisfy the noncentral bounds by passage to the limit.
