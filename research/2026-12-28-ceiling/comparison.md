# Removing the smoothing and detecting a plateau

We prove [(1)–(3)](README.md) using the
[finite comparison](two.md) and [smoothing](smoothing.md).
Let $w=b-a$, $s=d(b)$, $D=11/20$, and
$\Delta=d(b)-d(a)\ll w^s$.

## 1. Arbitrary tests in the window

Take $R$ dyadic, $R\asymp w^{-K}$ for a large fixed $K$,
then $n=\lceil C_K\log(e/w)\rceil$ with sufficiently large
fixed $C_K$. Use a nonnegative smooth $\phi$ supported on
$[-1,1]$ of integral 1. By (8) and (9),
$$
   \|B\nu-\phi_R*P_n^*\|_{\rm TV}
       +\|\rho_b-\phi_R*\rho_{b,n}\|_{\rm TV}
                    \ll w^3 ,
$$
choosing $K$ before $C_K$. On $I=(a,b]$ the difference
of the two smoothings has norm bounded by the total
variation difference of the two input measures restricted
to $I$, plus the masses within $1/R$ of the two endpoints.
The first term is $O(nw^{2s})$ by (5). The boundary cost
is $O(R^{-D}+e^{-cn})$, by the one-arm estimate for
$\rho_{b,n}$, and (4) with Hölder continuity of $d$ for
$P_n^*$. Make $K,C_K$ sufficiently large. Thus
$$
                   \| (B\nu-\rho_b)|_I\|_{\rm TV}
                         \ll w^{2s}\log(e/w).
$$
Replacing $B$ by $B(b)$ costs at most
$C\Delta^2\log(e/\Delta)$ by
[(22) of the equilibrium estimates](../2026-12-28-periods/limits.md#2-dependence-on-the-dimension-parameter).
This is within the same bound, with zero cost for $\Delta=0$.
This proves (1), including $w$ bounded away from zero by
increasing constants.

## 2. Dependence of the full site law on the ceiling

For $\Delta>0$ take $R\asymp\Delta^{-K}$ and
$n=\lceil C_K\log(e/\Delta)\rceil$ in the same estimates,
now for both $\rho_a,\rho_b$. Their smoothed periodic
approximants differ in $L^1$ by $O(n\Delta+e^{-cn})$
by [(21)](../2026-12-28-periods/limits.md#2-dependence-on-the-dimension-parameter)
on the full period words. This proves (2) for positive
$\Delta$. At zero use equality of the equilibrium measures
by the same result.

## 3. Exact positivity

The upper bound on $p_b=\rho_b((a,b])$ follows immediately
from (2), since $\rho_a$ gives no mass there.
For $\Delta>0$ let $m=\lceil C_1/\Delta\rceil$. If none of
$m$ successive sites exceeds $a$, the word on these sites
passes the minimum test at $a$. Its cylinder has probability
at most $C\ell_v^{d(b)}$ by the [equilibrium cylinder bound](../2026-12-28-periods/limits.md#1-the-equilibrium-state).
Sum at exponent $d(a)$ by the uniform word mass bound
and use $\ell_v\le2^{1-m}$. Thus by stationarity
$$
                 1-m p_b\le C_2 2^{(1-m)\Delta}.
$$
Choose $C_1$ so the right side is at most $1/2$.
This proves $p_b\ge c\Delta$ and finishes (3).
In particular the essential supremum of $h_0$ in this law
detects the **left end of the plateau** whenever the
latter is interior to the parameter interval. At boundaries
take the equivalence only for $A\le a<b\le A+1$.

## 4. A pointwise derivative outside a set of dimension below one

On $(A,A+1)$, for some $\beta>0$, outside a set of Hausdorff
dimension less than 1, there is a finite nonnegative $D_x$ with
$$
       d(x+h)=d(x)+D_x h+O_x(|h|^{1+\beta})\qquad(h\to0).       \tag{13}
$$
In particular the derivative exists there from both sides.
On each compact subinterval of $(4.082,4.52173)$, at points
of $M$ we also have $D_x>0$ off a set of dimension below 1
by the [inverse increment bound](../2026-12-28-absolutely/typical.md).
This leaves special points like $4.1$ among the possible
exceptions to positivity.

For a direct proof use $\sigma=B\nu$ and the positive smooth
kernel $\phi$ of Section 1. Let $g_n=\phi_{2^n}*\sigma$ and
$e_n=g_n-g_{n-1}$. Estimate (7) in
[the smoothing proof](smoothing.md) applied to the difference
kernel and to its spatial derivative gives
$$
       \|e_n\|_1+2^{-n}\|e_n'\|_1\ll 2^{-\gamma n}
$$
for some $0<\gamma<1$. The sum of cell lengths times cell
suprema of $|e_n|$ on dyadic cells of length $2^{-n}$
is bounded by the same right-hand side, by integration
of the derivative. Hence $O(2^{(1-2\gamma/3)n})$ cells
can exceed $2^{-\gamma n/3}$. Enlarge them by distance
$4\cdot 2^{-(1-\epsilon)n}$ on each side with
$\epsilon=\gamma/4$. Their limsup has Hausdorff dimension
at most $(1-2\gamma/3)/(1-\epsilon)<1$.

Off this limsup $g_n(x)$ tends to some finite $L_x\ge0$.
For $2^{-k-1}<|h|\le2^{-k}$ let
$n_*=\lfloor (1+\epsilon/2)k\rfloor$. On the entire interval
$|z-x|\le 2^{1-k}$ we have
$$
                   g_{n_*}(z)=L_x+O_x(2^{-\alpha k})
$$
at some common $\alpha>0$. Indeed start at $m=\lfloor k/4\rfloor$.
The derivative bound $\|g_m'\|_\infty\ll 2^{2m}$ controls the
initial displacement. Every $e_n$ for $m<n\le n_*$ is bounded
there by the threshold for large $k$, since
$(1-\epsilon)n_*\le k$. The tail at $x$ has the same
geometric estimate.

Integrate the smoothing over the interval with endpoints
$x,x+h$, first shrunk by $2^{-n_*}$ at each end, then expanded
by this amount. Positivity and support of $\phi$ bound the
actual $\sigma$ mass between these integrals. It equals
$L_x |h|+O_x(|h|^{1+\beta})$ for some common $\beta>0$.
Dividing by the positive Hölder function $B$ and decreasing
$\beta$ gives (13) with $D_x=L_x/B(x)$.
