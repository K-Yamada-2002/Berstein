# Which boundary pairs can concentrate?

Throughout let $r=N^{-2}$ and use [the length normalization](law.md).
Let $f_N$ be the indicator of $K_{q,N}$, $g_N$ that of
$q-K_{q,N}$ on the circle. Define the frozen length
$$
       B_N(u)=r^{\delta-1}\int f_N(x)\,g_N(x-ru)\,dx .
$$
We will prove the following bounds for any fixed $T>0$.
Here and below constants may depend on $q,T$.
$$
 \begin{aligned}
      A_N(u)&=B_N(u)+O_T(r |u|) \qquad (|u|\le T),             \tag{11}\\
      B_N''&=-\nu_N+\omega_N \qquad\quad (|u|<T),              \tag{12}\\
      \|\nu_N\|+\|\omega_N\|&\ll_T 1,\qquad
      |\omega_N|([-s,s])\ll_T(s+r)^\delta
                         \quad (0\le s<T).                   \tag{13}
 \end{aligned}
$$
The second derivative is distributional. Here $\nu_N$ is a
**positive** atomic measure supported in
$[c r,C r]\subset (0,T)$ for $N$ large, to be described below.
In (13) the absolute value is total variation. All assertions
are local on the indicated interval.

## Endpoints

For any pair contributing to either side of (11), or any
$x\in K_{q,N}$ and $x'\in q-K_{q,N}$ with $|x-x'|\le Tr$,
both positions are within $O_T(r)$ of $E$ by
[finite localization (6)](../2026-12-29-rational-holes/tube.md).
Their original arms are within $O_T(r)$ of a *common* exact
pair. The fixed guard excludes any active boundary of
denominator below $\kappa N$, for a small constant
$\kappa=\kappa(T)>0$, on this enlarged neighborhood. Hence
only $O_T(r^{-\delta})$ boundary locations need to be considered
on either arm. Indeed cover $E$ by that many arcs of length $r$
and note that distinct rational centers of a single color
with denominator at most $N$ are at least $r$ apart, and any
relevant center is within $O_T(r)$ of the location.
This argument also bounds the number of potential pairs
within $Tr$ by $O_T(r^{-\delta})$. When replacing $t$ by $q$
in the hole functions, keep the shift $ru$ fixed. Each
relevant radius changes by $O_T(r^2 |u|)$. The union bound
for the symmetric differences gives (11).

For clarity, a boundary of a single arm near here has just
one incident hole endpoint at $q$ for large $N$. The endpoints
of holes at denominator $m$ can be written
$$
          c+q/2-\tfrac12\sqrt{q^2\pm4/m^2},
$$
with $c$ the rational center. For $10q=a\in\{41,43\}$,
$(am)^2\pm400$ is not a square for all large $m$.
Two such irrational square roots of rationals cannot differ
by a nonzero rational (square after isolating one of the
roots). Hence equality of endpoints within a color forces
the same side, denominator and center. A reflected endpoint
cannot equal an unreflected one, since a sum of two positive
such square roots cannot be rational either. The small
denominators are immaterial by the guard. In particular the
boundary points near a contact are ordinary jumps, and
$B_N$ is linear in a neighborhood of 0 for large $N$.

For a jump of $f_N$ at $x$ and a jump of $g_N$ at $x'$,
write $\epsilon,\epsilon'$ for the two jumps, in $\{1,-1\}$.
Then the atom contributed to $B_N''$ is
$$
             -r^\delta\epsilon\epsilon'
                        \,\delta_{(x-x')/r}.                 \tag{14}
$$
Use lifts in the indicated bounded window. This follows by
differentiating the integral once in the sense of distributions
and integrating by parts for the second derivative. It is also
the change in slope of the overlap of two moving intervals.

## Equal rational centers

Suppose the two rational centers (one after reflection) agree.
Let $m,n$ denote their respective **original** denominators.
Write $\eta,\theta=+1$ for a right endpoint of a removed
interval and $-1$ for a left endpoint, in common coordinates.
For an aligned center, a contact tending to zero in the
coordinate of (14) requires $\eta=\theta$ and $m=n$.
Indeed $m/n$ can take only finitely many values here, since
reflection about $q$ multiplies the reduced denominator by
a divisor of 10 divided by another divisor of 10. The scaled
difference is
$$
      \frac{1}{q}\left(\frac{\eta}{m^2 r}
                        -\frac{\theta}{n^2 r}\right)+O_T(r).
$$
Apart from the indicated case it is bounded away from zero.
In the indicated case both jumps have the same sign and
$$
     x-x'=\alpha_m(q)-\beta_m(q)
          =\frac{2}{q^3m^4}+O(m^{-8})>0 .                     \tag{15}
$$
The sign is the same for both choices of endpoint. The left
endpoints differ by $-\beta_m-(-\alpha_m)$, the right ones by
$\alpha_m-\beta_m$. Define $\nu_N$ by including the positive
mass $r^\delta$ for each such pair of actual jumps, at the
location in (14). It has the claimed support in our window.
Only pairs in $|x-x'|<Tr$ are intended here. By the denominator
lower bound, changing the fixed positive $T$ does not change
this selection for all sufficiently large $N$.

## Distinct centers and the reverse ratios

Suppose the centers are distinct. Their signed distance is
$k/(10mn)$ for a nonzero integer $k$ of bounded magnitude.
The condition $|x-x'|\le sr$ implies
$$
  \left|\frac{k}{10}
          +\frac1q\left(\eta\frac nm-\theta\frac mn\right)
      \right|\ll_T s+r .                                     \tag{16}
$$
For equal signs the expression is strictly monotone in $n/m$,
with absolute derivative bounded below on our compact range.
For opposite signs its only possible critical ratio is 1.
At this ratio a zero would require $|k|=20/q$, which is
not an integer at either $q$. Consequently (16) forces $n/m$
into a fixed finite number of intervals of length $O_T(s+r)$.

Take an exact pair from (6) and a prefix $U$ on its first
arm stopped at $\ell_U\asymp r$. The two centers in the common
coordinate can be written as the fractions of
$$
       [U]\binom{u}{v},\qquad [U]\binom{u'}{v'}
$$
with denominators $m$ and $10n$ respectively. Use the unreduced
integer pair for the reflected center. The four integers come
from a fixed finite list by (5) of [the interval calculation](law.md):
both positions are within $O_T(r)$ of the chart center, and
the scaled denominators are bounded above and away from zero.
In particular
$$
               \frac{n}{m}=\frac{v'+p_U u'}{10(v+p_U u)} .
$$
Its derivative in $p_U$ is bounded away from zero wherever
used, by the nonzero integer determinant and bounded entries.
Thus $p_U$ lies in a bounded number of intervals of length
$O_T(s+r)$.

For any $r\le w\le1$, the number of distinct such prefixes
with $p_U$ in an interval of length $w$ is
$$
                            O_T((w/r)^\delta).                \tag{17}
$$
To see this, strip a suffix $Z$ with $\ell_Z\asymp w$ by
reading backwards to first crossing of $w$, or using all
of $U$ if necessary. These reversed cylinders over $[0,1]$
have disjoint interiors at first crossing and lengths
comparable to $w$, so only boundedly many meet the interval.
If the full word is used without a crossing, $w\asymp r$,
and bounded nesting at comparable scales gives the same bound.
The remaining prefix has scale comparable to $r/w$, and there
are $O_T((w/r)^\delta)$ possible prefixes by regularity of
$E$. For example, their cylinders have bounded multiplicity
and contain exact points uniformly separated from each boundary
on that scale. This argument counts words, not arbitrary
decorations. A bounded number of endpoint pairs arises per
word by the rational separation. Equations (14), (16), (17)
now give (13), with all atoms other than $-\nu_N$ included
in $\omega_N$.
