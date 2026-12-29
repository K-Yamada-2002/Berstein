# Fixed-ceiling total variation and end-law smoothing

Independent reconstruction of the analytic part of the pinned [ceiling proposal](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-ceiling), including the finite smoothing in [absolutely](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-absolutely). This file isolates which spectral results are needed; in particular it is not a proof of the separate [periodic normalization theorem](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-periods).

## Inputs

Fix an integer $A\ge4$, the alphabet $1,\ldots,A$, and parameter $t\in[A,A+1]$. Let $X_t$ be the bilateral shift with every Perron height at most $t$; no digit greater than $A$ can occur in it. Let $s(t)=d(t)$ denote the dimension of its one-sided projection. Put $D=11/20$. For a finite word $v$, write
$$
F_v=F_{v_1}\circ\cdots\circ F_{v_m},\quad F_i(x)=1/(i+x),\quad
x_v=F_v(0),\quad p_v=x_{v^{\rm rev}},\quad \ell_v=Q_v^{-2}.
$$
Here $Q_v$ is the continuant, and $\ell_\emptyset=1$. Direct matrix multiplication gives
$$
|F_v'(z)|=\ell_v(1+p_v z)^{-2},\qquad
\ell_{uv}=\ell_u\ell_v(1+p_u x_v)^{-2}.
$$
In particular $\ell_{uv}\le\ell_u\ell_v$ and $\ell_{uv}\ge\ell_u\ell_v/4$. With $C_A=(A+1)^2$, $C_A^{-|v|}\le\ell_v\le2^{1-|v|}$. Reversal preserves $\ell_v$.

Use the factorial family $\mathcal V_m(t)$ of words of length $m$ whose height at *every* site admits a completion with height at most $t$ at that site, allowing distinct minimizing exteriors at distinct sites. Use weight $w_t(v)=\ell_v^{s(t)}$. Let $\mathcal W_m(t)$ be the language of actual $X_t$ words. Then $\mathcal W_m\subset\mathcal V_m$. The input results are:

* (W) $s(t)>D$, $s$ continuous and nondecreasing, and for every $m$ the actual language has total weight at least one. The length sums on $\mathcal V_m$ and the scale-bin sums on $\{v\in\mathcal V : h/2<\ell_v\le h\}$ are uniformly bounded in $m,t,h$. The alphabet, not a larger unconstrained language, is used for both the minima and the pressure zero. These are the content of the uniform word bound input. The exponent $D$ is strictly below all $s(t)$.
* (P) For periods $W$ of every integer length $n$, denote the greatest height by $H(W)$ and the negative logarithm of the derivative of $F_W$ at its periodic fixed point by $\lambda(W)$. Count words with specified origins, not only primitive orbits. Define the finite measure $\omega_{t,n}$ on these words by weight $e^{-s(t)\lambda(W)}$ on $H(W)\le t$. Its total mass is $T_n(t)=1+O(e^{-cn})$, and $n^{-1}\sum_{H(W)\le t}\lambda(W)e^{-s(t)\lambda(W)}=B(t)+O(e^{-cn})$, uniformly in $t$. It converges in total variation on any $m$ consecutive digits to the marginals of a shift-invariant probability $\omega_t$ on $X_t$ with error $O(e^{-c(n-m)})$. No assertion about total variation on infinite tails is included.
* (O) The measure of open words with weights $w_t(v)$ on $\mathcal V_n(t)$, projected onto the first $m$ digits and the reversed last $m$ digits, differs by $O(e^{-c(n-2m)})$ in total variation from $a_t\kappa_t^{(m)}\otimes\kappa_t^{(m)}$ for $2m\le n$. Here $\kappa_t$ is a probability on one-sided words, $1\le a_t\le C$. This input is used only in the end-law part and subsequent tangent result, not in the marked-site comparison itself.

Constants in the input estimates may depend on $A$ but are uniform in the indicated parameters. The independent sibling proofs establish (W) in [foundation.md](../2026-12-29-periodic-normalization/foundation.md) (F), (P) in [circular.md](../2026-12-29-periodic-normalization/circular.md#3-the-stationary-law-and-dependence-on-cap) (P5)–(P8), and (O) in [operators.md](../2026-12-29-periodic-normalization/operators.md#4-arbitrary-long-unperturbed-end-blocks) (O5). The rest of this file is a proof using exactly these inputs.

Let $\nu$ be the Stieltjes measure of $d$ on $[A,A+1]$, $\rho_t=(h_0)_*\omega_t$, and $\sigma=B\nu$. Total variation is the mass of the absolute variation measure.

## 1. Finite-word consequences

### 1.1 Interval mass, crossing cuts, and change of parameter

For $h\ge2^{1-m}$, under $w_t$ the mass of $\{v\in\mathcal V_m(t):F_v(z_v)\in J\}$ is $O(h^{s(t)})$ for any interval $J$ of length $h$, even with arbitrary $z_v\in[0,1]$ depending on the word. Indeed stop at the first prefix $p$ with $\ell_p\le h$. It exists by the length bound. The prefix-free images $F_p([0,1])$ have disjoint interiors and lengths between $h/(4C_A)$ and $h$, so only boundedly many meet $J$. For each prefix the sum over continuations is at most $C\ell_p^{s(t)}$ by factoriality and (W). Reversal has the same bound. The argument is unchanged by imposing an arbitrary subset constraint.

Fixing letters outside one adjacent segment of length $j$ and summing that segment first gives the same interval bound on a site's outward term at resolution $h\ge 2^{1-j}$. In products of several lengths split at the ends of the adjacent segment; use the lower product identity for a bounded number of cuts and factoriality and (W) on the outside pieces. Thus no independence between the digits within an exterior is used.

For later smoothing, consider two independently weighted words $p,v$ of lengths at least $B_0$. The total product mass of pairs which pass both individual minimal tests and the minimal test on the $2B_0$-letter window about their join, but fail the joint test on $pv$, is $O(B_0 2^{-DB_0/2})$. To see this, a violating site at distance $j\ge B_0/2$ from the join had original minimum within $C2^{-j}$ of $t$; its first $j$ letters toward the join can be summed by the interval estimate. Sum geometrically over $j$. A violating site nearer the join had the minimum in the short test within $C2^{-B_0/2}$ of $t$, and at least $B_0/2-O(1)$ intervening letters on either side in that short window. Choose the side away from the join inside its own block, split as above and sum. There are $O(B_0)$ candidates of this kind. The estimate remains valid when further restricting the independent-word subset; the difference is an upper bound on a positive product measure.

For $a<b$, $w=b-a$ sufficiently small, choose $M\asymp\log(e/w)$ with $2^{2-M}\le w$. Let $\mu_{b,M}$ have mass $w_b(v)$ at $x_v$ for $v\in\mathcal V_M(b)$. Define
$$
P_w=\sum_{i=3}^A (\mu_{b,M}*\mu_{b,M})([b-i-2w,b-i+2w]).
$$
The one-arm interval estimate gives $P_w\le C w^{s(b)}$. To bound $\Delta=s(b)-s(a)$, sum actual words of length $k>2M$ at exponent $s(b)$ using (W)'s lower bound. Select one actual bilateral extension for each word. If such an extension has a height above $a$ at an internal site at distance $M$ from both ends, its adjacent arms (cut at exactly $M$ digits) fall into the expression for $P_w$. Sum by submultiplicativity and the length bounds on the remaining pieces. Otherwise the inner $k-2M$ letters pass every minimal test at $a$, with total weight at exponent $s(b)$ bounded by $C2^{(1-k+2M)\Delta}$. This proves
$$
1\le C_1 k P_w+C_2 2^{(1-k+2M)\Delta}.
$$
If $P_w=0$, send $k$ to infinity. Otherwise take $k=\lfloor(2C_1P_w)^{-1}\rfloor$ (larger than $4M$ for sufficiently small $w$), obtaining $\Delta\le C P_w$. In particular
$$
0\le\Delta\le C w^{s(b)}\le Cw^D. \tag{W1}
$$
This deduction did not require independently chosen arms to be splicable.

### 1.2 Concentration of derivative slopes

Let $R=2^n$, $c_A=\lceil\log_2 C_A\rceil$ and $\beta=(10000c_A)^{-1}$. For $l\ge n/(2c_A)$ and $1\le H\le R^{2\beta}$, the positive distribution of
$$
-\log |F_p'(z)|=2\log Q_p+2\log(1+p_p z)
$$
over $p\in\mathcal V_l(t)$ with weights $w_t(p)$, for any fixed $z\in[0,1]$, has mass $O(1/H)$ in every interval of length $1/H$. This is the useful part of the oscillation estimate; it also holds after any positive restriction on $p$.

Here is a direct proof. Split the $l$ letters into 64 triples $U_i,V_i,W_i$ of nearly equal lengths, each at least $m=\lfloor l/192\rfloor$. For large $n$, $m\ge n/(500c_A)$. Dominate the original positive law by independent block weights, using factoriality and submultiplicativity; their total mass is bounded by a constant (there are exactly 192 blocks). Expand the log-continuant identity at each successive join. Replacing the reversed fraction of the accumulated prefix by that of its last block changes every term by $O(2^{-m})$ because the corresponding reversed words agree in at least $m$ initial digits. The same applies to the terminal correction. Conditional on all the $W_i$, the approximation is a constant plus a sum of 64 independent terms
$$
f_i(U_i)+g_i(V_i)+2\log(1+p_{U_i}x_{V_i}).
$$
The functions $f_i,g_i$ may depend on the fixed neighbors, but their separate phases are harmless. At frequency $1\le|\tau|\le H$, absorb these phases into complex measures on $p_{U_i},x_{V_i}$ whose total variations obey the interval bounds of Section 1.1. Smooth them at scale $\varepsilon_\tau=|\tau|^{-1-1/40}$, which is at least $2^{1-m}$ for large $n$. The smoothing costs $O(|\tau|\varepsilon_\tau)$ in the mixed phase integral by its uniform Lipschitz bound. Each smoothed density has bounded $L^1$ norm and supremum $O(\varepsilon_\tau^{D-1})$, hence $L^2$ norm $O(\varepsilon_\tau^{(D-1)/2})$.

The kernel $\exp(2i\tau\log(1+xy))$ with smooth cutoff on a small neighborhood of $[0,1]^2$ has $L^2$ operator norm $O(|\tau|^{-1/2})$. Indeed the product kernel with its adjoint has phase derivative in $y$
$$
\frac{2(x-x')}{(1+xy)(1+x'y)}.
$$
Its denominator is uniformly bounded above and below on the cutoff support. Two integrations by parts outside $|\tau(x-x')|\le1$, with the trivial bound inside, give $O((1+|\tau||x-x'|)^{-2})$ for that product kernel. Schur's test and taking the square root prove the claim. The mixed integral is therefore $O(|\tau|^{-1/2}\varepsilon_\tau^{D-1}+|\tau|\varepsilon_\tau)=O(|\tau|^{-1/40})$; explicitly $1/2-(1+1/40)(1-D)=31/800>1/40$.

Multiplying 64 independent factors and summing all fixed blocks gives characteristic function $O((1+|\tau|)^{-64/40})$ for the approximating independent law throughout $|\tau|\le H$. This is integrable uniformly. The discarded variable error is $O(2^{-m})=o(1/H)$, so enlarge the target interval by a fixed factor. A translated and rescaled nonnegative squared sinc function majorizes its indicator with Fourier support in $[-H,H]$. Fourier inversion yields $O(1/H)$, uniformly. This use of cancellation is only for the independent majorant law, not for an arbitrary subset.

On signed slopes $F'_p(z)/\delta$ in any fixed range $0<c_1\le |F'_p(z)|/\delta\le c_2$, apply the logarithmic statement separately on signs. It also applies to $(f\circ F_p)'(z)/\delta$ for any $C^2$ map $f$ with bounded first/second derivatives and absolute first derivative bounded below uniformly. The extra log term differs by $O(2^{-m})$ from a function of the first $U_1$ alone and can be absorbed into that separate phase. Translations of $f$ are immaterial.

## 2. Uniform finite-frequency smoothing

Write $k_R(x)=R k(Rx)$ for any kernel dilation. For a fixed bounded Schwartz family of zero-integral kernels $\psi$, we prove that some $\eta>0$ satisfies
$$
\|\psi_R*f_*\mu^1*g_*\mu^2\|_1\le C R^{-\eta},\qquad R=2^n,       \tag{S}
$$
where each $\mu^i$ is the length-$5n$ word law at the same $t$, optionally restricted by prescribed initial and final letters of lengths $\le \epsilon_0 n$ and $\le n/2$ respectively. Here $\epsilon_0>0$ is sufficiently small. The maps $f,g$ may be as in Section 1.2, with uniform derivative bounds. Unrestricted words are included. No Gibbs or infinite-tail independence is assumed in (S).

### 2.1 Slope averaging

Suppose $P,Q$ are positive bounded-mass measures supported in a fixed compact interval and both have mass $O(h^D)$ on intervals of length $h\ge1/T$, $T\ge1$. Define $N(a)=\|\psi_T*(a\cdot)_*P*Q\|_1$ for $a$ in a fixed bounded range. It is $O(1)$ and $O(T)$-Lipschitz: use kernel translation by $(a-a')x$ and $\|\psi_T'\|_1=O(T)$. We claim
$$
\int_{-C_0}^{C_0} N(a)\,da\ll T^{1/2-D}.                       \tag{S1}
$$
At frequencies $|\xi|\le C H$ for $1\le H\le T$, the Gaussian Fourier majorant gives $\int_{-CH}^{CH}|\widehat P(\xi)|^2d\xi\ll H^{1-D}$. In physical space its kernel is $O(H e^{-cH^2|x-y|^2})$ and the bound follows by summing intervals of length $1/H$. Similarly for $Q$. For $H\ge T$, the same argument gives $O(H T^{-D})$ using only the available interval bound at $1/T$. At a frequency $|\xi|\asymp H$, integrating $\left|\widehat P(a\xi)\right|^2$ over the bounded $a$ range costs respectively $O(H^{-D})$ or $O(T^{-D})$.

For each dyadic band $1\le H\le T$, Plancherel and $\widehat\psi(0)=0$ bound the averaged squared $L^2$ norm contribution by $O((H/T)^2 H^{1-2D})$. The unit-frequency ball costs $O(T^{-2})$. For $H\ge T$ it costs $O((T/H)^4 H T^{-2D})$ by Schwartz decay. Summing both directions yields $O(T^{1-2D})$. Outside a sufficiently large fixed output interval the $L^1$ tail is $O(T^{-2})$ by compact support of the input measures and Schwartz decay of the kernel. Cauchy--Schwarz first on that output interval and then over the bounded $a$ range proves (S1). This extends the annular Fourier argument to every smooth compactly supported zero-mean kernel, and to its spatial derivative if the kernel has integral zero.

### 2.2 Stops and linearization

Use
$$
\delta_0=R^{-1+\beta},\qquad \rho_0=R^{-2\beta/3},\qquad
T=R\delta_0\rho_0=R^{\beta/3},\qquad
B_0=\lfloor \beta n/(8c_A)\rfloor.
$$
Stop the first word at its first prefix $p$ of scale $\ell_p\le\delta_0$. Then $\delta_0/C_A<\ell_p\le\delta_0$ and $n/(2c_A)\le l=|p|\le n+2$ for large $n$. At fixed $l$ split the remaining word $v$. The initial restriction only selects $p$ if $\epsilon_0<1/(4c_A)$; the final restriction selects $v$. Replace $pv\in\mathcal V_{5n}(t)$ by $p,v$ individually passing and the $2B_0$-letter short join test. Section 1.1 bounds the weighted error $O(B_0 2^{-D B_0/2})$. The error is an $L^1$ error after convolution by the uniformly bounded kernel norm and other mass.

Now stop $v$ at its first prefix $j$ with scale $\le \rho_0$; its length exceeds $B_0$ for large $n$ by the lower scale bound. Thus the join test depends only on $p,j$. Replace the factor $(1+p_p x_v)^{-2s(t)}$ in $\ell_{pv}^{s(t)}$ by its value at $x_j$, costing $O(\rho_0)$. For each fixed $l,j$ let $P$ be the law of $(x_v-x_j)/\rho_0$ with weights $w_t(v)/w_t(j)$ over the permitted individual $v$ with prefix $j$, retaining its suffix test but not the join test. Its support is bounded, and the uniform interval mass hypothesis of (S1) follows from Section 1.1 and the uniformly bi-Lipschitz map $(F_j(x)-x_j)/\rho_0$. In fact the remaining length is at least $2n$ for large $n$ and the word weights are bounded by the suffix weights after division by $w_t(j)$. Crucially this law is independent of $p$.

On the second arm stop at a prefix $k$ of scale at most $\delta_0\rho_0$, and take its displacement law $Q$ divided in scale by $\delta_0\rho_0$ and in weights by $w_t(k)$. If applying $g$, use the displacement from $g(x_k)$ instead. The concentration proof is the same, and all its restrictions merely decrease a positive measure. Both sums of stop weights are bounded by (W)'s scale-bin bound because their scales lie between the stop scale and that scale divided by $C_A$.

For each $p,j,k$, linearize the first arm:
$$
f(F_p(x_v))=f(F_p(x_j))+\rho_0(f\circ F_p)'(x_j) Z
             +O(\delta_0\rho_0^2),\qquad Z=(x_v-x_j)/\rho_0.
$$
This follows from $(f\circ F_p)''=O(\ell_p)$ uniformly. Changing the kernel by this error costs $O(R\delta_0\rho_0^2)=O(T\rho_0)$ after summation. Translate by the fixed centers and rescale by $\delta_0\rho_0$ within each $L^1$ norm. The resulting bound, for each triple with its original weight factor, is $N((f\circ F_p)'(x_j)/\delta_0)$. The remaining ratio factor and the short-join indicator are bounded nonnegative constants given $p,j$, and may be omitted when bounding the sum.

The slopes lie in a fixed compact absolute range away from zero. At fixed $l,j,k$, subdivide their signed range into cells of width $T^{-2}$. Section 1.2 with $H=T^2$ bounds the $p$-weight in each cell by $CT^{-2}$. The slope-average Lipschitz property bounds the cell supremum of $N$ by its mean plus $O(T^{-1})$. Hence by (S1)
$$
\sum_p w_t(p)N((f\circ F_p)'(x_j)/\delta_0)
       \ll \int_{-C_0}^{C_0}N(a)\,da+T^{-1}
       \ll T^{1/2-D}+T^{-1}.
$$
Sum the remaining stop weights, then the $O(n)$ possible $l$, to get
$$
Cn\big(B_0 2^{-DB_0/2}+\rho_0+T\rho_0+T^{1/2-D}+T^{-1}\big)
       \ll R^{-\eta}
$$
for instance with $\eta=\beta/(128c_A)$. Both $D\beta/(16c_A)>\eta$ and $\beta(D-1/2)/3>\eta$. This proves (S); bounded $n$ are absorbed into the constant. No smoothness is required of prefix/suffix selection because the estimates use positive restrictions rather than oscillatory cancellation on restricted sets.

## 3. The maximum law and the marked-site law on one window

Let
$$
\rho_{b,n}=\sum_{H(W)\le b}e^{-s(b)\lambda(W)}\delta_{h_0(\bar W)},\qquad
P_n^*=\frac1n\sum_{A<H(W)\le A+1}e^{-s(H(W))\lambda(W)}\delta_{H(W)}.
$$
There is an exponential interval discrepancy
$$
\sup_J|(P_n^*-\sigma)(J)|\ll e^{-cn}.                           \tag{M1}
$$
Indeed $T_n(t)=\sum_{H(W)\le t}e^{-s(t)\lambda(W)}$ is a sum of weighted step functions times a continuous function of bounded variation. The Stieltjes product/chain rule on $(A,A+1]$ gives
$$
\frac1n\,dT_n=P_n^*-B_n\nu,\quad
 B_n(t)=\frac1n\sum_{H(W)\le t}\lambda(W)e^{-s(t)\lambda(W)}.
$$
Use (P) and bounded total variation of $\nu$; integrating over half-open intervals gives (M1), and others follow by limits because $\nu$ has no atoms. The factor $1/n$ is essential because every specified origin was counted.

Fix $I=(a,b]$ with $w=b-a$ and $s=s(b)$. Suppose $n\ge C_1\log(e/w)$ and $nw^D\le1$. We prove
$$
\|P_n^*|_I-\rho_{b,n}|_I\|_{\rm TV}\ll n w^{2s}.               \tag{M2}
$$

For a single high site, cut a long adjacent fragment of $\lfloor n/5\rfloor$ letters. Weight a rotation of the period by at most $\ell_W^s$ and split into a bounded number of independently weighted fragments, using actual language containment in $\mathcal V(b)$. By Section 1.1, the mass of $h_0\in I$ is $O(w^s)$, truncating the fragment at its distal end at error $O(2^{-n/5})$.

For *any* second site, choose the shorter arc between the two sites (rotate and interchange their names if necessary) as the inside arc. Fix its two digits $i,k$ and intermediate word $V$. Both digits are at least 3 when both heights are in $I$, since digits 1 and 2 have height strictly below 4. The two fractional outward arms into the longer arc are $x,z$, and the heights are exactly
$$
i+x+F_{Vk}(z),\qquad k+z+F_{V^{\rm rev}i}(x).
$$
The cross maps have derivative magnitude at most $1/9$ (their continuants are at least 3). If $(x,z),(x',z')$ satisfy both conditions, then
$$
\max(|x-x'|,|z-z'|)\le w+\tfrac19\max(|x-x'|,|z-z'|).
$$
Thus each coordinate lies in an interval of length at most $9w/8$ determined by the fixed inside word and site digits, no assumption about nonadjacency or primitive periods needed. The two initial fragments $\lfloor n/5\rfloor$ into the longer arc are disjoint and give approximants to these coordinates to error $O(2^{-n/5})$. Sum the two interval tests independently at cost $O(w^{2s})$, then sum the intervening fixed word and middle remainder by (W), using a bounded number of weight factors. This is a uniform $O(w^{2s})$ bound for the measure of two specified high sites in a period satisfying $H\le b$.

With common weight exponent $s$, compare the maximum and designated-site laws on $I$. By rotation invariance their contributions coincide on words having exactly one site in $I$ and $H\le b$: the $1/n$ factor averages all positions and their unique site is the maximum. Words having at least two sites in $I$ cost $O(nw^{2s})$ in the site law by summing the preceding bound over all second sites. Their maximum-law mass is no bigger, by the same rotation average. On $H\in I$ restoring the varying exponent $s(H)$ in the maximum law costs relative $O(nw^s)$ by (W1), since $\lambda(W)\le2n\log(A+1)$ and $nw^D\le1$. Its original total mass is at most the single-site mass $O(w^s)$. This proves (M2), including arbitrary Borel tests rather than just interval discrepancy.

## 4. Smoothing the limiting measures

For a fixed smooth compactly supported kernel $\phi$, and $R\ge1$, we have
$$
\|\phi_R*(\rho_t-\rho_{t,n})\|_1+
  \|\phi_R*(\sigma-P_n^*)\|_1\ll (1+R)e^{-cn}.                 \tag{C1}
$$
For the first term use (P) on $2\lfloor n/4\rfloor+1$ central digits, and the uniform CF truncation error for the height. Cost of translating the kernel is bounded by $O(R)$ times that error. For the second use integration by parts against the cumulative function difference in (M1). Its supremum is exponentially small, and the convolved measure is supported on a fixed bounded interval; restrict the convolution integral to an enlarged bounded interval even if the cumulative function is constant rather than zero beyond the right endpoint. The kernel derivative has $L^1$ norm $O(R)$. This proves (C1). Also $\rho_t(J)\le C |J|^{s(t)}$ by the one-arm interval estimate above and weak convergence; for $\rho_{t,n}$ the same holds for $|J|\ge C2^{-n/5}$.

We prove a power band estimate for every smooth compactly supported zero-mean $\psi$:
$$
\sup_t\|\psi_R*\rho_t\|_1+\|\psi_R*\sigma\|_1\ll R^{-\gamma},
        \qquad R=2^n,\quad\gamma>0.                           \tag{C2}
$$
Write the cyclic length $N$ word, starting at the marked center, as the three blocks $U^{\rm rev},V,W$ and center digit $i$, where $|U|=|V|=5n$ and $|W|=N-10n-1$. Take $N=\lceil C_2 n\rceil$ at a sufficiently large constant.

In the periodic law, replace its height by $i+x_U+x_V$, costing $O(R2^{-5n})$ under convolution. We compare the remaining periodic constraints and normalized weight to product laws on the three individually passing blocks. Each true period passes those tests. Additionally require the minimal tests on the last $a_0$ letters before and first $a_0$ after each remote join, and the $2a_0+1$ letters around $i$, with $a_0=\lfloor\epsilon n\rfloor$, $\epsilon>0$ sufficiently small. All these tests use only block ends. A failing actual site that passed these minima is either farther than $a_0/2$ from the ends of its own block (test its original minimum), or closer to one join including the center (test its short-window minimum). Its minimum in the chosen test lies within $C2^{-a_0/2}$ of the ceiling. Sum a site contribution by the one-arm interval bound on a segment at least $a_0/2-O(1)$ in the appropriate block; there are $O(N)$ sites. Thus the total product-mass error is $O(N2^{-Da_0/2})$. This is a cyclic use of the interface argument, valid also when the inspected site is next to $i$.

The ratio of the cyclic weight to the product block weights is bounded, and differs by $O(2^{-a_0})$ from a function only of $i$ and the two ends of each block. Indeed the cyclic derivative is the product of each block's derivative evaluated at the infinite following continuation. Its normalized factor $(1+p_v x)^{-2s(t)}$ depends to this precision only on the reversed final $a_0$ digits of that block and the beginning of the next block or the fixed center digit. For the single digit the corresponding factor is $(i+x_V)^{-2s(t)}$. Truncating these arguments costs the stated error uniformly.

All remaining tests and the weight factor now depend only on block ends. Sum out $W$, then split by $i$ and the two ends of $U,V$, at most $A^{4a_0+1}$ terms. Each term is a bounded scalar times a convolution of two length-$5n$ laws restricted by one prefix and one suffix, with a fixed translation. Estimate (S) controls each. Since the prefix length $a_0$ is less than the initial stopping length in (S), no extra dependence on the free first-side slope is introduced. Choose $\epsilon$ so small that $4\epsilon\log_2 A<\eta/2$. Combining errors proves $\|\psi_R*\rho_{t,N}\|_1\ll R^{-\gamma_0}$ uniformly in $t$ for some $\gamma_0>0$. Increasing $C_2$ to make (C1) negligible proves the first half of (C2).

For the maximum law partition $(A,A+1]$ into half-open intervals with lengths comparable to $W_0=R^{-\theta}$ for small fixed $\theta>0$. On each such interval $I$ with upper end $b$, replace $P_N^*|_I$ by $\rho_{b,N}|_I$ using (M2). Summing costs $O(N W_0^{2D-1})$ because $s(b)\ge D$ and there are $O(1/W_0)$ bins; $N W_0^D\to0$. Take $\theta$ sufficiently small that the lower bound on $N$ is valid. The norm for the restriction of $\rho_{b,N}$ differs from the unrestricted bound only by an endpoint term $O(R^{-D})$: outside the kernel-radius neighborhoods of both endpoints the convolution of the restriction is either the unrestricted one or zero, and inside these neighborhoods use the one-arm mass bound on neighborhoods twice as large. Enlarge $C_2$ for that interval bound at scale $1/R$. Thus the total cost is at most
$$
 C(NW_0^{2D-1}+W_0^{-1}(R^{-\gamma_0}+R^{-D})).
$$
Choose $0<\theta<\min(\gamma_0,D)/2$ and note $2D>1$. Apply (C1) to prove (C2). This proof compares the maximum with a site separately on each bin of heights; it never conditions the two-arm smoothing directly on a moving maximum.

## 5. Densities, uniform TV law, and plateau criterion

Take a smooth nonnegative compactly supported approximate identity kernel $\phi$ of integral 1. Differences between dyadic smoothings are $\psi_{2^n}*\xi$ with $\psi=\phi-\phi_{1/2}$ up to the initial convention, for $\xi=\rho_t,\sigma$. Their supremum norms are $O(2^n)$ by bounded masses; their $L^1$ norms are $O(2^{-\gamma n})$ by (C2). Interpolate: for any $1<p<1+\gamma$ they are $O(2^{-c_p n})$ in $L^p$. The sum is convergent in both $L^1$ and $L^p$ uniformly; the weak limit identifies the actual measure. Thus $\rho_t,\sigma$ have densities with uniformly bounded $L^p$ norms and the error of smoothing at $R$ dyadic is $O(R^{-c_p})$ in these norms. Approximating the density at $R\asymp |h|^{-1/3}$ and using the derivative supremum bound $O(R^2)$ on the smoothing yields translation moduli of positive power in $L^1$ and $L^p$. These estimates extend from dyadic $R$ to all $R\ge1$: write $R=u2^n$, $1\le u\le2$, and use the bounded rescaled test family in the kernel proof, or integrate the translation modulus against a fixed compactly supported smooth kernel. This extension is needed at the physical frequency $R/r$ for the tangent result.

We record the variation with threshold. For two finite period measures at $a,b$ and difference $\Delta=s(b)-s(a)$, each common periodic weight changes by relative $O(N\Delta)$: the loss estimate is $1-e^{-x}\le x$, with $x=\Delta\lambda(W)$. The total mass of new words is bounded by that loss plus $|T_N(b)-T_N(a)|$. Thus
$$
\|\omega_{b,N}-\omega_{a,N}\|_{\rm TV}\ll N\Delta+e^{-cN}.
$$
Since $\lambda(W)/N$ is uniformly bounded, the same holds for $B_N$, and passage to (P) gives $|B(b)-B(a)|\ll\Delta\log(e/\Delta)$ by choosing $N\asymp\log(e/\Delta)$ (zero at $\Delta=0$ by letting $N\to\infty$). From the continuant growth bounds, $B(t)$ is bounded below by a positive constant. Hence it is positive Hölder continuous by (W1), and division by $B$ (extended by constants beyond the endpoints) gives the same density and power translation conclusions for $\nu$. This was not assumed in the smoothing argument.

Now choose $R\asymp w^{-K}$ dyadic with large fixed $K$ for $w=b-a$, and $N=\lceil C_K\log(e/w)\rceil$ sufficiently large. The smoothing approximation just proved and (C1) give
$$
\|\sigma-\phi_R*P_N^*\|_{\rm TV}
 +\|\rho_b-\phi_R*\rho_{b,N}\|_{\rm TV}=O(w^3).
$$
Use (M2) on $I=(a,b]$ to compare the convolved measures there. The total cost of input measure restriction to $I$ is bounded by $O(Nw^{2s(b)})$ plus the input masses within $1/R$ of both endpoints. For $\rho_{b,N}$ the latter is $O(R^{-D})$ by the finite one-arm bound with $C_K$ large; for $P_N^*$ use (M1) and $\sigma(J)\ll |J|^D$ from (W1). All boundary costs are $O(w^3)$. Thus
$$
\|(\sigma-\rho_b)|_I\|_{\rm TV}\ll w^{2s(b)}\log(e/w).
$$
Replacing $B(t)$ by $B(b)$ inside $\sigma|_I$ costs $O(\Delta^2\log(e/\Delta))$ by the preceding $B$ modulus and $\nu(I)=\Delta$, which is of the same order by (W1) and monotonicity of $x^2\log(e/x)$ near zero. We have proved
$$
\boxed{\quad \|B(b)\nu|_I-\rho_b|_I\|_{\rm TV}
          \ll_A w^{2d(b)}\log(e/w).\quad}                        \tag{TV}
$$
This is a bound on all Borel tests in the entire window. All widths bounded away from zero are absorbed into constants. Since $2d(b)>1$, dividing the mass relation by $w$ gives the one-sided difference quotient estimate in the original proposal.

For the full site-law change, take $R\asymp\Delta^{-K}$ and $N\asymp C_K\log(e/\Delta)$ in the same smoothing estimates and compare the finite period laws as above. Pushing forward by the (fixed) height map and convolving are contractions in total variation. This gives
$$
\|\rho_b-\rho_a\|_{\rm TV}\ll\Delta\log(e/\Delta),                \tag{TV2}
$$
with the value zero if $\Delta=0$ (compare finite laws and pass to their weak limits). In particular $p_b=\rho_b((a,b])\le C\Delta\log(e/\Delta)$.

Conversely, if $\Delta>0$ choose $m=\lceil C_3/\Delta\rceil$. The periodic cylinder bound from (P), obtained by dropping the constraints on a remaining fragment except its minimal word test, gives $\omega_b([v])\le C\ell_v^{s(b)}$. If no height among $m$ consecutive sites exceeds $a$, that word belongs to $\mathcal V_m(a)$. Summing at exponent $s(b)$ via (W) gives probability at most $C2^{(1-m)\Delta}$. Stationarity and the union bound imply
$$
1-mp_b\le C2^{(1-m)\Delta}.
$$
Choose $C_3$ to make the right side at most $1/2$, obtaining $p_b\ge c\Delta$. Combining with (TV2) proves $d(b)>d(a)$ exactly when $\omega_b\{h_0>a\}>0$. The estimate is not limited to small $w$. It does not itself establish strict increase or rule out plateaus in the conjecture range.

## 6. The exact two-arm law and its control

This section uses (O) as well. The end law $\kappa_t$ is carried by the closed one-sided set of words whose every finite prefix is in $\mathcal V(t)$: each open-word marginal has that property. Its cylinder bound $\kappa_t([v])\le C\ell_v^{s(t)}$ follows by fixing a prefix and summing the remainder, then taking the marginal limit. In particular it has no atoms.

Fix a central word $O=U^{\rm rev}iV$. Use $x,z$ for the two outward infinite tails after $U,V$ respectively; they determine the whole bilateral sequence $Y(x,z)$ and
$$
h=i+F_U(x)+F_V(z).
$$
We prove the conditional-coordinate formula
$$
\boxed{\quad d\omega_t
=a_t h^{-2s(t)}\,|F_U'(x)F_V'(z)|^{s(t)}
           {\bf1}_{Y(x,z)\in X_t}\,d\kappa_t(x)d\kappa_t(z).\quad} \tag{E}
$$

For a fixed $O$ and long remaining word $W$, its continued-fraction matrix obeys the exact rank-one approximation
$$
 M_W/Q_W=(x_W,1)^{\mathsf T}(p_W,1)+O(\ell_W)
$$
(the only difference is the top-left element, equal to $\det M_W/Q_W^2$). The trace of $M_O M_W$ divided by $Q_W$ hence approaches the scalar $(x,1) M_U^{\mathsf T} M_i M_V (z,1)^{\mathsf T}$ when $p_W\to x,x_W\to z$. Because the matrices of individual digits are symmetric, this equals
$$
 Q_U(1+p_Ux)Q_V(1+p_Vz)\big(i+F_U(x)+F_V(z)\big).
$$
The positive leading eigenvalue of the period matrix differs from its trace by $O(1/Q_W)$ with $O$ fixed (determinant of absolute value one). Its power $-2s(t)$ is the periodic weight, by evaluating the matrix derivative at the periodic fixed point. Thus its ratio to $\ell_W^{s(t)}$ tends uniformly to the continuous expression in (E) without the indicator and $a_t$. It is bounded by $\ell_O^{s(t)}$ even before the limit.

By (O) the two ends of the open-word sum converge weakly to $a_t\kappa_t\otimes\kappa_t$ when tested on finitely many letters. The full periodic tails on each end have the same limits. Test every site of $O$ and a fixed number $l$ of directly adjacent sites on either exterior. The equality boundaries of these finitely many tests are null under the product law: at a fixed site, keeping the exterior on that side fixed, variation of the opposite exterior changes one term via a strictly monotone fractional linear map and its law has no atoms. Weak convergence therefore suffices for the test indicators and any fixed cylinder.

What was omitted is controlled uniformly before taking the weak limit. At a site inside $W$ at distance $p\ge l$ from the nearer end, violation by the actual period requires its old minimum on $W$ to lie in $[t-C2^{-p},t]$. The one-arm interval estimate on $p$ adjacent digits costs $O(2^{-ps(t)})$ after summing the fixed fragments. There are at most two sites at any such distance; the tail error is $O(2^{-ls(t)})$. Thus sending the remaining word length to infinity, then $l$ to infinity, proves (E) by periodic marginal convergence. This argument does not assert non-atomicity of the maximum of infinitely many positions.

The same bound holds directly in the end-law product with arbitrary fixed attachments. For an exterior site after $p$ digits, use its prefix through a further $p-O(1)$ digits and the end-law cylinder bound. A violation implies a passed minimum is within $C2^{-p}$ of $t$. Sum the one-arm interval event using the prefix-cylinder weights, with remaining fragments bounded by (W). In particular violations beyond the first $l$ exterior digits cost $O(2^{-ls(t)})$, even as central attachments vary. For a tested site in a fixed attachment within a bounded number of letters of the end, use the outward end law under a uniformly bi-Lipschitz fractional map. For a site in the exterior after $p$ digits, condition on its first $p+1$ digits and the other arm, and use the outward fractional tail: the joint mass of a specified prefix $v$ and a specified subsequent word $w$ is at most $C\ell_v^{s(t)}\ell_w^{s(t)}$. Stop the subsequent word at the tested interval scale, and sum the prefix weights by (W). This gives $O(h^{s(t)})$ for an interval of length $h$ on the site's height, uniformly in $p$ and the arbitrary attachment. These are summed-mass bounds, not an independence or a uniform conditional-density assertion.

Finally compare the end laws at two ceilings $a<b$ with $w=b-a$ and fixed $K_0>0$. For every $m\le K_0\log(e/w)$,
$$
|a_a-a_b|+\|\kappa_a^{(m)}-\kappa_b^{(m)}\|_{\rm TV}
    \ll_{K_0} w^{s(b)}\log(e/w).                               \tag{E2}
$$
Choose an open word of length $N\asymp C_{K_0}\log(e/w)$ sufficiently large for the open-end error in (O) to be $O(w^2)$ and for one side of every site to contain enough letters at scale $w$. Changing the exponent on common words costs $O(Nw^{s(b)})$ by (W1). Newly passing words have at least one site's old minimum in $(a,b]$; the Section 1.1 interval estimate at the new exponent on the longer side applies. Sum over all $N$ sites. Thus the finite open-word measures differ by $O(Nw^{s(b)})$ in total variation. Marginalizing and using (O), then dividing by their limiting masses bounded away from zero, proves (E2). This is only a statement about finite digit blocks of logarithmically increasing length and does not imply total variation convergence of the full end laws.

An additional consequence of (O) and the same argument for word-prefix concatenation is the conformal identity on the one-sided minimally legal set $Y_t^+$:
$$
\kappa_t(F_U E)=\int_E |F_U'(x)|^{s(t)}{\bf1}_{F_U x\in Y_t^+}\,d\kappa_t(x)
$$
for Borel sets of fractional tails $E$. Factor the open sum of words beginning in $U$, use the endpoint limit and the monotone finite-site minimum tests (their equality boundaries are null by non-atomicity). Far violations after distance $p$ carry the same $O(2^{-ps(t)})$ bound using $p$ digits toward the attachment; summing and sending the scale to infinity proves the identity first for cylinders and then for Borel sets. This identity is not needed for the tangent law but is consistent with (E).

## Audit boundary

Every analytic step after (W), (P), (O) has now been justified without assuming absolute continuity, a fixed finite-type presentation of $X_t$, or independence of its successive digits. The word law arguments use only finite mass bounds. The nontrivial uniform exponential open/periodic theorem is not established again in this file; it has the explicitly linked independent sibling proof. Neither (TV) nor the tangent result can be inferred merely from the finite checks. Claims in the source about exact positivity of $d'$ at almost every point of $M$ up to a dimension-bounded exception use separate inverse-increment/support theorems and are not imported here.
