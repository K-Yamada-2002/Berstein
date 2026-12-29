# A moving-ceiling cell-supremum smoothing estimate for safe word laws

Independent reconstruction of the additional maximal estimate in [the pinned owner draft](https://github.com/K-Yamada-2002/Berstein/blob/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-absolutely/diagonal.md). This proof is needed for lower, not merely upper, slopes. It imports [the word bounds (F)](../2026-12-29-periodic-normalization/foundation.md) and [the fixed finite smoothing (S) and interval estimates](../2026-12-29-ceiling-tangent/fixed-ceiling.md). All limiting pressures and densities cited there have separate proofs. We do not infer a moving-evaluation estimate by simply substituting a cap into a fixed-cap $L^1$ estimate.

## 1. End conditions and the finite smoothing input

Fix an integer $A\ge4$, heights $t\in[A,A+1]$, exponent $s(t)=d(t)>D=11/20$, maps $F_i(x)=1/(i+x)$ and scales $\ell_v=Q_v^{-2}$, with digits $1,\ldots,A$. For a word $v$ and two signs $\varepsilon_1,\varepsilon_2\in\{-,+\}$, let $V_l^{\varepsilon_1\varepsilon_2}(t)$ consist of length-$l$ words passing all height tests where each site's contribution from the unknown left and right exterior is respectively minimized or maximized according to the sign. Distinct sites may take separate extremizing exteriors. In particular $--$ is the original minimum-test family $V_l(t)$ and $++$ asks every site to be safe under all exteriors.

Let $\mu_{t,l}^{ab}$ place weight $\ell_v^{s(t)}$ at $x_v=F_v(0)$ for words in this family. They are positive restrictions of the minimum-test laws. Thus all the uniform upper mass/interval bounds of (F) and Section 1.1 of [fixed-ceiling.md](../2026-12-29-ceiling-tangent/fixed-ceiling.md#11-interval-mass-crossing-cuts-and-change-of-parameter) apply. The same one-site interval estimate holds for these extremal (not just minimal) heights: fix the outside fragments and view the remaining outward term as a fractional map of the adjacent segment with some terminal argument in $[0,1]$.

The following splitting rule is exact:
$$
  vz\in V_{|v|+|z|}^{ab}(t)
  \quad\Longrightarrow\quad
 v\in V_{|v|}^{a-}(t),\qquad z\in V_{|z|}^{-b}(t).
$$
Deleting an adjoining segment and replacing its contribution by a minimum cannot increase any old test; the far-end sign is unchanged. Also the $2b_0$-letter window across the join passes its $--$ test. Conversely, under the product weights of the two inherited word families, the total mass of pairs passing the short join test but failing the full $ab$ test is $O(b_0 2^{-Db_0/2})$. This is the same three-case interface estimate as for $--$. At a site far from the join, the sole new-end contribution changes from the minimizing completion by at most the cylinder diameter, independently of the inherited sign; at a site near the join the short-window minimum differs by at most $C2^{-b_0/2}$ from the full test. Sum the offending contribution on a long adjacent segment in its own block and use the extremal-height interval mass estimate above. The inherited word sets are not claimed factorial: for upper bounds on arbitrary subwords we always use factoriality of the enclosing $--$ family.

Therefore the finite smoothing (S) proved in the sibling package remains valid for arbitrary pairs of such end conditions and for prescribed prefixes/suffixes of the lengths stated there. Explicitly, at the first stop $p$, split $pv$ with inherited signs $a-$ on $p$, $-b$ on $v$, and retain only the short $--$ join test. Its error is the preceding bound. The law of the remaining $v$-word at fixed stop length and its prefix $j$ is again independent of $p$. All further interval mass bounds are upper bounds valid for arbitrary restrictions, so the slope-sum argument and the second-arm stop are unchanged. The finite estimate is thus
$$
 \|\psi_R*f_*\mu^1*g_*\mu^2\|_1\le C R^{-\eta},\qquad R=2^n,
                                                               \tag{S+}
$$
for any smooth compactly supported zero-integral kernel (or fixed bounded Schwartz family thereof), each $\mu^i$ a length-$5n$ law at one fixed cap with arbitrary inherited signs and prescribed suffix of length at most $n/2$. The maps $f,g:[0,1]\to\mathbb R$ have uniformly bounded first and second derivatives and absolute first derivative bounded away from zero. Translations are irrelevant. Prefix restrictions of sufficiently short length are also allowed, but not needed below. Applied to $\psi'$, this controls the spatial derivative of the smoothed density after multiplication by $R^{-1}$.

## 2. The estimate to be proved

Let $\pi:[0,1]\to[A,A+1]$ have a fixed bound on its Lipschitz constant. Fix $K<\infty$. Let $C$ range over the level-$n$ dyadic cells of $[0,1]$, $R=2^n$, and define
$$
 E_n(C)=
 \sup_{\substack{y\in C,\ |u-\pi(y)|\le K/R,\ u\in[A,A+1]\\
                  |\tau|\le K/R,\ M\ge16n}}
 \left| \psi_R*
       f_*\mu_{u,M}^{a_1 b_1}*g_*\mu_{u,M}^{a_2 b_2}(y-i+\tau)
       \right|.
$$
Here signs may differ on the two arms, $i$ is any fixed shift, $M$ is any integer of the indicated size. We prove
$$
             \boxed{\sum_C |C|E_n(C)\ll_K 2^{-\gamma n}}
                                                               \tag{M}
$$
for some $\gamma>0$ depending on the fixed derivative, alphabet and Lipschitz bounds, not on $i,M$, or the cap map within those bounds. The same convention of taking closed cells permits pointwise tests at addresses. No measurability of an uncountable supremum is needed: there are finitely many cell suprema.

## 3. Uniform positive approximation on each bin

Let $m=5n$, $L=M-m\ge11n$, $\kappa=\eta/(16(1+\log_2 A))$, $\epsilon=\kappa/8$, $b_0=\lfloor\kappa n\rfloor$, and $W=R^{-\epsilon}$. Widen constants to cover bounded $n$. Replacing each atom $f(x_{vz})$ by $f(x_v)$, for $|v|=m,|z|=L$, costs $O(R^2 2^{-m})$ in the convolution pointwise by the derivative supremum of the kernel, uniform map Lipschitz constant, and bounded masses; the same on the other arm.

Group consecutive dyadic cells into $O(W^{-1})$ bins of length at most $W$. On a bin $J$ take
$$
 t=\min(A+1,\sup_J\pi+C_\pi W),
$$
where the fixed constant $C_\pi$ is large enough to cover the permitted $K/R$ variation. Thus for all admissible $u,y$ in that bin, $0\le t-u\le C'W$. Constants are uniform and $2^{-b_0/2}\ll W$.

For an arm of signs $a,b$, after truncation its mass at prefix $v$ is
$$
 m_v(u)={\bf1}_{V_m^{a-}(u)}(v) w_u(v)
 \sum_{z\in V_L^{-b}(u)}w_u(z)(1+p_v x_z)^{-2s(u)}
                         {\bf1}_{V_M^{ab}(u)}(vz).
$$
Use the fixed-cap prefix weights $\omega_v={\bf1}_{V_m^{a-}(t)}(v) w_t(v)$, and denote the last $b_0$ letters of $v$ by $\sigma(v)$. Define
$$
 B_\sigma(u,L)=\sum_{z\in V_L^{-b}(u)}
     w_u(z)(1+p_\sigma x_z)^{-2s(u)}
          {\bf1}_{V_{2b_0}^{--}(u)}(\sigma z_{[1,b_0]}).
$$
Their values are uniformly bounded (F), even as $L$ becomes arbitrarily large. We show that there are simultaneous nonnegative error weights $e_v$, depending on the bin and its $t$ but neither on $u$ nor on $M$, satisfying
$$
 0\le m_v(u)\le C\omega_v,\qquad
 |m_v(u)-\omega_v B_{\sigma(v)}(u,L)|\le e_v,\qquad
 \sum_v e_v\ll nW^D.                                         \tag{P}
$$
This simultaneous positive majorant is the key improvement over a per-cap TV bound.

For lengths $\le m$, the exponent modulus (F) gives $1\le w_u(v)/w_t(v)\le1+C n W^D$ whenever compared, because the scale has exponential lower bound. We never compare exponents on the long suffix $z$. This proves the first bound in (P). Change the prefix weight to $w_t(v)$ and change the reversed fraction $p_v$ to $p_{\sigma(v)}$: the simultaneous error is at most $C(nW^D+2^{-b_0})\omega_v$. Dropping prefix membership at $u$ adds at most $C\omega_v$ on words whose $a-$ test fails at some site at $u$ but passes at $t$. That site's extremal height is in $[t-C'W,t]$, and the interval estimate on its longer arm makes the total weighted cost $O(nW^D)$.

For the remaining replacement of full compatibility by the short join, both pieces pass their inherited tests at $u$. Consider any failing site in the full word.

* In $v$, at distance $j\ge b_0/2$ from the join, its old $a-$ extremal height is in $[t-C''W,t]$ because the change is at most $C2^{-j}$; use the preceding prefix-exception sum.
* In $z$, at distance $j\ge b_0/2$, the $-b$ extremal test lies in $[u-C2^{-j},u]$. For every given $u,L$, its suffix weight is $O(2^{-Dj})$ by the interval estimate in the direction of the join; sum over $j$ to get $C2^{-Db_0/2}$. Use $C2^{-Db_0/2}\omega_v$ as the bound for every $u,L$. No union over arbitrary long newly allowed suffix words is needed.
* A site nearer the join has the short $--$ window minimum in $[t-C''W,t]$. Factor off $a'=z_{[1,b_0]}$, compare its exponent to $t$, and sum the remainder at $u$ by (F). A simultaneous bound is
$$
 C\omega_v\sum_{a'\in V_{b_0}(t)} w_t(a')
       {\bf1}_{\{\text{such a near position in }\sigma(v)a'\}} .
$$
After summing in $v$, split off its first $m-b_0$ letters using (F) and the upper product bound: $\sigma(v)\in V_{b_0}(t)$ by the factorial enclosing family. The tested window has a segment of length at least $b_0/2-O(1)$ away from the join inside the same half. Apply the interval estimate there and sum the other fragments by (F). The cost over $O(b_0)$ near sites is $O(b_0 W^D)$, since these fixed cap target intervals no longer depend on $u$.

Adding the error bounds proves (P) uniformly. This argument covers every sign choice and uses only finite marginal weights of the long suffix.

## 4. Sum the cell suprema

Apply (P) to the two arms separately, now pushing the errors and fixed prefix laws through $f,g$. The replacement error of the product convolution is bounded pointwise by
$$
 C\big(|\psi_R|*E_1*\omega_2+|\psi_R|*\omega_1*E_2\big)
$$
at the relevant shifted evaluation, where $E_j$ has weights $e_v$, $\omega_j$ weights $\omega_v$, and all these laws are fixed on the bin. This uses domination of both positive coefficient laws by $C\omega_j$.

We spell out the passage to cell suprema: for any $y,y'$ in the same cell and any allowed displacement $\tau$, the kernel value at $y-i+\tau-z$ is bounded by a uniform envelope $C' R(1+R|y'-i-z|)^{-10}$, since $|y-y'+\tau|\le (K+1)/R$. Thus the sum of cell lengths times suprema of the error is bounded by the integral on the bin using that envelope. For each atom of one error, the second law's atoms whose sums lie within distance $W$ of $J-i$ have mass $O(W^D)$, by the fixed-cap interval estimate and uniform derivative lower bound for its map. The kernel has bounded integral; all further atoms cost $O(R^{-3})$ by its tail (increase constants if the bin is near a fixed support edge). Therefore the total integrated error per bin is $O(nW^{2D}+R^{-3})$.

In the main approximation take the sum over the two length-$b_0$ suffixes. Dropping the nonnegative bounded $B_\sigma(u,L)$ coefficients after the triangle inequality leaves fixed functions
$$
  F_{\sigma,\sigma'}=(\psi_R)*f_*\omega^{\sigma}*g_*\omega^{\sigma'}
$$
where the two measures are prefix laws at the same $t$ with inherited signs and suffix restrictions. These restrictions have length less than $n/2$. Both $ \|F_{\sigma,\sigma'}\|_1$ and $R^{-1}\|F_{\sigma,\sigma'}'\|_1$ are $O(R^{-\eta})$ by (S+). On any interval $I$ of length $O(1/R)$,
$$
  \sup_I |F|\le |I|^{-1}\int_I |F|+\int_I |F'|.
$$
Apply this to each cell enlarged by $K/R$. The enlarged intervals overlap boundedly. Thus the sum of cell lengths times the shifted suprema for each suffix pair is at most $C_K R^{-\eta}$. There are at most $A^{2b_0}$ pairs, so this is $O_K(A^{2b_0}R^{-\eta})$ per bin.

Combine with the truncation error and the $O(1/W)$ bins:
$$
\sum_C |C| E_n(C)
 \ll_K R^2 2^{-m}+
 W^{-1}(nW^{2D}+R^{-3}+ A^{2b_0}R^{-\eta}).
$$
Since $D>1/2$ and $2\kappa\log_2 A+\epsilon<\eta/2$, this proves (M), for example with $\gamma=\epsilon(2D-1)/2>0$. The exponent may be qualitative; no effective minimum radius is needed later.

## Boundary of this proof

(M) also applies with constant $\pi$, no displacement, and any fixed $M\ge16n$. Its estimate is uniform in the marker maps arising from comparable-scale prefixes. In the next argument $++$ laws on the two arms vary with the left endpoint of each short height interval: this is exactly why the positive simultaneous approximation (P) and the cell suprema rather than merely fixed-cap smoothing are required. No claim about positivity of the infinite-parameter law follows from (M) alone.
