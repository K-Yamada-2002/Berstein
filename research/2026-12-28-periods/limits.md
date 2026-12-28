# Equilibrium and variation in the ceiling

## 1. The equilibrium state

Use the [notation](README.md) and (18) of [the closing argument](cycles.md).
At exponent $s_0=d(t)$ put
$$
  \Lambda(x)=2\log(x_0+[0;x_1,x_2,\ldots])
$$
on digit sequences. The sum of $\Lambda$ on any word $w$
differs from $-\log\ell_w$ by at most $\log4$ by the
derivative identity. On a periodic word the sum is
$\lambda(w)$ exactly. For any invariant probability $\eta$
on $X_t$ the entropy inequality for finite sums gives
$$
       h(\eta)-s_0\int\Lambda\,d\eta +u\int f\,d\eta
                       \le P_t(s_0,u)
$$
for real $u$ close to zero. Indeed apply the log-sum inequality
to the $n$-digit marginal and the actual word weights, divide
by $n$ and let $n$ tend to infinity. The block entropy per
digit tends to $h(\eta)$ by subadditivity. The omitted
observable windows at the end cost $O(1/n)$.

For $\omega_t$ we have $\omega_t([v])\le C\ell_v^{s_0}$.
In the periodic sum just fix a prefix $v$, drop the cyclic
condition on the remaining word except its minimum test, use
the product upper bound and apply (2) of [the matrix proof](matrix.md).
This gives the asserted bound by the limit of marginals.
Taking minus logs and integrating the cylinder inequality
gives $h(\omega_t)\ge s_0\int\Lambda\,d\omega_t$.
Thus equality holds at $u=0$ and $\omega_t$ is an equilibrium
measure. If $\eta$ is any such measure then the entropy
inequality for both signs of $u$ forces
$\int f\,d\eta=\partial_u P_t(s_0,0)$ by differentiability.
This holds for every finite-window indicator, so $\eta=\omega_t$.

Uniform complex convergence in (18) permits differentiation
on a smaller disk by Cauchy's formula. Hence with
$$
 T_n(t)=\sum_{|w|=n,\ H(w)\le t} e^{-d(t)\lambda(w)},\qquad
 B_n(t)=\frac1n\sum_{|w|=n,\ H(w)\le t}
                   \lambda(w)e^{-d(t)\lambda(w)}
$$
we get
$$
       |T_n(t)-1|+|B_n(t)-B(t)|\le C e^{-cn},
       \quad B(t)=-P_t'(d(t))=\int\Lambda\,d\omega_t.            \tag{20}
$$
The integral formula also follows by rotation and convergence
of the marginals. In particular $\log 2\le B(t)\le 2\log(A+1)$
by continuant growth.

## 2. Dependence on the dimension parameter

For $a\le b$ in $[A,A+1]$ put $\Delta=d(b)-d(a)$.
The total variation difference of the two finite periodic
measures on length-$n$ words, each at its own zero, satisfies
$$
                   \|\omega_{b,n}-\omega_{a,n}\|_{\rm TV}
                             \ll n\Delta+e^{-cn}.              \tag{21}
$$
Indeed each old weight decreases by at most
$2n\log(A+1)\Delta$ times itself. The sum of the new weights
is bounded by that loss plus $|T_n(b)-T_n(a)|$.
This also bounds the difference of $B_n$ up to a constant.
For $\Delta>0$ choose $n=m+\lceil C_0\log(e/\Delta)\rceil$
with $C_0$ sufficiently large. By marginal convergence
and (20),
$$
 |B(b)-B(a)|+\|\omega_b^{(m)}-\omega_a^{(m)}\|_{\rm TV}
                   \ll\Delta(m+\log(e/\Delta)).               \tag{22}
$$
This is zero at $\Delta=0$ by sending $n$ to infinity.
In particular $B$ is Hölder in $t$ by the word estimates.
The same argument gives the bound without $m$ for $B$ alone.

In fact an interval of constancy of $d$ forces **identical
analytic pressure functions near the common zero**, even
with any one fixed finite-window perturbation. In (21) the
new words alone have total weight $O(e^{-cn})$ if $\Delta=0$.
For sufficiently small real $|s-s_0|+|u|$ their perturbed mass
is $O(e^{-cn/2})$, whereas the common old mass is
$\gg e^{-cn/4}$ on a smaller neighborhood by (20) and bounded
per-letter weights. The pressure limits from (18) agree there
and hence agree holomorphically. Individual admissible words
can still change along a dimension plateau.

## 3. A measure of changes in the maximum

Write $\nu$ for the Stieltjes measure of $d$ and put
$$
  P_n^*=\frac1n\sum_{|w|=n,\ A<H(w)\le A+1}
                e^{-d(H(w))\lambda(w)}\delta_{H(w)} .
$$
The chain rule for continuous monotone functions, applied to
each summand of $T_n$, gives exactly
$$
              \tfrac1n\,\mathrm dT_n=P_n^*- B_n\nu
$$
on half-open intervals $(a,b]\subset (A,A+1]$.
The jumps in $T_n$ do not affect the continuous part since
$d$ is continuous. By (20),
$$
         \left|P_n^*((a,b])-\int_{(a,b]} B(t)\,d\nu(t)\right|
                           \le C e^{-cn}.                      \tag{23}
$$
In particular, at resolution $w$, a period $C_M\log(1/w)$
suffices to make the absolute error at most $w^M$ for any
fixed $M>0$. No effective numerical constant $C_M$ is supplied.
The factor $1/n$ is required because each starting point
was counted in the periodic sum. This identity uses the
[periodic-measure approach](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/periodic/README.md)
with the all-length exponential estimate here.
