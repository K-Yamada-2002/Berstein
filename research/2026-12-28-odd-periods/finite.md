# All finite maximal matches containing at least three peaks

Use $a,\bar a,x,z,b,\theta,A,B,D,D',X,Y,Z,V,g$ from the
[odd-period proof](odd.md). A mark is a finite maximal match,
with both mismatches specified as mismatches only. Between its
first and last 3 there are $m-1$ copies of $a3$. There may be
additional matching digits on either side. We prove that the
minimum for each $m\ge3$ is
$$
 M_m=R_r+\begin{cases}
           b\,g(B\theta^{m-1})&m\text{ odd},\\
           b\,g(-D\theta^{m-1})&m\text{ even}.
          \end{cases}                                         \tag{1}
$$

## Two exterior variables

At the first 3 use the actual left arm $v$, and at the last
the actual right arm $w'$. Write
$$
 \beta=-\theta^{-1}\frac{v-x}{v+3+z},\qquad
 \alpha=-\theta^{-1}\frac{w'-z}{w'+3+x}.
$$
The changes at the $m$ threes, divided by $b$, are exactly
$$
 e_i=g\big(\beta(-\theta)^i\big)
        +g\big(\alpha(-\theta)^{m+1-i}\big),\qquad 1\le i\le m .
                                                               \tag{2}
$$
Apply the two cross ratio formulas independently. Each term
uses just one exterior. This includes every effect of one
end on the height at the other end.

The candidates will have all heights below $b+5b\theta^2$.
For lower bounds restrict to this cap. Since a further 3
in phase would still belong to the match, the mismatch
on each side occurs within $n$ digits. In particular
$$
            1/400<|\alpha|,|\beta|<1/(6\theta).
$$
The lower bound is the first-difference estimate of the
[previous proof](odd.md#exact-costs), and the upper one uses
the ternary fractional hull $[.263,.792]$ in the cross ratios.

For $m\ge2$ both variables must be positive. For instance if
$\beta<0$, the first term of $e_1$ exceeds $\theta/400$.
For $m\ge3$ the second is at least $-\theta^2/6$, giving a
contradiction. For $m=2$ a nonnegative $\alpha$ also gives
a contradiction. If both are negative, use the larger absolute
value at its end, obtaining an increase greater than
$(1-\theta)\theta/400>5\theta^2$.

Thus both arms must be decreased. The first-mismatch analysis
gives
$$
                 \alpha\ge A,\qquad\beta\ge B.
$$
Equality forces the latest possible change and the corresponding
unique exterior. Moreover
$$
                 \beta\le D\qquad\text{or}\qquad
                 \beta\ge D'>A+.00003.                         \tag{3}
$$
Indeed at the latest position on the left the tail beginning
with 3 is either at least $Z$ or at most $V$. Its coefficient
is decreasing in that tail. An earlier first difference making
the arm smaller gives a smaller arm even than the formal
replacement $V$ at the latest position, by digit separation.
Equivalently $V$ is the end of the six-digit interval for
`331212` with a free fractional input in the invariant hull.
The latest positions on each side together give an upper bound
on the match length
$$
                   (n-3)+(m-1)n+1+(n-2)=(m+1)n-4.
                                                               \tag{4}
$$

## Odd $m$

Use $i=m-1$ in (2). Both terms are positive and are strictly
increasing in their variables. This gives (1) and forces
$\alpha=A,\beta=B$ at equality. Install $Y$ on the left and
$X$ on the right at the two latest positions. They realize these
variables. Odd-indexed peaks are lowered. At even indices the
largest change occurs at $m-1$. Indeed
$g(B\theta^i)+g(A\theta^{m+1-i})$ is convex as a function of
real $i$ on $[2,m-1]$ by its positive geometric series.
Compare the endpoints using $A>B$ and the fact that
$g(Au)-g(Bu)$ increases in $u>0$ in this range. For $m=3$
there is just one such index. All inserted sites are safe.

## Even $m\ge4$

First take the candidate $\alpha=A,\beta=D$, using $Z$ on the
left and $X$ on the right. These exteriors use at least two
matched 2s inward of $Z$ and at least one inward of $X$.
For odd $i$ both terms in (2) increase with $i$, and for even
$i$ both decrease. The largest changes are therefore compared
at $m-1$ and 2. The former is larger since $A>D$. We obtain
the second line of (1).

For the lower bound consider only a word no higher than this
candidate. It has $\alpha<2.1$. Indeed $e_{m-1}$ is at least
$\alpha\theta^2-\beta\theta^{m-1}$ and is at most $g(A\theta^2)$.
Use $\beta<1/(6\theta)$ first to get $\alpha<3$ and likewise
$\beta<3$ using $e_2$. Substituting again gives $\alpha<2.1$.

If $\beta\le D$, then $e_{m-1}$ is at least the candidate
increase and equality requires both prescribed variables.
Otherwise compare $e_2$ to that candidate. The excess is
$$
 g(\beta\theta^2)-g(A\theta^2)
       + g(-\alpha\theta^{m-1})-g(-D\theta^{m-1})
 > .00003\,\theta^2-.1\,\theta^{m-1}>0
$$
by (3), $2<D$, $\alpha<2.1$, and the derivative of $g$
on each half of its domain below 1. This rules out the
second alternative of (3). Strict monotonicity and digit
separation give uniqueness, with the marked occurrence
fixed. The extra tail $Z$ is essential for this minimizer.

## Match length

In all these constructions the mismatch digits are exactly at
the latest positions. The length (4) is attained. For $m=2$
use $\alpha=A,\beta=B$. Both changes in (2) are negative since
$2<B<A<2.04$ and $\theta<1/4900$, giving length $3n-4$ in
$X_b$. No minimum for $m=2$ is needed. With at most one 3
the length is at most $2n-1$. Formula (1) gives the two
strict monotonicities and $b<M_4$, so the [longest match
formula](README.md#odd-periods) follows for every cap in $[b,R_r)$.
For fixed $r$, as $t\uparrow R_r$ this length is
$$
                   \frac{n}{2\log\Lambda}\log\frac1{R_r-t}+O_r(1),
$$
since the deficit for even $m$ equals
$bD\theta^{m-1}/(1+D\theta^{m-1})$.
