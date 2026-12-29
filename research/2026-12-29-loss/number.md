# The number of forbidden words with no length restriction

Keep $q,X,s,\delta$ from [the digit count](clock.md).
Write $P=2s-\delta$ and $\alpha=P/\delta$.
For shifts over the ternary alphabet the following infima have
the same order as $M\to\infty$.
$$
 \begin{aligned}
 \inf_{Y\subseteq X} (s-d(Y)) &\asymp M^{-\alpha},\\
 \inf_{Y\supseteq X} (d(Y)-s) &\asymp M^{-\alpha}.
 \end{aligned}                                                  \tag{5}
$$
Here $Y$ is nonempty and specified by at most $M$ forbidden
digit strings of **arbitrary** lengths. Each orientation
counts separately. The estimates hold also if reversal symmetry
is required. The achievable inner bound can require
$\sup H(Y)<q$, writing this for the supremum over the shift.

## Matching constructions

For $r>0$ small, use the same balanced reading at a 3 but stop
when both scales are at most $r$. At the stop they are comparable
to $r$ and at least $r/16$, since it is the larger arm scale
that is decreased. The following prescription is an existence
argument using the language of $X$.

* At each prefix pair reached, if its marked string never occurs
  in $X$, forbid it and stop on that branch.
* Otherwise, if the upper endpoint with arbitrary $J$ exteriors
  is below $q$, accept that branch.
* In all remaining cases continue unless the scale stop has been
  reached. There forbid the string for the inner model, and allow
  it for the outer model.

Both models may additionally impose the reflected list. The
inner model contains $X_{q-2r}$, since the uncertainty at the
terminal scale is less than $2r$ and every window from that
sublevel occurs in $X$. It has maximum strictly below $q$ by
finiteness of the accepted tests. The outer model contains $X$
and lies in $X_{q+2r}$ by the same uncertainty and the occurrence
test. This proves both height comparisons including the reflected
lists, since the sublevels are reflection invariant.

At a node with larger arm scale in $(u/2,u]$, both scales are
comparable to $u$. If the node branches, its two fractions from
$X$ lie $O(u)$ from $\Gamma$ by the upper-endpoint condition and
proximity. For large $u$ there are only boundedly many possible
nodes. For small $u$ the regularity of $\Gamma$ gives a cover
by $O(u^{-\delta})$ balls of radius $u$. Each enlarged ball
allows only boundedly many prefixes on either arm with the
specified scale. Indeed truncate at first crossing $u$, use
cylinder separation, and then boundedly many further digits.
Thus summing the dyadic counts to $r$ gives $O(r^{-\delta})$
branching nodes and also leaves, with lengths $O(\log(1/r))$.
Here a branching node is any pair at which the rule still
tries the next digit.

The dimension comparisons
$$
             d(q+2r)-s,\quad s-d(q-2r)\ll r^P
$$
follow from the established upper increments at
[4.1](../../theory/verified/sharp-pressure-410.md) and
[4.3](../2026-12-28-rational-variation/increments.md).
Taking $r=(C/M)^{1/\delta}$ with a sufficiently large constant
proves the achievable bounds in (5).

## The geometric version of the conflicting windows

Use $l=\lceil\log_2(1/r)\rceil$. Take the distinct balanced
terminal pairs on $\Gamma$ at first crossing $r$. There are
$\asymp r^{-\delta}$ by the same upper count and the Ahlfors
upper mass bound for a ball of radius $O(r)$ containing the
points of any one pair. Both arm lengths are between $c l$
and $C l$ for fixed positive constants.

For **each** pair construct the three lengthened words $A,B,C$
of [the switching argument](switch.md), using a fixed $L$ extra
digits on each arm. To justify the same construction at this stop,
compare with the common graph reading at the total length of that
pair. Both readings have comparable arm scales on the same two
streams, so their individual lengths differ by $O(1)$ as before.
All three marker properties follow. Every weight at $s$ is
$\asymp r^{2s}$, and the central core $U^{\rm rev}3V$ can
be read from its center with the scale stop. Centers are at
least $c l$ from the ends for a uniform $c>0$.

There is also a uniform guard **in the central core alone**.
Take any ternary exteriors for that core. The height at the
mark is $q+O(r)$. All other sites within $c' l$ of that mark
have height at most $q-\eta'$ for fixed $0<c'<c$ and $\eta'>0$.
Indeed compare with the original exact witness. Those sites are
arbitrarily far from the two ends as $l\to\infty$, and its
noncentral gap is uniform. In particular different cores appearing
in a single word have designated centers separated by $c'l$ or
more, since at one center the decoding is unique.

## The inner lower bound, including very long exclusions

Let $Y\subseteq X$. For every pair whose $A$ and $B$ both occur
in $Y$, merge the left side of an actual $B$ occurrence with the
right side of an actual $A$ occurrence along the common core.
This gives a bilateral word with the completed high marker $C$.
Some forbidden string $w$ occurs in it, and every such occurrence
must extend strictly beyond **both** ends of the common core.
Otherwise it is present in one of the original sequences.
Charge the pair to one such forbidden string.

We claim that each $w$ receives $O(1)$ charges, regardless of
its length. Consider all the copies of the various cores at their
charged positions **in the same string $w$**. Their centers are
separated as above.

* At most one position can have the entire corresponding $C$
  visible in $w$ in the charged occurrence. Indeed in any merge
  using $w$, split at the position of the merge mark, with that
  mark on the left. Each half belongs to a word of $Y$.
  Every visible high marker has to cross that split. More precisely,
  since the original two words agree on the entire merge core,
  it has to extend beyond both ends of that core. For two charges
  with both full high markers visible, each marker must therefore
  extend beyond both ends of the other's core. The left ends of
  the two cores differ by less than $L$ digits, and so do the
  right ends. Their left-arm denominators are both comparable
  to $r^{-1/2}$. Hence the marks differ by only $O(1)$ digits,
  contradicting separation for large $l$.
* For all other charges some end of the core is within $L$
  digits of the corresponding end of $w$. For an end at the
  left, the prefix of $w$ up to but excluding the mark therefore
  has denominator comparable to $r^{-1/2}$ by reversal and
  bounded distortion. There are $O(1)$ such prefix lengths
  by exponential growth, and the mark determines the entire core.
  The right end gives the same bound.

Take $r=(a/M)^{1/\delta}$ with fixed $a>0$ sufficiently small.
This gives at least $c_3 r^{-\delta}$ pairs for which either $A$
or $B$ is absent from $Y$. Select one absent word per such pair.
The [inner insertion proof](switch.md#insertion-without-a-factor-growing-with-n)
applies with $h=r^P$ and maximum length $O(l)$ in place of $O(n)$.
The selected markers have total weight $\gg h$. Their centers
determine their endpoints and are separated by $\gg l$. The
long protected pieces have lengths from a fixed large multiple
of $l$ through $K/h$, with $Y$ cores as before. The same
multiplicity and pressure bounds yield $s-d(Y)\gg h$.

[The outer lower bound and consequences for presentations](long.md)
complete the argument.
