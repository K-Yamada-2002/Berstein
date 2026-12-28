# Variation in a short interval from the equilibrium law at its upper end

2026-12-28 UTC. Source `628b5c5d0c4418b30062ada3b8b3c901e99f4b5d`.

Let $A\ge4$ be an integer, $A\le t\le A+1$, and use
[the periodic normalization and equilibrium law](../2026-12-28-periods/README.md).
Write $X_t$ for the sublevel of all Perron heights, $d(t)$
for the Hausdorff dimension of its fractional tails,
$\omega_t$ for the shift-invariant equilibrium probability at
the pressure zero $d(t)$, and
$$
 \begin{aligned}
  h_0&=a_0+[0;a_{-1},a_{-2},\ldots]+[0;a_1,a_2,\ldots],\\
  \rho_t&=(h_0)_*\omega_t,\qquad
  B(t)=\int 2\log(a_0+[0;a_1,a_2,\ldots])\,d\omega_t .
 \end{aligned}
$$
Here $\rho_t$ is the distribution of a single designated site
under the ceiling $t$. Let $\nu$ be the Stieltjes measure of
$d$, restricted to $[A,A+1]$.

## Main estimate

For every $I=(a,b]\subset(A,A+1]$ of length $w=b-a>0$,
$$
   \boxed{\quad
     \| B(b)\nu|_I-\rho_b|_I\|_{\rm TV}
                \ll_A w^{2d(b)}\log(e/w).\quad}                \tag{1}
$$
This controls **all Borel subsets of the window simultaneously**.
The total variation convention is the mass of the absolute
difference. Since $d(b)>11/20$, the error divided by $w$ tends
to zero uniformly. In particular at *every* $b\in(A,A+1]$
$$
 \frac{d(b)-d(b-w)}w
      =\frac{\omega_b\{h_0>b-w\}}{wB(b)}
                  +O_A(w^{2d(b)-1}\log(e/w)).
$$
The same right-hand side computes the lower or upper left
derivative by the corresponding limit inferior or superior.

Both $\rho_t$ and $\nu$ have densities with a positive power
modulus of translations in $L^1$, uniformly in $t$. In fact for
some $p>1$ and $\gamma>0$ the same holds in $L^p$.
For $\Delta=d(b)-d(a)$ the site laws also satisfy
$$
       \|\rho_b-\rho_a\|_{\rm TV}
               \ll_A\Delta\log(e/\Delta),                     \tag{2}
$$
with the right side defined as zero at $\Delta=0$.

Finally the exact test
$$
   d(b)>d(a)\quad\Longleftrightarrow\quad
               \omega_b\{h_0>a\}>0                            \tag{3}
$$
has a quantitative form. For $p_b=\omega_b\{h_0>a\}$
and $\Delta>0$,
$$
          c_A\Delta\le p_b\le C_A\Delta\log(e/\Delta).
$$
This does not require $w$ small. By the
[support theorem](../2026-12-28-components/README.md), Berstein
is equivalent to $\operatorname{ess\,sup}_{\omega_b} h_0=b$
for every $4.1<b\le4.52$. We do not establish that equality
for every such $b$.

## Proof

1. [Counting two high positions at once](two.md). The
   separation estimate uses both free exterior arms even when
   the high positions are adjacent.
2. [Smoothing the single-site laws and the variation](smoothing.md).
   This gives uniform integrability in a form that permits
   arbitrarily small test sets in (1).
3. [Total variation and the exact plateau test](comparison.md).
4. [An exact formula using two independent tails](arms.md).
5. [Sources, checks and limits](replay.md).

These analytical arguments build on the proposed estimates in
this draft. They do not add any included interval to the registry.

## A pointwise consequence

For some $\beta>0$, outside a subset of Hausdorff dimension
strictly less than 1 in the conjectured interval,
$$
              d(x+h)=d(x)+d'(x)h+O_x(|h|^{1+\beta}).
$$
On $M$ in this range the derivative is strictly positive
outside a possibly larger exceptional set of dimension
still below 1. See [the proof](comparison.md#4-a-pointwise-derivative-outside-a-set-of-dimension-below-one).
This uses a bound on enlarged cells at every fine scale,
as existence almost everywhere alone would leave a
potentially full-dimensional exceptional set.
