# From one flag to two-sided lower slopes and their inverse moments

Independent reconstruction of the lower-density stage of the pinned [lower.md](https://github.com/K-Yamada-2002/Berstein/blob/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-absolutely/lower.md) and [typical.md](https://github.com/K-Yamada-2002/Berstein/blob/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-absolutely/typical.md). Use [the maximal moving-cap estimate](maximal.md) and [the frequent marker flags](markers.md). The general word bounds, safe word supply, and pressure-dimension identification are those in [the independent foundation](../2026-12-29-periodic-normalization/foundation.md). No global positivity of a derivative, interiority, or lower equilibrium density is assumed in this proof.

Use $A=4$, $D=11/20$ and $\nu$ the Stieltjes measure of $d$. A flag cell $P=[a,a+h]\subset[4,5]$ comes with a fixed word $W=U^{\rm rev}iV$ with:
- $c h\le\ell_U,\ell_V\le C h$;
- for all exterior four-digit tails the marked central height lies in $[a+\delta_0 h,a+(1-\delta_0)h]$;
- every other site of $W$, for all such exteriors, lies below the minimum possible central height by $\delta_0 h$.

Here $c,C,\delta_0>0$ are fixed across flags, and $h$ is sufficiently small. The marker construction in [markers.md](markers.md#3-a-successful-path-yields-a-robust-marked-word) supplies exactly these requirements, even when the original maximum was tied. Set
$$
 \pi(y)=a+hy,\qquad
 F(x,z)=\frac{i+F_U(x)+F_V(z)-a}{h}=f(x)+g(z).
$$
The two maps meet the derivative hypotheses of the maximal proof uniformly, and their sum has uniformly bounded range on $[0,1]^2$. For true infinite exterior tails the range is inside $[\delta_0,1-\delta_0]$.

We will construct a closed set of surviving dyadic addresses in $P$ with fixed positive proportion of its length, and a rejection cost bound which is uniform over flags. At every surviving point $x$ we get
$$
 \min\{\nu([x-r,x]),\nu([x,x+r])\}
         \ge c' h^{2d(a)-1} r
       \quad(0<r\le c''h).                                    \tag{L1}
$$
The constants are uniform in marker cells. The bound controls every sufficiently small radius at a surviving point; positive measure of a good set at selected radii would not be sufficient for the later dimension argument.

## 1. A readable pressure contribution from two safe continuations

Let $\phi$ be smooth, compactly supported in $[-1,1]$, nonnegative with integral one. At integer $N$ let $\zeta=2^{-N}$, $M=16N$. For $u\in P$ let
$$
 \sigma_{u,M}=F_*(\mu_{u,M}^{++}\otimes\mu_{u,M}^{++}).
$$
If $u=\pi(y-2\zeta)$, $y\in[0,1]$, and the interval $[u,u+4h\zeta]$ stays in $P$, we claim for all sufficiently large $N$,
$$
  \nu([u,u+4h\zeta])
    \ge c_1 h^{2d(a)}\zeta\,(\phi_{2^N}*\sigma_{u,M})(y).
                                                               \tag{L2}
$$
The atom locations in the two finite word laws use their fractions with terminal argument zero. Select all pairs of $M$-letter safe words at $u$ whose scaled atom value is within $\zeta$ of $y$. Appending the two words outward to the original marker changes this truncated value by $O(2^{-M})$ in scaled height under any exterior completion in the four-letter alphabet, by the normalized derivative bounds and the prefix-cylinder bound. Hence the resulting marked height lies strictly in $(u,u+4h\zeta)$ for sufficiently large $N$. Every new noncentral site is $\le u$ by $++$ safety. Every old noncentral site is at most the old minimum central height minus $\delta_0 h$. If a selected pair exists, that minimum is at most $\pi(y+\zeta)+O(h2^{-M})$, so all old noncentral sites are also $\le u$ once $\zeta$ is small compared with $\delta_0$. The empty selection is trivial. This explicitly checks all positions for arbitrary four-letter exteriors.

Let $p_*$ be the sum of $\ell^{d(u)}$ over the resulting marked words. They have a fixed length $l$ and designated center offset; each pair is read uniquely from them. By the lower product bound, $\ell_W\asymp h^2$, and $\phi_{2^N}\le C/\zeta$, we have
$$
 p_*\ge c h^{2d(a)}\zeta\,(\phi_{2^N}*\sigma_{u,M})(y).
$$
Here $h^{2d(u)}\asymp h^{2d(a)}$ follows from the Hölder estimate (F) since $|u-a|\le h$. Indeed $|d(u)-d(a)|\,|\log h|\le C h^D|\log h|$, which is uniformly bounded. Conversely $p_*\le C h^{2d(a)}\zeta^D$ by the upper product bound and freezing one arm then using the interval-mass bound on the other, with its normalized derivative lower bound. The $M=16N$ scale is much finer than $\zeta$. Also $l=O(1+|\log h|+N)$ because the fixed marker arm scales are comparable with $h$. Consequently $p_*l\to0$ uniformly in $h\le h_0$ as $N\to\infty$. Uniformity in $h$ also follows directly from boundedness of $h^{2d(a)}|\log h|$ since $d(a)>D>0$.

Here is the pressure argument in detail. At exponent $d(u)$, concatenate arbitrarily many pairs of a nonempty safe word at $u$ and one selected marker. Complete both ends by all 2s. Every height is $\le u+4h\zeta$. The sites strictly above $u$ in this completion are **exactly** the marked centers; sites inside the backgrounds and every other marked-word site are $\le u$. The fixed center offset and marker length therefore determine both marker locations and all intervening backgrounds uniquely from the finite concatenated word. Thus neither different insertion counts nor different background lengths cause overcounting.

Use a length penalty $e^{-z k}$ for a word of length $k$. The length sum of all safe-at-$u$ words for sufficiently large fixed lengths is uniformly bounded below at exponent $d(u)$, by (F)'s safe supply. Their penalized series over nonempty lengths is therefore at least $c/z$ for small $z>0$. The penalized marker sum is $p_* e^{-zl}$. The lower product weight inequality at each join shows that the pressure generating series of the $u+4h\zeta$ shift at exponent $d(u)$ dominates the sum of positive powers of
$$
                   4^{-2d(u)}(c/z)p_*e^{-zl}.
$$
If $p_*>0$, take $z=c_2p_*$ with a sufficiently small fixed $c_2>0$. For large $N$ we have $p_*l\ll1$, so the expression exceeds one. Divergence then implies pressure at exponent $d(u)$ is at least $z$: otherwise some length would give a weighted sum times $e^{-z\,\mathrm{length}}$ below one, and submultiplicativity would make the generating series converge. The slope in the exponent parameter is bounded above by $\log C_A$ in magnitude using the exponential lower bound on cylinder scales, so the zero $d(u+4h\zeta)$ is at least $d(u)+c_3p_*$. This proves (L2), including the trivial $p_*=0$ case. Thus the lower estimate is proportional to the marker mass *without* a penalty by the full marker length.

## 2. A coarse lower signal that survives changes of cap

Choose a large fixed integer $n_0$ and $m_0=16n_0$. Let
$$
       g_0(y)=(\phi_{2^{n_0}}*\sigma_{a,m_0})(y).
$$
Its mass is uniformly bounded below by the safe word lower mass from (F). Its support lies in $[\delta_0/2,1-\delta_0/2]$ for large $n_0$: the truncated-word atom ranges differ from actual infinite-tail outputs by $O(2^{-m_0})$, and convolution encloses them by a distance $2^{-n_0}$.

The $L^p$ norms of $g_0$ are uniformly bounded for some $p>1$. Use the moving-maximal estimate (M) with constant cap-map $a$, fixed length $m_0$, and zero displacement, successively for $n\le n_0$. Then $m_0\ge16n$, and the zero-mean kernel $\psi=\phi-\phi_{1/2}$ has $L^1$ smoothing error $O(2^{-\gamma n})$, with sup norm $O(2^n)$. Interpolate for $1<p<1+\gamma$ and telescope from scale one. The coarse term is uniformly bounded; summing the interpolated errors gives the claim. It follows by Hölder's inequality and the mass lower bound that for fixed $c_3,c_4>0$
$$
                  |\{y:g_0(y)\ge 2c_3\}|\ge c_4.             \tag{L3}
$$
For example choose $2c_3$ below half the mass lower bound, then the integral on the complementary superlevel set is bounded below and its measure follows from $L^p$.

For every $u\in P$ and $N\ge4n_0$,
$$
(\phi_{2^{n_0}}*\sigma_{u,16N})(y)
             \ge c_5 g_0(y)-C_5 2^{-14n_0}.                  \tag{L4}
$$
To prove this use each safe-at-$a$ prefix of length $m_0$ as the beginning of an arbitrary safe-at-$u$ suffix of length $16N-m_0$, independently on both arms. The concatenations are safe at $u$ (every internal site of each separate word is safe under all exteriors), distinct pairs stay distinct, and their new prefix weight is at least half the old one once $h$ is sufficiently small given $n_0$, since $m_0|d(u)-d(a)|\le C m_0 h^D$. The remaining suffix weights have a uniformly positive total by (F) and the two joins cost bounded factors. By nonnegativity of the kernel one can restrict the positive measure to this collection. Atom displacement is at most $C2^{-m_0}$, and the derivative supremum of the scale-$2^{n_0}$ kernel is $O(2^{2n_0})$. The total weight is bounded uniformly (use (F) on the selected positive subfamily). These facts give the error and main term in (L4). In particular the lower comparison does **not** change exponents on the arbitrarily long suffix.

## 3. A nested dyadic rejection rule with uniform exponent

Use (M) on the normalized marker interval with signs $++$ on both arms, the maps $f,g$, cap map $\pi(y)=a+hy$, $K=5$, shift $i=0$, and $\psi=\phi-\phi_{1/2}$. For each level $n>n_0$ and closed cell $C$ use its supremum $E_n(C)$ there. Thus
$$
       \sum_C |C| E_n(C)\le C_6 2^{-\gamma n}.
$$
Choose $c_6>0$ so $\sum_{j\ge1} c_6 j^{-2}<c_3 c_5/4$. Call a cell bad at its own level $n>n_0$ if $E_n(C)>c_6/(n-n_0)^2$. Total lengths of such cells are $O((n-n_0)^2 2^{-\gamma n})$.

Put $l_0=4n_0$. At depth $l_0$ reject a cell unless $g_0\ge c_3$ throughout it and none of its ancestors from levels $n_0+1$ up to $l_0$ is bad. At subsequent levels reject each surviving address whose current cell is bad. Work with closed address cells (overlapping only at endpoints; any dyadic point may use either address). The unions of surviving cells at each depth are compact and nested.

At least $c_4/2$ of the initial unit length survives forever for sufficiently large $n_0$, uniformly over small marker cells. In fact $\|g_0'\|_\infty\ll2^{2n_0}$ by bounded masses; every $l_0$ cell meeting the set in (L3) passes the coarse test. The cumulative total bad lengths from $n_0+1$ on is $O(2^{-\gamma n_0})$ and can be made $<c_4/2$. Let $B$ denote first-rejected normalized address cells. They have disjoint interiors, so at exponent 1 their sum of lengths is at most $1-c_4/2$. The number of them at level $n>l_0$ is $O((n-n_0)^2 2^{(1-\gamma)n})$; the tail of $\sum_B |B|^s$ is uniformly summable for $s\in[1-\gamma/2,1]$. There are only finitely many possible initial-level cells and $l_0$ is fixed. Consequently there exist common constants $s_*<1,\theta_*<1$ (with $s_*>0$) such that
$$
                 \sum_B |B|^{s_*}\le\theta_* .                \tag{R}
$$
To justify the uniform choice, bound the difference between the sums at $s$ and 1 by the uniformly continuous geometric tail estimate plus the finite initial-level difference bounded by $2^{(1-s)l_0}-1$. Choose $s$ close enough to 1. Scaling to $P$ gives $\sum (|Q|/|P|)^{s_*}\le\theta_*$ over its first rejections $Q$. This stronger rejection cost, rather than merely a positive surviving fraction of each cell, is what will control both dimension and inverse moments across repeated trials.

## 4. All radii at a surviving point

Let $y_0$ have a surviving address, $N\ge l_0$, $\zeta=2^{-N}$. Apply (L2) at $y=y_0+2\zeta$ and $y=y_0-2\zeta$ respectively, so that the tested intervals are exactly $[\pi(y_0),\pi(y_0)+4h\zeta]$ and $[\pi(y_0)-4h\zeta,\pi(y_0)]$. The support bound for $g_0$, and the rejected coarse cells off that support, ensure these intervals are inside $P$ when $n_0$ is large. In the first use $u=\pi(y_0)$, in the second $u=\pi(y_0-4\zeta)$.

At the same $u,16N$ throughout, telescope the convolution from scale $2^{n_0}$ to $2^N$. Its coarse term is at least $c_5c_3-O(2^{-14n_0})-O(2^{-2n_0})$ by (L4) and the derivative bound on $g_0$ for the shift of evaluation by $2\zeta$. In every subsequent term $n\le N$ both the cap variation from $\pi(y_0)$ and the output displacement are at most $5/2^n$, since $h\le1$; the cell containing $y_0$ passed the corresponding supremum test, which was stated uniformly for every $M\ge16n$. The sum of these absolute errors is at most $c_3c_5/4$. Taking $n_0$ large proves a strictly positive lower bound $c_3 c_5/2$ for the convolution. Substitute into (L2) to obtain (L1) at both dyadic radii $4h2^{-N}$. For other smaller radii use the next lower dyadic radius and monotonicity of $\nu$, losing at most a factor two. Thus the result is genuinely pointwise at every surviving address, not a statement only at almost every point or one selected scale.

Writing
$$
 V(x)=\inf_{0<r\le r_0}
  \frac{\min(d(x+r)-d(x),d(x)-d(x-r))}{r},
$$
a never-rejected flag trial at $x$ therefore implies
$$
                       V(x)\ge c_7 |P|^2.                    \tag{L5}
$$
For radii at most $c''h$ use (L1) and $d(a)\le1$, so $h^{2d(a)-1}\ge h$ for $h\le1$. For larger radii use monotonicity from the radius $c''h$ and $r_0\le1$; its increment is at least $c h^{2d(a)}\ge c h^2$. This argument remains valid if $x\pm r$ leaves $P$; our original $r_0$ guarantees it stays in $(4,5)$.

## 5. Charging trial durations, then inverse moments

In each one of the three shifted grids of [markers.md](markers.md#4-many-flagged-ancestors-outside-a-low-dimensional-cover), start at the unit cells covering $J$. Along any address, wait for its first flag and apply the rejection rule to that cell. If it fails, restart waiting at its first rejected subcell, **including** a possible flag on that very restart cell. Ignore other flags during an active trial. Every failed trial has at least the fixed positive depth $l_0$. Waiting branches to disjoint first flagged cells whose total length is bounded by the available length.

For a cell $Q$ at completion of the $j$-th failed trial, let $T_Q$ be the total depth spent in the $j$ active trials, excluding waiting. By (R) and induction,
$$
                     \sum_Q |Q|2^{(1-s_*)T_Q}\le\theta_*^j    \tag{R2}
$$
in each unit root. Indeed a trial launched at $P$ contributes $\sum_Q(|Q|/|P|)2^{(1-s_*)l}\le\theta_*$, where $l$ is its relative rejection depth. Waiting has no exponential charge and no increase of total length. This is valid for arbitrary finite or infinite waiting times. All sums involve dyadic cells, not uncontrolled overlaps. Summing (R2) over positive completion counts $j$ gives a finite total.

Take $x\in M\cap J$ with no never-failing trial in any grid. Outside the limsup of the bad-prefix covers, the frequent flag estimate gives infinitely many depths $n=m(k_0+N)-6$ on one of the three grids with at least $\alpha n$ flags of depths $<n$ along the address. Every flag is charged to a depth in an active trial: a first flag launches at that depth, a flag during a trial is charged there, and at its completion the waiting restarts immediately so a flag there is not skipped. Let $Q$ be the completion of the last trial begun before depth $n$, on that address, and $l$ its absolute depth. It is finite because no trial survives forever. If $l\le n$, then $T_Q\ge\alpha n\ge\alpha l$; if $l>n$, all extra levels from $n$ to completion are active, so $T_Q\ge\alpha n+l-n\ge\alpha l$. As $n\to\infty$ through these depths the completions are infinitely many distinct ones; one finite completion cannot charge infinitely many flag depths. By (R2) the sum of $(1-\alpha(1-s_*))$-powers of lengths of all completions with $T_Q\ge\alpha l$ is finite. Their limsup therefore has Hausdorff dimension at most $1-\alpha(1-s_*)<1$. Adding the .97-dimensional bad-prefix limsup, the countable grid boundary set and singleton constant-4 exception gives
$$
            \dim_H\{x\in M\cap J:V(x)=0\}\le
            \sigma:=\max(.97,\,1-\alpha(1-s_*))<1,             \tag{I1}
$$
because by (L5) any never-failing trial gives positive $V$. Grid roots are only finitely many.

For the inverse moment, at **one** depth $n=m(k_0+N)-6$ test points with $V(x)<c_7\,2^{-2n}$. No flag trial launched before that depth in any grid can survive forever, by (L5), irrespective of what happens at later depths. If $x$ is not covered by the finite bad-prefix family at that depth, it has the $\alpha n$ flags in some grid. Charge these flags and complete the last trial begun before $n$, possibly at depth much larger than $n$. Its accumulated duration is $T_Q\ge\alpha n$. By summing (R2) over all completion numbers and using that duration bound, the combined Lebesgue length of such completion cells is at most
$$
 C\,2^{-\alpha(1-s_*)n}.
$$
The bad-prefix family contributes $O(2^{-.03 n})$; the fixed finite exceptions have length zero. Consequently
$$
 |\{x\in M\cap J:V(x)<c_7\,2^{-2n}\}|
                 \ll 2^{-(1-\sigma)n}.
$$
Monotonicity interpolates the discrete depths (their spacing $m$ is fixed, independent of $n$) and gives
$$
 |\{x\in M\cap J:V(x)<z\}|
           \ll z^{(1-\sigma)/2}\quad(0<z<1).
$$
Integrating the tail, or summing dyadic level sets, proves
$$
                \boxed{\int_{M\cap J} V(x)^{-q}\,dx<\infty
                   \quad(0<q<(1-\sigma)/2).}                \tag{I2}
$$
The zero set has measure zero by the same estimate (and (I1)). Borel measurability of $V$ follows by continuity of $d$ and taking the infimum over positive rational radii, approaching the endpoint $r_0$ from below if necessary. If a point has $V=0$, the integrand is interpreted as infinity.

The restriction to $M\cap J$ is intrinsic: it was used in the centered representations and hence in the initial successful-prefix accounting. Nothing in the rejection proof produces flags at a point of an actual open spectral gap.
