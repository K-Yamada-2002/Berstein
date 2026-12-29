# Regularity away from the cusp

In addition to [the cusp expansion](shift.md), $A$ has locally
Lipschitz first derivative away from zero. On every compact
interval $[-T,T]$, distributionally,
$$
                   A''=-2b\,\delta_0+F(u)\,du,\qquad
            |F(u)|\ll_T |u|^{\delta-1}\quad\text{a.e.}          \tag{31}
$$
Thus $A(u)+b|u|$ has locally $\delta$-Hölder first derivative,
and $A$ is strictly decreasing immediately to the right of
zero and strictly increasing immediately to its left.

Use the [frozen endpoint calculation](endpoints.md).
By (11) and (1), $B_N$ tends to $A$ locally uniformly,
and $B_N''$ tends distributionally to $A''$.
By (15),(18) the negative part singled out as $-\nu_N$
tends to $-2b\,\delta_0$. It suffices to bound the weak limits
of $|\omega_N|$ locally. The variation bound (13) excludes
concentration at 0. We show that for $0<|u|\le T$,
$0<w\le |u|/2$,
$$
      \limsup_{N\to\infty}
          |\omega_N|((u-w,u+w))\ll_T w\,|u|^{\delta-1}.        \tag{32}
$$
Use a slightly larger fixed window in the endpoint bounds.

Take the two centers in first-coordinate lifts, with columns
over a common prefix $[U]$ as in (17), and use the decorated
stopping paths of the [partition](law.md). Localization holds
since both jump points belong to the closed complements and
are within the enlarged window. Denote the columns in the
$U$ basis by $(a,c)^{\mathsf T},(a',c')^{\mathsf T}$, using
unreduced denominator $10n$ for the second center, and put
$D=c+p a,\ D'=c'+p a'$ at $p=p_U$. For each of the fixed
finite list of columns and choices of signs, (14) is located at
$$
      h\,G(p)+O_T(r),\qquad
      G(p)=\frac{\sigma_U(ac'-a'c)}{D D'}
                 +\frac{\eta}{qD^2}-\frac{100\theta}{q(D')^2},
                    \qquad h=\ell_U/r .
$$
Both $D,D'$ are bounded above and away from 0. Only tuples
other than the identical center, identical denominator and
same sign case remain. If $|h G(p)-u|\le w+O_T(r)$ then
$|G(p)|\asymp_T |u|$ for all sufficiently large $N$ at fixed
$u,w$. By (16) and the reverse ratio argument the allowed $p$
lie in a bounded number of intervals of length $O_T(|u|)$.
For equal centers outside the excluded case the test is
impossible at small $|u|$, which suffices as well.

Separate a suffix as in (9). For any suffix occurring in the
count, $p_Z$ lies in the indicated intervals enlarged by
$O_T(r^\gamma)$ for some $\gamma>0$. Their combined suffix
weight $\sum_Z\ell_Z^\delta$ is $O_T(|u|^\delta)$ in the limit
superior. Indeed allow all middle paths in a fixed interior
scale band for the replaced scale, dropping all other tests.
The positive lower bound in (9) gives at least a constant
times $\ell_Z^\delta$ in the $r^\delta$ normalization per
such suffix. The resulting full paths are in an enlarged
band and have $p_U$ in the same enlarged intervals. Apply (17)
and its [bounded-multiplicity version](pairs.md#2-convergence-with-a-rate).
This verifies the weight bound without any independence
assumption on forward and reverse words.

For each such suffix the replacement error in $h G(p)$ tends
uniformly to 0. In the remaining test
$|\widetilde h G(p_Z)-u|<w+o(1)$, the variable
$\widetilde h$ is restricted to an interval of length
$O_T(w/|u|)$ with $u,w$ fixed. Use (9) with a Lipschitz
majorant on a twice enlarged interval and a fixed band.
The error after summing tends to zero. Multiplication by
the suffix weight proves (32). Each path and column choice
contributes at most one pair of endpoints, and dropping
visibility or integrality tests only increases this bound.

By weak convergence on smaller compacta, the estimate on open
intervals bounds the variation of the limit away from 0 by
the indicated locally bounded density. Its power is integrable
at 0. Integration gives (31) and the Hölder conclusion. The
one-sided derivatives at 0 are fixed by (22), proving the two
strict monotonicity assertions.
