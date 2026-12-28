# Descent, including the rate of approach

Use the [notation of the statement](README.md). The height in this
argument satisfies $b\in[4.1,4.312]$. The conclusions derived here
from two strict cuts apply regardless of period length.

## One side

Suppose $n$ is even. Check a replacement of the right tail at a
fixed phase. Require that the heights in the last complete copy of
the period before the replacement and at all new sites be strictly
less than $b$. This suffices. At every fixed older phase the
modified right arm is obtained from the most recent arm by one or
more applications of the map of a complete period in the
appropriate rotation. The map is increasing, has the original arm
as fixed point and contracts uniformly on ternary arms. Thus the
older arm is strictly between the most recent and original arms
unless they agree. The left arm is unchanged. In particular every
peak of the old orbit is strictly lowered even in earlier copies.
The supremum of the modified heights is $b$ by convergence towards
the periodic end.

Use the two orientations separately to obtain a left and a right
cut. They may be placed at independently chosen phases as long
as the periodic middle is consistent. Any two such phases can be
joined with an arbitrary number of intervening full periods.

## Both sides and asymptotics

Fix the phases and lengthen the middle by $N$ complete periods.
On unchanged maximizing sites both changes are strictly negative,
since each arm is exactly as in its corresponding one-sided
replacement. On all other unchanged sites the one-sided heights
have a uniform positive margin by periodicity at the unchanged
end and finiteness of the nearby sites. The same is true on
inserted sites, using that the new tails end in 2s. Compare
with the nearer one-sided replacement, since the effect from
the farther boundary tends to zero uniformly. Therefore for
large $N$ the maximum $b_N$ of the resulting word satisfies
$b_N<b$ and is attained in a maximizing phase of the old word.
The center gives $b_N\to b$. Each $b_N$ lies in $S$ by the
[two-sided padding characterization](../2026-12-28-components/refinement.md).

More precisely let $\Lambda>1$ be the larger eigenvalue of
$\prod_{\ell=0}^{n-1}\left(\begin{smallmatrix}u_\ell&1\\1&0\end{smallmatrix}\right)$
and put $r=\Lambda^{-2}$. There are positive constants $c_0,c_1$
depending on the cuts and the count origin such that
$$
              b-b_N = c_{N\bmod 2}\Lambda^{-N}+O(\Lambda^{-2N}).
$$
Indeed the complete-period fractional maps in either reading
direction have determinant 1 and the same trace, by conjugating
the matrices by the coordinate swap and using reversal and cyclic
invariance. At the attracting fixed point the derivative is $r$.
The coordinate $(x-x_+)/(x-x_-)$ for the two fixed points conjugates
the map to multiplication by $r$. Hence a nonzero one-sided
deficit after $j$ full periods is $Ar^j+O(r^{2j})$ with $A>0$.
The corresponding two-sided deficit at each maximizing phase
in copy $j$ has the form
$$
      A r^j+B r^{N-j}+O(r^{2j}+r^{2(N-j)}),
$$
absorbing fixed offsets into the constants. Both one-sided
deficits are also bounded above and below by positive multiples
of the respective powers throughout the full copies, by taking
care of finitely many initial iterates. A minimizing copy therefore
has $j-N/2$ bounded. Take the minimum over finitely many phases
and offsets, which gives the asserted expansion for each parity.
In particular both subsequences eventually increase strictly.

## Independent finite test for $n\le16$

[parity.cpp](parity.cpp) enumerates all ternary strings beginning
with 3, retaining those strictly greater in lexicographic order
than all their other rotations. All periods with $b$ in the
specified range have a 3. The strict rotation rule excludes
nonprimitive strings and represents each primitive orbit once.

Write $q_j$ for the continuant of the other $n-1$ digits in order
starting after $j$, with empty continuant 1. Let $\tau$ be the
trace of the period product. Then
$$
             h_j=\frac{\sqrt{\tau^2-4(-1)^n}}{q_j}.
$$
Indeed the lower left entry of the product starting at $j$ is
$q_j$. Its larger fixed point is the complete quotient at $j$
and the smaller one is the negative of the left fractional arm,
by reversing the order or applying the inverse steps. The difference
gives the formula. Thus the maximum, its two parity tests and
the range check may be made by integer comparisons. For odd
$n$ every phase occurs with both parities.

Independently enclose both fractional arms at every phase by at
least 56 periodic digits from $[0,1]$. For all 2s use 56 digits.
The grid denominator is $D=2^{60}$, with reciprocal endpoints
$\lfloor D^2/x\rfloor$ and $1+\lfloor(D^2-1)/x\rfloor$ on grid
integers. Apply every digit outwards. For each single-parity
case also compare the difference of the two parity maxima
against $10^{-4}$, counting smaller or equal differences under
`close`. Ambiguity would fail the run.

Try every cut with the new exterior $2^\infty$, then if needed
an extra letter before that exterior. At each 3 in the final old
period and at any inserted 3, add the outward arm bounds and the
digit. Other sites have height below 4. Check the upper bound
strictly against the original maximum's lower bound. In the two
cases requiring the extra digit, even the minimum over all phases
of the **lower** bounds on the maximum in the final old period
exceeds the original upper bound for a plain cut.

|Period|Cut before index, from 0|Digit|Plain excess times $D$, at least|Slack times $D$ in tested sites, at least|
|---|---:|---:|---:|---:|
|`3222231122231221`|2|1|1863807055|655074655539295|
|`3322213223122221`|3|1|493386191|80417637539|

[Output](parity.txt). The alternate [check.cpp](check.cpp)
works with lexicographic minima, a different grid and forward
admissibility tests. Its counts agree at every length.
