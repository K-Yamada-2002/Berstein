# Uniform smoothing after the change of scale

Let $\psi$ be smooth of compact support with integral zero,
and $\psi_R(t)=R\psi(Rt)$, $R=2^k$, $k\ge1$. We prove
$$
 \|\psi_R*M_r\|_{L^1[-2,2]}\ll R^{-\gamma}                       \tag{10}
$$
for some $\gamma>0$ independently of all small $r$. The
claim includes the spatial derivative kernel $\psi'$.
Constants may depend on the fixed kernel. By [(3)](reduction.md)
bounded $k$ causes no difficulty, using the same comparison
on any fixed larger multiple of $r$ if necessary.

## 1. Restricted end laws

Take $b$ near $q$ in $[4,5]$, and maps $f_1,f_2$ on
$[0,1]$ with uniform bounds on first and second derivatives
and on reciprocals of first derivatives. Let $\kappa_b^1$
and $\kappa_b^2$ be the two end laws restricted to prescribed
prefixes of length at most $\epsilon_0 k$, without any
renormalization. Then for fixed small enough $\epsilon_0>0$
and some $\eta>0$,
$$
           \|\psi_R*(f_1)_*\kappa_b^1*(f_2)_*\kappa_b^2\|_1
                    \ll R^{-\eta}.                             \tag{11}
$$
Indeed use the [open end estimate](../2026-12-28-periods/open.md#2-two-ends-of-arbitrarily-long-open-words)
with word length $5k$ and the first $2k$ digits, the other
end summed out. It compares these marginals with those of
$\mu_{b,5k}/a_b$ up to $O(e^{-ck})$ in total variation,
including after prefix restriction. Coupling equal initial
$2k$ letters costs an additional $O(R2^{-2k})$ in $L^1$
for translation of the kernel. The
[fixed-cap estimate with smooth maps](../2026-12-28-absolutely/smoothing.md#extensions-used-for-lower-estimates)
now applies. As in [the earlier restriction argument](../2026-12-28-ceiling/smoothing.md#2-a-fixed-ceiling-bound),
the first prefix restriction is on the initial stopped word
alone if $\epsilon_0$ is small enough. The second can only
decrease interval masses. Thus the exponent may be taken
independent of any further decrease of $\epsilon_0$.

## 2. The law at the common ceiling

First prove (10) with $N_r$ in place of $M_r$. When $k$
is large, convolution at a point of $[-2,2]$ uses only
values inside $[-3,3]$, so (5) of
[the reduction](reduction.md) applies. Use the first version
of [the truncation](guards.md#1-arbitrary-tail-length)
with $l=\lfloor\epsilon k\rfloor$. Replace $1_{\rm safe}$
by $J_{b,l}$ at $L^1$ cost $O(2^{-Dl})$ by (6) and the
bounded kernel norm. For each path the product
$(q+rZ_r)^{-2s_b}\Gamma_j^{-2s_b}$ is bounded Lipschitz
in the residual arguments, uniformly in the path. Replace
it by its value on each pair of $2l$-digit prefixes at
$L^1$ cost $O(2^{-2l})$ after summation. Keep the output
argument $Z_r$ in the kernel unchanged.

All tests $L_j,J_{b,l}$ are now constant on each of at
most $4^{4l}$ prefix pairs. Each gives a convolution as in
(11) by the derivative bounds for $Z_r$ and its decomposition
as a sum of functions of the two arguments. The restriction
on the kernel arguments is only on the output of the
convolution. For bounding it by (11) integrate on the full
line. The prefactors of all paths sum to a bounded quantity
after taking absolute values. With $2\epsilon<\epsilon_0$
and $4\epsilon\log_2 4<\eta/2$ this gives
$$
         \|\psi_R*N_r\|_{L^1[-2,2]}
                \ll 2^{-Dl}+2^{-2l}+4^{4l}R^{-\eta}
                \ll R^{-\gamma_0}.                            \tag{12}
$$
In particular $k$ need not be bounded in terms of $r$.

## 3. Transfer to variation

From (3), the left side of (10) is bounded by
$C(R^{-\gamma_0}+r^c)$, for a fixed $c>0$. Independently,
the [global translation modulus for variation](../2026-12-28-ceiling/smoothing.md#4-densities-and-moduli)
and zero integral give the bound
$$
                    C r^{-P}(R/r)^{-\gamma_1}
                            \le C r^{-P}R^{-\gamma_1}.
$$
Indeed rescaling back to physical coordinates uses the
kernel at frequency $R/r$, with the $L^1$ norm multiplied
by $r^{-P}$. For the error term use
$\min(r^c,r^{-P}R^{-\gamma_1})
       \le R^{-\gamma_1 c/(P+c)}$.
This proves (10).
