# Guaranteed finite automata for rational sums of regular CF Cantor sets

2026-12-25 JST. An elementary algebraic principle underlying the
separate exact rational-fiber calculations. We make no claim of
literature priority. It is not a proof of any new spectral interval.

Let $D\ge1$ be an integer and $J=[j_0,j_1]\subset(0,1)$ a compact
interval invariant under the fractional continued-fraction maps
$f_k(x)=1/(k+x)$, $k=1,\dots,D$, containing all infinite tails in this
alphabet. Such a $J$ always exists (e.g. $[1/(D+1),(D+1)/(D+2)]$).
Let $K_1,K_2$ be the values of infinite words from two finite-state
**safety languages**: deterministic finite directed digit graphs
with marked initial states, where a word is allowed if every
successive edge is allowed. This includes avoidance of any finite
forbidden-word list, and imposing any prescribed finite entrance
stem. We do not require the two languages to coincide.

For rational $s=p/n$ in lowest terms ($n>0$), put
$$G_s=\{(x,y)\in K_1\times K_2:x+y=s\}.$$

**Theorem.**

1. There is an exact, effectively finite, asynchronous digit graph
whose infinite paths correspond bijectively to the pairs in $G_s$.
Its state count is bounded by a polynomial in $n$ (degree at most
four, constants depending only on $D$) times the product of the two
language-state counts.
2. Rational membership $s\in K_1+K_2$ is decidable by testing for
a reachable directed cycle. If the fiber is nonempty it contains
a pair of quadratic irrationals, and such pairs are dense in $G_s$.
3. The fiber is either countable or has strictly positive Hausdorff
dimension. Which case occurs is decidable from the internal branching
of recurrent strongly connected components. In the countable case
every pair consists of eventual periodic continued fractions.
4. If the fiber is nonempty there is an explicitly computable
rational constant $C$ such that
$$
 \mathrm{dist}_\infty((x,y),G_s)\le C|x+y-s|
 \quad (x\in K_1,\ y\in K_2).
$$
If it is empty, then either the arm product is empty or an explicit
positive rational lower bound on $|x+y-s|$ can be computed.

Parts 1–3 rely on the balanced policy below, not on a successful
finite enumeration. Part 4 extends the quantitative 4.3 proximity
argument to all rational levels and all safety languages.

## 1. Remaining equation and exactly balanced policy

For a word $u$, let $F_u$ be its fractional CF map with integral
unimodular matrix and nonnegative bottom row $(c_u,d_u)$.
At the empty prefix $(c,d)=(0,1)$; appending $k$ changes the bottom
row to $(d,c+kd)$. Thus $0\le c_u/d_u\le1$, and each additional
digit multiplies $d_u$ by a factor in $[1,D+1]$.

At the two read prefixes $u,v$ retain the integral bilinear
polynomial, up to a common sign,
$$
 P(X,Y)=n(c_uX+d_u)(c_vY+d_v)(F_u(X)+F_v(Y)-s).
$$
Initially $P=nX+nY-p$. Write $P=A XY+B X+C Y+E$.
The left digit-$k$ update, multiplying the substituted residual by
its positive denominator, is
$$ (A,B,C,E)\mapsto(C,E,A+kC,B+kE), $$
and the right update is
$$ (A,B,C,E)\mapsto(B,A+kB,E,C+kE). $$
Store this four-integer tuple with fixed sign convention and the two
current language states. Its determinant $AE-BC$ has absolute value
$n^2$. A candidate edge is allowed precisely if its newly read
digit edge is language-legal and its new polynomial has a zero in
$J^2$. This is the exact four-corner test (bilinear extrema occur
at corners).

**Read policy.** At every accepted state find a rational zero
$(X_*,Y_*)$ on the boundary of $J^2$ as follows. If a corner is
zero use it; otherwise if the corner signs straddle zero, walk
the four perimeter edges until adjacent endpoints have opposite
signs. On that edge the polynomial is linear, so its zero is
rational by interpolation. Always use a fixed order to make this
choice deterministic. Read left if
$$ |\partial_Y P(X_*,Y_*)|<n $$
and right otherwise.

Write $D_u=c_uX_*+d_u$, $D_v=c_vY_*+d_v$ at this zero.
Differentiating the polynomial identity there and using the
unimodular derivatives gives
$$
 |\partial_X P|=nD_v/D_u,\qquad
 |\partial_Y P|=nD_u/D_v.
$$
Therefore if $d_u/d_v\ge2$, then $D_u/D_v>1$ (since $j_1<1$)
and the policy reads right. If $d_u/d_v\le1/2$, it reads left.
When the ratio lies between $1/2$ and $2$, either choice is safe:
the chosen denominator increases by at most $D+1$.
Starting from ratio 1, this proves inductively
$$
 \frac1{2(D+1)}\le d_u/d_v\le 2(D+1)
$$
for every reached prefix pair. The policy depends on the retained
finite state, not the unbounded read-prefix integers.

Now put $H=4(D+1)$. At every feasible zero
$1/H\le D_u/D_v\le H$, hence both absolute partial derivatives
are at most $nH$. In the mixed derivative, the residual term
vanishes at the zero:
$$
 |A|=|\partial_{XY}P|\le
 n(c_u/D_v+c_v/D_u)\le2nH.
$$
Consequently $|B|,|C|\le3nH$ because $X_*,Y_*\le1$.
Expanding $P$ at the zero gives
$E=A X_*Y_*-\partial_XP\,X_*-\partial_YP\,Y_*$,
so $|E|\le4nH$. These uniform integral bounds give at most
$$
 (4nH+1)(6nH+1)^2(8nH+1)
$$
polynomial tuples, times the product of the language-state counts.
This proves finiteness in advance, even though the bound is coarse.

Every actual pair with exact sum follows its selected next digit
through a legal edge, so gives a unique infinite path. Conversely
on any infinite path the balanced ratio bound forces both
denominators to grow to infinity (each two further digits on an
arm strictly increase the denominator by a fixed factor).
At each prefix there is an exact zero in $J^2$. The nested physical
CF cylinders shrink to their two unique infinite-tail values, whose
sum is $s$ by continuity and whose digit words are language-legal.
There is no ambiguity of positive infinite CF representations.

## 2. Rational membership, dense quadratic witnesses and dichotomy

An infinite path in a finite directed graph exists exactly when a
cycle is reachable from the root. Repeating that cycle gives an
infinite path. The cycle necessarily consumes at least one digit
in each arm: otherwise repeating it violates the denominator-ratio
bound. Thus both CF expansions are eventually periodic, and
Lagrange's classical theorem shows both are quadratic irrationals.
After every prefix of an infinite path there is a reachable cycle,
so such pairs are dense.

For the dichotomy, remove vertices that cannot reach a cycle.
If every recurrent strongly connected component has at most one
outgoing **internal edge** per vertex (count parallel edges with
different digit labels separately), every infinite path is eventually
periodic: the condensation DAG is finite, and the component in which
a path ultimately stays is a directed cycle. The set of paths is
countable, hence the same holds for the fiber.

Otherwise take a reachable internal-branching vertex. Its two distinct
outgoing edges use the same selected arm and different digits.
Choose two return paths beginning with those edges and returning
to the vertex within its component. Any infinite concatenation of
those two return paths is legal; the first divergence uses different
digits on the same arm. Images $f_k(J)$ of distinct digits are separated
by a positive gap, since $j_1<1+j_0$. Along a common prefix of at
most $mL$ edges, with $L$ the larger return length, each composed CF
map has absolute derivative at least $(D+1)^{-2mL}$ on $J$.
After a fixed entrance prefix, this gives separation at least
$g(D+1)^{-2mL}$ for points whose first different return choice is
at position $m+1$, with a fixed $g>0$.
If separation is on the right coordinate, it is equal in the
left coordinate because $y=s-x$. The Bernoulli measure on the two
return choices gives positive Hausdorff dimension by this geometric
separation: a sufficiently small ball of radius proportional to
$(D+1)^{-2mL}$ can meet at most one depth-$m$ cylinder and has
mass at most $2^{-m}$. Thus either projection, and the joint fiber,
has strictly positive Hausdorff dimension in the branching case.
This is an exact finite-graph criterion, not a dimension formula.

## 3. Uniform proximity and empty-fiber margin

If the root polynomial fails the four-corner test, its smallest
absolute corner value divided by $n$ immediately gives a positive
lower bound on $|x+y-s|$. Otherwise construct the entire reachable
finite graph, including all dead (non-infinite) states.
At every state record the exact positive residual margin $m$
for each language-legal candidate digit failing the equality
corner test.

For an actual approximate pair, read its digits with the same
policy until the first failed equation edge, if there is one.
It never fails a language edge. If it never fails an equality
edge, the same nested-cylinder argument makes it exact.
The failed child's polynomial gives
$$ m\le n|x+y-s|(1+j_1)^2 d_ud_v. $$
The dead states form a DAG. Over each dead path followed by a failed
equation edge, maximize the product of the factors $k+1$
(one per edge, including failure) divided by its final margin $m$.
These numbers can be found by exact reverse-DAG dynamic programming.
If the root is dead use $R$ for that maximum starting at the root.
Every actual path from the root must fail, so if $R>0$ the residual
is at least $1/[n(1+j_1)^2R]$; if $R=0$ the arm product is empty.

If the root is live, let $R$ be the maximum such product divided by
margin over paths starting at any live state, whose later feasible
states, if any, are entirely dead. Direct failures are included.
For a failed actual path, its last live prefix has denominator
product at least $1/[n|x+y-s|(1+j_1)^2 R]$.
Since its state is live, it admits an exact infinite extension.
At that last live prefix the two physical cylinder diameters are
at most $2(D+1)|J|/(d_ud_v)$, directly by the balanced ratio bound.
This gives a rational proximity constant
$$
 C=2(D+1)|J|n(1+j_1)^2 R.
$$
If $R=0$ every actual pair is exact, so take $C=0$.
For the numerical audit below we use the sharper finite graph constant
$K=\max(n,|A|+|B|,|A|+|C|)/n$ over live states; differentiating
at a zero and using the determinant relation gives cylinder diameters
at most $2K|J|/(d_ud_v)$, replacing $2(D+1)$ above by $2K$.
Both formulas are rigorous; in the examples $K=4$.

## 4. Replay at 4.3

finite_fiber.py implements the proof's boundary-zero policy with
$D=3,J=[5/19,19/24]$ for an identical forbidden list on each arm.
It is independent of the prior mid-point reading policies.
With the 137 necessary bans of the independent 4.3 fiber study:
6,514 states, 4,943 live, coefficient maxima (13,30,30,24),
dead rank 20, $R=73383542784/1673$, and
proximity constant $189238235627520/31787$.
Without any bans: 279 states, 275 live, dead rank 1,
proximity constant $445609/18$.

```sh
python3 finite_fiber.py 13/10 ../2026-12-25-fiber-430/necessary.bans | diff -u 430-necessary.json -
: > /tmp/empty-fiber-bans
python3 finite_fiber.py 13/10 /tmp/empty-fiber-bans | diff -u 430-free.json -
```

The script uses a resource-limit exception only for practical
diagnostics; abstract finiteness follows from Section 1.
The theorem concerns rational **sums** of regular CF Cantor sets.
To apply it to spectral heights, a separate exact guard is still
required for all noncentral positions.

The separate alternate.py represents the relation by a unimodular-scaled
Möbius matrix (rather than the bilinear update), uses literal suffix
strings, and chooses the boundary zero starting at the opposite
corner. It independently agrees on both graphs and proximity constants,
then computes SCCs and gives explicit periodic witness arms.
For 4.3 with the necessary bans it finds 94 live SCCs, one recurrent
SCC, and 1,071 internal-branching vertices. The witness period/stem
strings in the receipt satisfy the *outer* equality and language
conditions, not necessarily the global Perron guard.
Two exact controls exercise the empty and countable alternatives:
allowing only digit 2, the target 13/10 is separated by at least
2744/175655; forbidding 12,22,3 leaves only all-1 and 2-followed-by-all-1
tails, and their rational sum 1 has countable (in fact two-point)
fiber with no internal branching.

```sh
python3 alternate.py 13/10 ../2026-12-25-fiber-430/necessary.bans | diff -u 430-necessary-alt.json -
python3 alternate.py 13/10 /tmp/empty-fiber-bans | diff -u 430-free-alt.json -
python3 finite_fiber.py 13/10 only2.bans | diff -u only2.json -
python3 alternate.py 13/10 only2.bans | diff -u only2-alt.json -
python3 finite_fiber.py 1 countable.bans | diff -u countable.json -
python3 alternate.py 1 countable.bans | diff -u countable-alt.json -
```
