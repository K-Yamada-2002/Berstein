# Ordered exits for every split

## The graph argument

For $t$ in the [set $V$](README.md) below the closed upper inclusion,
take $u>t$ sufficiently close to $t$ and $k$ sufficiently large. Use
the [outer graph](../2026-12-28-components/interpolation.md#1-the-finite-graphs)
$Y=A(u,k)$ on four digits. All actual heights of its bilateral paths
are bounded by $u+e_k$, with $e_k\to0$. We may insist that this be
less than $4.4$, so all these paths are ternary.

**Split lemma.** Suppose a common infinite past on such paths admits
two continuations with different first digits. There is a limiting
outward fraction between the two (allowing equality) and arbitrarily
long initial segments of it that can be completed by a finite ending
and then $2^\infty$. With the given past every new position has height
at most $c<t$, with $c$ uniform at fixed $t$, both for the limit and
for these padded versions. Moreover the past can be continued along
$Y$ to the constant 2 vertex. The same holds in reverse.

To see the last assertion from the others, in the strict case take
a padded version still between the two continuations. At every retained
site each new length-$k$ arm minimum is between the old ones, since
ordered digit cylinders are disjoint. Here the unknown completions
for testing edges of $Y$ can still contain 4. On the opposite side
the preceding digits are unchanged. Thus the sum of minima at each
retained site remains below or equal to $u$. In the equality case
the limiting expansion equals one of the actual continuations.
Take at least $k$ unchanged digits of it. Every retained length-$k$
test is then identical to the corresponding old one. At each newly
inserted digit the actual height bound suffices. This gives the
required path to all 2s even at equality. Shifting the center labels
in the graph relative to the appended digits only translates the path.

For the two earlier ranges use [the separator menus](../2026-12-28-crossings/separators.md).
In the lower range take $u+e_k<4.127328$, also $u+e_k<4.1255$ when
$t\le4.12519$. In the upper range take $u+e_k<B_1$. The
[exceptional periodic orbit](../2026-12-28-chains/high.md)
cannot occur on either path of a split. Its infinite past contains
the forbidden pattern, so the other path would have to be that
same orbit with the same phase. Thus the two upper bans hold at
any such split, even one outside a recurrent component.

For any new closed band $[A,B]$ take $u+e_k<B+1/(2\cdot10^{18})$.
The finite checks below are at caps slightly **above** the upper
end of each subdivision and give new heights strictly **below** its
lower end. For a point on the boundary of two subdivisions choose
either incident one separately for each adjacent split. There are
finitely many past classes and each cut has a strict margin, hence
a single $c<t$ works. A split 1,3 is always cut by all 2s.
This proves the lemma from the following checks.

## First improvement and the periodic part

The [main check](check.cpp) and the [separate inspection](inspect.cpp)
each maintain the past fraction $r$ and the as yet unread future $z$.
Use a common invariant bound $J$ for each, initially free. For a
finite chronological past $s$, start with both intervals equal to
$J$ at its beginning. For a digit $d$ take
$$
 R'=F_d(R),\qquad
 Z'=J\cap[1/\sup Z-d,1/\inf Z-d]\cap(-\infty,T-d-\inf R].
$$
This encloses all possibilities for heights at most $T$. Indeed
$z=F_d(z')$ and the current height is $d+r+z'$. If the interval
is empty the word is excluded. All rounding is outwards in this
test. The test remains necessary if earlier constraints are dropped
at the start of a word.

For an adjacent split $d,d+1$, visit all pasts by adding one
preceding digit at a time until the suffix is resolved, to depth
at most 12. Resolution is by one of the following.

* The past is excluded, or one of the initial digits cannot
  continue through a total of 128 digits after the past.
* Bound all real tails on the $d$ side from below by a separator
  starting with $d$, or all those on the $d+1$ side from above
  by one starting with $d+1$. Digit separation gives the other
  comparison. Verify safety of the inserted digits as below.

The separator starts with a stem $a$ followed by an even period $p$
repeated forever. For a lower bound an improvement means a larger
digit in an odd position or a smaller digit in an even position
(count from 1). For an upper bound reverse both comparisons. The
first digit on the side being tested is prescribed. The main
program takes the first surviving prefix of length 128 in this
order. It must agree with $ap^\infty$ for all 128 digits. Any
earlier improvement is impossible since the entire subtree was
discarded before that prefix was found. The separate program
tests the better digits at every possible first difference and
excludes each through the remainder of this length.

For a first improvement later than 128, start at the beginning
of the period containing that digit. At least 32 digits immediately
before it are periodic, since $|a|+32+|p|\le128$. Read those 32
digits from free intervals. Then within one period test every
first improvement for impossibility, extending it by a further
16 digits if needed. If the common part itself is excluded, no
further differences there are possible. The parity at the start
of this period is determined by $|a|$, since $|p|$ is even. This
handles the infinite comparison.

## Padded versions and rounding

Let $b$ be the shortest repetition of $p$ containing at least 32
digits. For an ending $e$ equal to a proper prefix of $p$, possibly
empty, test
$$
                    ab\,p^n\,be\,2^\infty\quad(n\ge0).
$$
At $ab$ use the past $s$ and as right exterior the hull of the
tails starting with $b$. At a middle period use a full $b$ on
each side. At $be$ use a preceding $b$ and the actual 2 tail
enclosed by rounding $\sqrt2-1$. This covers every phase, since
there is enough padding on both sides of each intervening period.
All further digits 2 are safe. Fixed-site convergence gives the
same cap on the limit.

In [check.cpp](check.cpp) $Q=10^{18}$, $J=[.263,.792]$. The
actual intervals of continued fractions at each inserted site
are bounded from both directions by iterating digit maps with
outward rounding. The limiting bound on each site must be below
the lower threshold. The upper threshold is increased by one
unit $1/Q$. All integers representing endpoints fit in signed
64 bits, since their magnitudes are below $5Q$. Use signed
128-bit products for $Q^2$ and the square-root test.

The independent program reads the cuts as words. It verifies
that the ordered subdivision for each split covers the whole
specified band and that every node of each past tree is present.
It uses $D=2\cdot10^{18}$, $J=[.2637,.7914]$ and adds $1/D$
to the upper threshold. Both choices of $J$ are invariant, as
is checked by the extreme digits. Contraction gives containment
of the ternary tails. For safety it **resets** $Z=J$ at each
of the three pieces and uses the same recurrence with $\sup R$
in place of $\inf R$, the lower threshold reduced by $1/D$,
and inward rounding of $Z'$. The resulting final interval must
contain the entire prescribed right exterior. Reading this
implication backwards proves every inserted height inequality,
uniformly for the given initial range of pasts. Past ranges
always use outward rounding. This time ordinary endpoints have
magnitude below $4.3D$ (no sum of three unrestricted upper bounds
is formed), and squares use signed 128-bit arithmetic. For a
positive denominator $w$ scaled by $D$, the integer reciprocal
bounds are $\lfloor D^2/w\rfloor$ and $\lceil D^2/w\rceil$.

The [first replay](report.txt) uses 16,862 and 14,991 subdivisions
for splits 1,2 and 2,3 respectively. The [second](independent.txt)
checks 406,001 contexts, with 35,060 exclusions and 27,051,918
preferred-digit trials. The two checks share the mathematical
interval recurrences. No floating-point estimate, heuristic
period limit or negative search outcome certifies an inclusion.
