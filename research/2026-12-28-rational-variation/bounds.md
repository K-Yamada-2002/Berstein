# Exact pressure bounds with polynomial test functions

## 1. Three digit languages

For a finite graph with edges labelled by single digits and
at most one edge for a given digit from a given state, write
$i\xrightarrow{a}j$. At exponent $t$ use
$$
    (\mathcal L f)_i(x)=\sum_{i\xrightarrow{a}j}
                    (a+x)^{-2t} f_j(1/(a+x)),\qquad x\in J .
$$
The $n$-fold operator on the constant function 1 counts
paths, weighted by the absolute derivative to power $t$
of the **reverse** digit composition. This weight is
comparable to $\ell_u^t$ for the forward word $u$, by
continuant reversal and distortion. Each word has at most
the number of vertices as multiplicity. A strict continuous
positive subsolution $\mathcal L f>f$ on all vertices and
all $x\in J$ gives positive exponential pressure by uniform
strictness and iteration. A positive supersolution
$\mathcal L f<f$ gives negative pressure.

For the two bounds on $s=d(q)$ use the inner and necessary
forbidden lists respectively. The [guard checks](fiber.md#1-exact-guards)
give the inclusions. Form the proper-prefix suffix automaton
and delete both sources and sinks to exhaustion. Each remaining
path lies in a bi-infinite one and avoids all forbidden words,
since any forbidden suffix would reject a digit. Every legal
bi-infinite word has the path obtained from the longest
matching suffix at each point. Thus these two pressures
bound the true pressure from below and above. The zero
equals dimension by the usual separated fractional cylinder
pressure formula, also used in the [grid proof](../../theory/verified/grid-pressure.md).

For $\delta$ start with [the 2,430-state synchronous graph](fiber.md#2-synchronous-representation).
The possible future left streams at any subset of vertices
are a finite union. Determinize starting with each singleton,
discard empty choices and identify states with equal future
languages by partition refinement. This gives 3,071 subsets
and then 587 distinct languages. Removing sources iteratively
leaves 434 states in one primitive component. In particular
the pressure is that of this component. One direct check:
[crosscheck.py](crosscheck.py) starts with **all** possible
vertices in its own bilinear graph and compares this language
to the union of the 434 future languages, testing all digits
at each of 5,424 reachable pairs of subsets. It verifies
both directions of finite-word equality. By compactness
these determine the infinite streams too. The decorated
presentation has bounded multiplicity over a left word:
once the starting vertex, its digits and the next four
digits at the terminal vertex are specified, each preceding
decoration and edge is determined. Thus its pressure zero
is also the zero for this deterministic presentation.

## 2. Rational inequalities on the whole interval

The [first test](polynomial.py) uses $w=1/2-x$, $|w|\le R=3/10$.
For $b=a+1/2$ and $p=2t$ the action on a monomial of degree
$k$ is
$$
          G_k(w)=(b-w)^{-p}(1/2-1/(b-w))^k .
$$
All comparisons are integer or rational. To bound $b^{-p}$
within a unit of $1/S$, $S=2^{90}$, a decimal estimate
only proposes the integer. Check logarithms at both ends
using $2\operatorname{atanh}((x-1)/(x+1))$ for $\log x$,
with 135 terms and a geometric absolute tail.
Starting with the binomial series normalized by $b^{-p}$
for $k=0$, generate successive columns by multiplying by
$1/2-1/(b-w)$. With $m$ the trial polynomial degree,
keep coefficients through $N=m+35$. Use the lower scaled
integer coefficient and a common upper bound on its error
through degree $m$. Their weighted error costs at most
twice this bound since $\sum R^n<2$. Sum absolute upper
bounds from $m+1$ through $N$ with weights $R^n$.

For degrees above $N$ the absolute series of $G_k$ at
radius one is bounded by
$$
  (b-1)^{-p}(1/2+1/(b-1))^k\le4(5/2)^k
$$
because $b\ge3/2$ and $0<p<2$. Multiply by $R^{N+1}$.
Thus each column has an explicit error bound on the whole
interval. For each row, multiply each such error by the
absolute trial coefficient and sum. Require the signed
constant term of $S(\mathcal L f-f)$ to exceed this total
plus the sum of absolute nonconstant terms weighted by
$R^n$. Positivity of $f$ uses the same comparison without
column errors. The reported numerators include an extra
factor $10^m$ to clear powers of $R$. The coefficient
search uses a packed integer iteration. Correctness does
not depend on rounding, damping or absence of carries
in the search, since the final polynomials themselves are
tested without packing.

## 3. A second computation of the residual

[residual.py](residual.py) uses the same integer trial vectors,
checked by SHA-256, and recomputes the inequalities. For
the scalar $b^{-p}$ use a separate $10^{-34}$ grid and
$\log x$ for $x\ge1$ by division into factors of $3/2$
and one last factor in $[1,3/2)$. On each factor use
130 alternating terms with the next term as error.
Compare logarithms of reciprocals of candidate endpoints
against $p\log b$.

Now every column is formed separately. Set $B=b-w$.
Differentiation gives
$$
       B(B-2)G_k'=(p(B-2)-2k)G_k.
$$
For Taylor coefficients $z_n$ of $b^p G_k$, start with
$z_{-1}=0,\ z_0=(1/2-1/b)^k$ and use
$$
 b(b-2)(n+1)z_{n+1}
  =(p(b-2)-2k+(2b-2)n)z_n-(p+n-1)z_{n-1}.
$$
Use all coefficients up to 77 in the residual polynomial.
The error for each rounded coefficient, in units of
$10^{-34}$, is at most $1+\lceil |z_n|\rceil$.
Bound the remaining tail by the radius-one estimate times
$R^{78}/(1-R)$. Check constant-term dominance for each
signed residual after all errors. The extra power clearing
$R^n$ here is $10^{77}$.

## Results

| Quantity | Direction | Trial $t$ | States | Edges | Degree | Search rounds |
|---|---|---:|---:|---:|---:|---:|
| $s$ | lower | 0.68258142 | 493 | 1,130 | 18 | 170 |
| $s$ | upper | 0.68258398 | 763 | 1,768 | 18 | 170 |
| $\delta$ | lower | 0.316859440881258 | 434 | 675 | 28 | 840 |
| $\delta$ | upper | 0.316859440881259 | 434 | 675 | 28 | 840 |

The [first check](pressure.json) and [second check](residual.json)
both give strictly positive signed minima. The pressure
decreases strictly with $t$ by exponential contraction.
Subtracting the upper bound on $\delta$ from twice the
lower bound on $s$ gives the lower endpoint for $P$, and
conversely for its upper endpoint.
