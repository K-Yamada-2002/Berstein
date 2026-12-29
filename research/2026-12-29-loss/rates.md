# Rational brackets for the two exponential rates

Use the [paired graph](clock.md) with stream 1 contributing
the word $U$. For $r\in I=[1/4,4/5]$, set
$$
 (\mathcal L_s f)_i(r)=
 \sum_{i\xrightarrow{a,1}j}(a+r)^{-4s} f_j(1/(a+r))+
 \sum_{i\xrightarrow{a,0}j} f_j(r).
$$
Each term in $\mathcal L_s^k\mathbf1$ equals
$(Q_U+r p_U)^{-4s}$, where $p_U/Q_U=F_U(0)$.
Indeed for the row $(r,1)$ multiplication by the next digit
matrix gives $(1,r+a)$, and the scalar accumulates into the
bottom component. Thus the term is comparable to $\ell_U^{2s}$
and hence to $\ell_U^s\ell_V^s$ by balance. This proves that the
growth rate is $\rho$.

A strictly positive continuous vector with
$\mathcal L_s f < b f$ proves $\rho<b$, by a uniform margin on
the compact domain, positivity and comparison with $\mathbf1$.
The reverse test works in the same way. For $s$ we use the
[4.1 bounds](../2026-12-29-efficiency/pressure.md) and
[4.3 bounds](../2026-12-28-rational-variation/README.md).
The larger dimension goes into each **lower** test by monotonicity.

| $q$ | dimension used for lower rate | dimension used for upper rate | lower rate | upper rate |
|:--|--:|--:|--:|--:|
| $41/10$ | .65089529 | .65089408 | .48646015 | .48646094 |
| $43/10$ | .68258398 | .68258142 | .48739180 | .48739346 |

[orders.py](orders.py) partitions the vertices by the multiset
of pairs (operator, successor class), to stabilization.
An operator is a digit or the identity. Multiplicity matters
on stream 0. A vector on the resulting 300 or 892 rows lifts to
the original vertices with exactly the computed action. The two
original graphs have period two. No convergence of normalized
power iterates is assumed.

## First sign test

[rate.py](rate.py) adapts the [interval polynomial method](../2026-12-28-rational-variation/bounds.md)
to $p=4s\in(2,3)$ and the extra scalar and identity terms.
Use $z=1/2-r$, so $|z|\le R=3/10$. For digit $a$ let $B=a+1/2$.
The image of monomial $k$ is
$$
       (B-z)^{-p}\left(\tfrac12-\frac1{B-z}\right)^k .
$$
Enclose $S B^{-p}$, $S=2^{90}$, by squaring the independently
bracketed value for $p/2$. The routine `leading` uses the
atanh log series with a geometric error bound to verify both
endpoints of the guess. Apart from the common $B^{-p}$, use
rational binomial coefficients for $k=0$. For the next column
if $v_j$ are the coefficients of the previous one, set
$u_{-1}=0,\ u_j=(v_j+u_{j-1})/B$ and take $v_j/2-u_j$.

For polynomial degree $m=22$, enclose all coefficients through
$N=m+35$ in integer units of $1/S$. Keep the lower endpoints
through $m$ with the maximum enclosing width multiplied by 2
as an error bound since $\sum R^j<2$. Sum absolute values of
the two-endpoint bounds times $R^j$ for $m<j\le N$.
On the complex unit circle the absolute value of the monomial
image is at most $8(5/2)^k$ by $B\ge 3/2$ and $p<3$.
The Taylor series has absolute coefficient majorant with sum
at 1 bounded by the same number, by replacing the minus in the
parenthesis by a plus and using binomial series with nonnegative
coefficients. Hence the omitted part is at most
$8(5/2)^k R^{N+1}$. Identity columns are exact.

Signed integer packing and a shifted iteration propose a vector
of integer polynomials. For each component require the constant
term to dominate the absolute cost of the other terms on
$[-R,R]$. For $\mathcal L_s f-bf$, also charge all the error
bounds weighted by the absolute input coefficients and require
strict dominance with the specified sign. All final comparisons
are integer comparisons, with the denominator of $b$ cleared.

## Second sign test

[cross.py](cross.py) takes the same vector and graph and
recomputes the inequalities with the [other columns](../2026-12-28-rational-variation/residual.py).
The leading factor is bounded independently by a logarithm
series after reducing its argument by powers of $3/2$.
The monomial image $y$ above satisfies
$$
    (B-z)(B-2-z)y' = (p(B-2-z)-2k)y .
$$
Equating coefficients gives the recurrence in `columns`,
valid also for $2<p<3$. This time use degree 77, scale $10^{34}$
and, from the complex circle estimate, the tail bound
$8(5/2)^k R^{78}/(1-R)$. The two signed tests have strictly
positive margins in [rates.json](rates.json), after normalizing
by the constant term of the respective trial polynomial and
scaling by $10^{16}$. The independent calculation concerns
the sign test, and reuses the graph and witness vector.
