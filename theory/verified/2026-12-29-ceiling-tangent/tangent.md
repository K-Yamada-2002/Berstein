# A common positive leading law of the derivative at 4.1

An independent reconstruction of the argument of [research/2026-12-28-tangent in the pinned owner draft](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-tangent). It imports the independently reconstructed uniform word/open/periodic inputs through [the fixed-ceiling proof](fixed-ceiling.md#inputs). The sibling [periodic-normalization package](../2026-12-29-periodic-normalization/) proves these inputs. The fixed-ceiling proof then supplies (TV), (E), (E2), (C2), and finite smoothing (S). The finite chart and renewal strip below are separate previously verified results, not inferred from finite slope smoothing.

## Statement and exact additional inputs

Let $q=41/10$, $s=d(q)$, $\delta=\dim_H D_q$ where $D_q$ is the left-arm set of exact marked height $q$ in $X_q$, and $P=2s-\delta$. The independent sharp-pressure and short-window results already in main supply the following:

* [sharp-pressure-410.md](https://github.com/K-Yamada-2002/Berstein/blob/ff0a0d2de6f613d2a1c7c31a8aa53027ffedd34f/theory/verified/sharp-pressure-410.md): both increments at $q$ are comparable to $r^P$ as $r\downarrow0$. The finite exact chart bounds the dimension $0.244<\delta<0.245$ and the safe pressure check gives $s>5/8$, so $P>1.005$. The chart is finite, with deterministic active stream and at most two consecutive outputs on either side. Actual exact arms have precisely the accepted graph paths (after finitely many initial accepted entries). Every actual marked pair with central and upper height within $O(r)$ of $q$ is at distance $O(r)$ from some accepted exact pair; crucially this includes designated non-maximal sites. On every exact pair all noncentral radius-seven windows are safe with upper bound $4.099131$ for arbitrary ternary exteriors, including near-center windows. The left projection is Ahlfors $\delta$ regular, is separated in stop cylinders at comparable scales, and paired prefixes have denominator ratio in $[1/12,12]$.
* [short-window-410.md](https://github.com/K-Yamada-2002/Berstein/blob/ff0a0d2de6f613d2a1c7c31a8aa53027ffedd34f/theory/verified/short-window-410.md): the two-stream chart compressed to one left digit per edge, decorated by three-digit left lookahead, has a primitive finite graph $\mathcal B$ of 956 states. At each active left state the three next left digits determine the edge including its right output. Count full paths, not just numerical derivative values. The associated expanding Markov map on separated state intervals has a Ruelle transfer operator $\mathcal L_z$, a simple eigenvalue 1 at $\delta$, positive eigenfunction $H$ and eigenmeasure $m$ normalized $m(H)=1$, and no other pole of $(1-\mathcal L_z^2)^{-1}$ on a fixed two-sided strip around $\Re z=\delta$. That resolvent has polynomial bound in imaginary frequency away from the real pole, by the verified application of Naud's non-local integrability result. The residue of the parity-filtered path transform is positive and the same for either prescribed parity. This precise strip theorem, not just a dyadic count estimate, will be used.

All chart quantities and bounds used below refer to those previously checked mathematical results. No new finite certificate is assumed for the tangent argument. Then there exist $p>1$, $\xi>0$ and $C>0$ such that for every fixed $T>0$,
$$
\boxed{\quad
\|\,r^{1-P}d'(q+ru)-C|u|^{P-1}\,\|_{L^p[-T,T]}
           =O_T(r^\xi)\quad}                                  \tag{1}
$$
with the same $C$ on both sides. In particular
$$
d(q+r)-d(q)=\frac CP r^P+O(r^{P+\xi}),\qquad
d(q)-d(q-r)=\frac CP r^P+O(r^{P+\xi}).                          \tag{2}
$$
There is no specified numerical $C$ or $\xi$, and the result does not certify interior points of the spectrum.

## 1. Compare one ceiling, not moving sublevels

Fix $b=q+4r$, $s_b=d(b)$, and let $S_r(t)=(t-q)/r$. Define measures
$$
M_r=r^{-P}(S_r)_*\nu,\qquad
N_r=r^{-P}(S_r)_*\rho_b/B(b).
$$
On $[-3,3]$, (TV) applied to the entire window $(q-4r,q+4r]$ gives
$$
\|(M_r-N_r)|_{[-3,3]}\|_{\rm TV}\ll r^c,\qquad
M_r([-3,3])+N_r([-3,3])\ll1                                  \tag{3}
$$
for some $c>0$. Indeed the error after scaling is $O(r^{2s_b-P}\log(e/r))$ and $2s_b-P\ge\delta>0$. The mass of $M_r$ is bounded by the sharp pressure estimate on both sides. Positive exponents denoted by $c$ may decrease in later inequalities. For small $r$ the actual digits are ternary (a digit 4 would force height above 4.4); the minimal one-sided words at $b$ in the four-letter alphabet likewise cannot contain 4 because each exterior contribution is at least $1/5$. The end laws at $b$ and $q$ are therefore ternary.

### 1.1 A genuine partition of every actual configuration in the window

Use the finite accepted initial paths of the exact paired graph, stopping when both arms have at least 14 letters and then advancing to the next state which reads left. At that state decorate with its admissible three-digit future left lookahead. Continue in $\mathcal B$. A terminal path has emitted words $(U,V)$ including this entry, a terminal state $j$ and left lookahead test $L_j(x)$ for the residual left fractional argument.

Let $\theta$ be smooth, nondecreasing, zero on $(-\infty,1]$ and one on $[2,\infty)$. Choose a large constant $K$ independent of $r$. Put
$$
p_U=Q_{U^-}/Q_U=F_{U^{\rm rev}}(0),\quad
h=\ell_U/r,\quad
\Omega(h,p)=\theta(h/(Kp^2))-\theta(h/K).
$$
Here $U^-$ deletes the last left digit. Then
$$
\Omega(\ell_U/r,p_U)=\theta(\ell_{U^-}/(Kr))-\theta(\ell_U/(Kr)).
$$
These nonnegative weights telescope along the left steps. A nonzero weight has $Kr/16\le\ell_U\le2Kr$, using $1/4\le p_U\le1$ for ternary words and $0\le\theta\le1$. The paired-prefix scales of $U,V$ are comparable by the denominator ratio bound.

For an actual configuration in $X_b$ with designated height in $q+[-3r,3r]$, sum over all these paths matching its two finite prefixes and terminal three-digit lookahead. The sum of $\Omega$ is exactly one, for small $r$. This needs two separate facts:

1. By the near-height proximity theorem, it is within $Cr$ in its two fractional arms of a common accepted exact pair. Follow that exact path until the first left step with scale $\le Kr$; continue through its intervening right-only edges and terminal left lookahead. Every prefix through the step at either side has scale at least $c_0 Kr$, even including the three additional left digits, by comparability and the one-digit cost. Ternary cylinders for different next digits have a fixed positive relative separation; $|F'_U|\ge\ell_U/4$. A first discrepancy therefore separates the actual and exact arms by at least $c_1Kr$, impossible for large fixed $K$. So all positive-weight steps along this path, and any endpoint decoration needed for them, match the actual configuration.
2. There cannot be a second matching path at a fixed left length. The deterministic active stream and the actual pair digits determine every original edge, including the initial stop rule. Advancing after the chosen last left digit to the next left-read state is deterministic. The actual next three left digits determine the decoration. Consequently every matching positive-weight path is one of the telescope steps. Any path at a smaller scale than the stopping scale has zero weight, because the scales decrease along this unique matching prefix sequence.

The first matching prefix is fixed independently of small $r$ and initially has $\theta(\ell/(Kr))=1$. At the end $\theta(\ell/(Kr))=0$. This proves the partition without overcounting entries. The number of possible positive-weight paths is $O(r^{-\delta})$: a fixed entry and ending length allow bounded multiplicity of a left word by the active policy and lookahead; comparable-scale prefix cylinders of the regular projected fiber have bounded multiplicity per stop cylinder. This is also the finite graph's pressure-zero cylinder estimate. All relevant prefix lengths grow between constant multiples of $\log(1/r)$.

### 1.2 The scaled fractional coordinate formulas

For $x,z$ residual arms, let $T_j^{-1}=\begin{pmatrix}a&b'\\c&d'\end{pmatrix}$ be the normalized determinant-magnitude-100 representative of the inverse equality relation $F_V^{-1}(11/10-\cdot)F_U$. Then
$$
M_UT_j^{-1}=\pm
 \begin{pmatrix}-10&11\\0&10\end{pmatrix}M_V .
$$
The sign ambiguity is harmless, and the determinant fixes the normalization. Define
$$
\Gamma_j(p,x,z)=(1+px)|p(az+b')+cz+d'|/10,\qquad
\Psi_j(p,x,z)=\frac{x(cz+d')-az-b'}{(1+px)(p(az+b')+cz+d')}.
$$
The bottom row identity gives at $p=p_U$
$$
\Gamma_j=(1+p_Ux)(Q_V/Q_U)(1+p_Vz).
$$
Subtracting the two fractional maps using determinant $\pm1$ gives
$$
Z_r=\frac{3+F_U(x)+F_V(z)-q}{r}
     =(-1)^{|U|}\,h\,\Psi_j(p_U,x,z).
$$
The identity survives a pole of $T_j^{-1}$ because the displayed cleared denominator is bounded away from zero uniformly in the paths and $x,z\in[0,1]$. All relevant matrices lie in a finite set. Thus $\Psi_j,\Gamma_j$ have uniform Lipschitz and boundedness constants near these parameter triples, with $\Gamma_j$ bounded below positively. Moreover
$$
|F_U'(x)F_V'(z)|=\ell_U^2/\Gamma_j^2.
$$
All these identities are exact. The two summands of $Z_r$ depending separately on $x,z$ have bounded first/second derivatives and absolute first derivatives uniformly bounded below, by $\ell_U,\ell_V\asymp r$. Their translations individually may grow, but the whole output is bounded: there exist exact continuations of the same prefixes giving $Z_r=0$, and their changes on either full residual cylinder are $O(1)$.

For a bounded test $f$ supported on $[-3,3]$, apply (E) separately to every path and insert the preceding partition. This gives
$$
\begin{aligned}
N_r(f)=\frac{a_b}{B(b)}r^{2s_b-P}
\sum_{\rm paths}\Omega(h,p_U)h^{2s_b}\int
 & f(Z_r)(q+rZ_r)^{-2s_b}\Gamma_j(p_U,x,z)^{-2s_b}\\
 &{}\cdot L_j(x){\bf1}_{\rm safe}\,d\kappa_b(x)d\kappa_b(z).
\end{aligned}                                                  \tag{4}
$$
Here safety tests every noncentral position; the central test is automatic on the support. The total absolute prefactors are uniformly bounded and each weighted path contributes at most $C r^\delta\|f\|_\infty$.

## 2. Localizing the safety and end weights

The exact paired paths have every noncentral radius-seven window bounded by $4.099131$ under arbitrary ternary extensions. Therefore only the last seven letters of each prefix and the exterior positions need be tested in (4). This is essential: it permits arbitrary fine exterior truncations while the interior of a path varies.

For $l\ge16$, with the whole marked word fixed, test these last seven prefix positions plus the first $l$ positions on each exterior, using the minimum at that site on the word extended by $2l$ exterior digits, at ceiling $b$; call the result $J_{b,l}$. The summed error under the product end law is $O(2^{-Dl})$, uniformly in all paths and $l$ (in particular $l$ need not be bounded in terms of $r$). Indeed a violation farther than $l$ exterior digits costs $O(2^{-s_b l})$ by the arbitrary-attachment bound in Section 6 of [fixed-ceiling.md](fixed-ceiling.md). For each tested site an erroneous pass forces its true height within $C2^{-l}$ of $b$, since the window has at least $l-O(1)$ digits out to its nearest unconstrained end. For a site in the exterior after $p$ digits, condition on its first $p+1$ digits and opposite exterior, use the uniform *summed* interval-mass bound of that section for its outward tail. This costs $O(2^{-s_b l})$ independent of $p$. For a tested site in the fixed prefix there are at most six intervening fixed letters before the exterior, so the same bound applies with a fixed bi-Lipschitz change. The total is $O((l+7)2^{-s_b l})=O(2^{-Dl})$ because $s_b\ge5/8>D$. This proof uses no independence among successive digits of a single exterior.

For scale comparison take instead $l=\lfloor10^{-4}\log(1/r)\rfloor$ (natural log), large for sufficiently small $r$. Use the same $l$ at any $r'\in[r/2,2r]$. Test precisely those sites but use radius-$l$ minima at level $q$; call this $J_l$. These windows are determined by the last $2l$ outward letters of the prefix on each side and the first $2l$ letters of each exterior. For both scales the prefix lengths exceed $3l$ (use the lower scale bound $16^{-|U|}\le \ell_U\asymp r$ on ternary words). The tested-height error is now $O(2^{-l}+r)$, still $O(2^{-l})$, and the omitted far sites have the same bound. Thus substituting $J_l$ costs $O(r^c\|f\|_\infty)$ after summation in (4). Here and below $l$ need be large only asymptotically, not at a specified finite radius.

For Lipschitz $f$ supported in $[-3,3]$, the following further substitutions jointly cost $O(r^c\|f\|_{\rm Lip})$ with $\|f\|_{\rm Lip}=\|f\|_\infty+\operatorname{Lip}(f)$:

* Replace $a_b,B(b),s_b$ by $a_q,B(q),s$, and $(q+rZ_r)^{-2s_b}$ by $q^{-2s}$. Use (E2), the $B$ modulus and (W1), and $r^{2s_b-P}=r^\delta(1+O(r^D|\log r|))$. All $h$ in (4) belong to a fixed compact scale band and the total mass is bounded.
* Keep $J_l,L_j$ as digital tests, replace the two residual arguments in all smooth factors and the output by their first $2l$ letters terminated at zero. Uniform Lipschitz bounds cost $O(2^{-2l}\|f\|_{\rm Lip})$.
* Replace both $2l$-letter marginals at $b$ by those at $q$, using (E2) (for $r'$ use $b'=q+4r'$ instead). This costs $O(r^D\log(e/r)\|f\|_\infty)$. No replacement in total variation of the *infinite* end distribution is used.

After these substitutions, both scales have identical tests and exterior distributions for paths agreeing in their final prefixes on both sides.

## 3. Renewal at comparable scales and both parities

We prove
$$
|M_r(f)-M_{r'}(f)|+|M_r(f)-M_r(f^\vee)|
       \ll r^c\|f\|_{\rm Lip},\qquad f^\vee(u)=f(-u),\quad r/2\le r'\le2r.
                                                               \tag{5}
$$

Split $U=P_*vZ$ where $P_*$ is its fixed entry, and $Z$ is a suffix of the final $6l$ compressed edges (one left digit per edge). It emits at least $3l-1$ right digits because the original path had at most two consecutive outputs on either side. Hence it determines both last-$2l$ prefixes used by $J_l$. The suffix fits after the entry for small $r$. Write $i_0$ for the decorated entry state, $i_1$ for the starting state of $Z$, $j$ for its terminal state. Fix any survivor $z_j$ at $j$; then $z_*=F_Z(z_j)$ is a survivor at $i_1$. Reversal and the scale product identity give
$$
 |p_U-p_Z|\le\ell_Z,\qquad
 \left|\log\frac{\ell_U}{\ell_Z|F_{P_*v}'(z_*)|}\right|\le 2\ell_Z.
$$
The exact second identity uses $x_Z$ instead of $z_*$; replacing it uses the log-derivative Lipschitz constant 2. Also $\ell_Z\le2^{1-6l}$. Summing $\ell_Z^\delta$ over all suffixes (with full decorated states) is bounded by the pressure-zero Gibbs estimate on the finite primitive graph.

Fix an entry, suffix, the two $2l$-digit residual words (terminated fractions $x,z$), and parity sign $\varsigma=(-1)^{|U|}$. The test $J_l$, the lookahead, and probabilities are now fixed. The middle-path-dependent summand, apart from these and $a_q q^{-2s}/B(q)$, may be replaced by
$$
r^\delta g_\varsigma(e^L|F_{P_*v}'(z_*)|),\qquad
L=\log(\ell_Z/r),\quad
g_\varsigma(h)=\Omega(h,p_Z)h^{2s}\Gamma_j(p_Z,x,z)^{-2s}
                            f(\varsigma h\Psi_j(p_Z,x,z)).
                                                               \tag{6}
$$
All $g$ have uniformly bounded compact scale support and Lipschitz norm $O(\|f\|_{\rm Lip})$. In deriving this, include paths where either the original or the replaced cutoff is positive. The two logarithmic scale arguments differ by $O(\ell_Z)$, so they all belong to a slightly larger comparable-scale band with $O(r^{-\delta})$ paths. Smoothness of the cutoff removes any sharp boundary error. The replacement of $p_U$ by $p_Z$ preserves the nonzero denominator bound at these triples: every suffix can be reached from the specified entry by the primitive graph, so the bound at the actual prefix parameter $p_U$, together with the uniform $|p_U-p_Z|\le\ell_Z$, gives it at $p_Z$ independently of the particular middle schedule. Total error of (6) is $O(2^{-6l}\|f\|_{\rm Lip})$ using the path count. We may now sum over all middle paths $v$ from $i_0$ to $i_1$ with the corresponding length parity.

The precise renewal estimate needed here is
$$
 e^{-\delta L}\sum_v g(e^L|F_{P_*v}'(z_*)|)
   = C(P_*,i_0,i_1,z_*) \int_0^\infty g(h)h^{-\delta}\frac{dh}{h}
            +O(e^{-c_0L}\|g\|_{\rm Lip})                         \tag{7}
$$
uniformly for either parity, all terminal survivors, and compactly supported Lipschitz $g$ on the common scale band. The leading coefficient is independent of parity and $L$. Here is the deduction from the verified strip input: the Laplace transform of the path-counting measure of $t_v=-\log|F_{P_*v}'(z_*)|$ is
$$
 \big(\mathcal L_\zeta^{\,e}(1-\mathcal L_\zeta^{\,2})^{-1}
             f_{P_*,\zeta}\big)(i_1,z_*),\qquad
 f_{P_*,\zeta}={\bf1}_{I_{i_0}} |F_{P_*}'|^\zeta .
$$
For $\Re\zeta>\delta$ this is the convergent sum of branch products by the chain rule. It extends polynomially bounded away from a single simple pole at $\delta$ on a fixed strip. The residue is
$$
 C(P_*,i_0,i_1,z_*)=
 \frac{H(i_1,z_*)\,\int_{I_{i_0}}|F_{P_*}'|^\delta dm}
      {2\chi},\qquad
 \chi=\int\log|\mathscr T'|\,H\,dm>0.
$$
Indeed the denominator derivative is $2\chi$ for $1-\lambda(\zeta)^2$, and the eigenprojection has range in the eigenvalue-one subspace so that $\mathcal L_\delta^e$ acts as identity for either $e=0,1$. This is why no parity bias remains.

For smooth $g$, insert $g(e^{L-t})$ in Laplace inversion. Substitute $h=e^{L-t}$; the test transform contributes $e^{\zeta L}\int g(h)h^{-\zeta}dh/h$. Integrating by parts in $t-L$ more times than the polynomial growth degree plus two makes horizontal contour integrals vanish and the vertical error integrable. Shift the contour a fixed distance to the left; normalized error is $O(e^{-cL}\|g\|_{C^j})$ for fixed $j$. For Lipschitz $g$, mollify at scale $e^{-cL/(2j+2)}$; its enlarged support remains inside a fixed compact positive band. The normalized path count on that band is uniformly bounded by a smooth positive majorant and the same inversion. Thus the cost of this approximation and the derivative-loss error are both $O(e^{-c_0L}\|g\|_{\rm Lip})$ after decreasing the exponent. This proves (7), including arbitrary real $L$ and the same residue on both parities, not merely dyadic scales.

For $r'$ in the specified ratio range, both $\log(\ell_Z/r)$ and $\log(\ell_Z/r')$ exceed $0.9\log(1/r)$ for small $r$ because $\ell_Z\ge16^{-6l}$. Multiply (7) by $\ell_Z^\delta$ to recover the normalization in (6). Sum the errors over suffixes by their bounded weight sum, over both fixed exterior probabilities of mass one and over the finite entries and signs. The main terms are identical for the two scales. Replacing $f$ by $f^\vee$ exchanges the parity signs in (6) without changing their summed main term. Return to (3) and the approximation errors in Section 2. This proves (5).

## 4. Smoothing at arbitrary high scaled frequency

For every fixed smooth compactly supported zero-mean kernel $\psi$ and $R=2^k$ with $k\ge1$, we claim a uniform bound
$$
\|\psi_R*M_r\|_{L^1[-2,2]}\ll R^{-\gamma_2},\qquad\gamma_2>0
                                                               \tag{8}
$$
for all small $r$, with no restriction $k\ll \log(1/r)$. This last uniformity is essential for a statement about densities rather than weak convergence.

First, two end laws at one fixed ceiling $b$ near $q$, each restricted to a prescribed prefix of length $\le\epsilon_0 k$ and pushed by its own uniformly bounded-nonlinearity maps $f_1,f_2$ with nonzero derivatives, satisfy
$$
\|\psi_R*(f_1)_*\kappa_b^1*(f_2)_*\kappa_b^2\|_1\ll R^{-\eta_1}.
                                                               \tag{9}
$$
No renormalization of restrictions is used. To prove this compare finite marginals on their first $2k$ letters with the length-$5k$ open law divided by $a_b$, summing out the other end in (O). The error is $O(e^{-ck})$ because $5k-4k=k$. Couple actual and finite tails with agreeing first $2k$ letters at additional kernel translation cost $O(R2^{-2k})$. Both remain bounded after the restrictions. Apply finite smoothing (S) to the finite laws; the initial test on the first arm is on its stopping prefix only. This proves (9) after possibly decreasing $\eta_1$.

For sufficiently large $k$, convolution at points of $[-2,2]$ has input only in $[-3,3]$, where (4) applies. Take $l=\lfloor\epsilon k\rfloor$, and use this time the first truncation $J_{b,l}$ of Section 2 at the *same fixed ceiling* $b$. Its error bound $O(2^{-Dl})$ holds for every $l$, even when $l\gg\log(1/r)$, because interior prefix windows are already safe and only the last seven prefix positions and exterior positions are tested. Within each path replace the bounded Lipschitz weight $(q+rZ_r)^{-2s_b}\Gamma_j^{-2s_b}$ by its value on the two $2l$-letter prefixes, costing $O(2^{-2l})$ under convolution. Keep the actual $Z_r$ in the kernel argument. The tests are constant on each of at most $4^{4l}$ prefix pairs; (9) bounds each product convolution by $CR^{-\eta_1}$ because $Z_r$ is a sum of the two separate uniformly nondegenerate maps as noted in Section 1.2. Choose $\epsilon$ so that $2\epsilon<\epsilon_0$ and $4\epsilon\log_2 4<\eta_1/2$. The absolute path prefactors sum to a bounded quantity. Hence
$$
 \|\psi_R*N_r\|_{L^1[-2,2]}\ll
        2^{-Dl}+2^{-2l}+4^{4l}R^{-\eta_1}\ll R^{-\gamma_0}.
$$
For bounded $k$, the input window of the kernel has a fixed enlargement of $[-3,3]$; the sharp two-sided mass estimate supplies the same uniform bound directly, enlarging constants.

By (3) this bounds the left side of (8) by $O(R^{-\gamma_0}+r^c)$. Independently the global translation modulus of $\nu$ from Section 5 of [fixed-ceiling.md](fixed-ceiling.md) gives the bound $C r^{-P}(R/r)^{-\gamma_1}$ after scaling back. This uses the arbitrary-physical-frequency extension (not simply a restriction to dyadic $R/r$). Combining the bounds gives (8), using
$$
\min(r^c,r^{-P}R^{-\gamma_1})
       \le R^{-\gamma_1 c/(P+c)}.
$$
The small error from the TV comparison cannot alone control arbitrarily high scaled frequencies; the independent bound supplies exactly that missing regime.

## 5. Identify the limit and improve from weak to density convergence

For every Lipschitz test supported in $(-3,3)$, (5) along consecutive halvings is summable, and comparison with comparable scales gives a limit for arbitrary real $r\downarrow0$ with power error. The uniform local mass bound gives a positive Radon measure $M_0$ there and
$$
|M_r(f)-M_0(f)|\ll r^c\|f\|_{\rm Lip}.                          \tag{10}
$$
It is even by (5). The exact rescaling identity
$$
M_{\lambda r}(f)=\lambda^{-P} M_r(f(\cdot/\lambda)),\qquad 0<\lambda<1
$$
for compactly supported tests implies that $M_0(\lambda E)=\lambda^P M_0(E)$ on the window. Thus the mass of a positive half-interval ending at $u$ is a fixed multiple of $u^P$, the mass at zero vanishes, and
$$
 M_0(du)=C|u|^{P-1}du.
$$
The constant $C$ is strictly positive: take a nonnegative compactly supported Lipschitz test equal to 1 on $[0,1]$ and use the sharp lower pressure increment at $q$.

By the global density theorem $\nu$ is absolutely continuous, and $G_r(u)=r^{1-P}d'(q+ru)$ is a density of $M_r$ on $[-2,2]$. Take a nonnegative smooth kernel $\phi$ of integral 1 supported in $[-1,1]$. Dyadic differences $\psi_R*M_r$ with $\psi=\phi-\phi_{1/2}$ have local supremum $O(R)$ by (3) and local $L^1$ norm $O(R^{-\gamma_2})$ by (8). Interpolate for some $1<p<1+\gamma_2$ and sum the tail; the weak limit identifies the actual density. We get
$$
\|G_r-\phi_R*M_r\|_{L^p[-2,2]}\ll R^{-\gamma'},\qquad\gamma'>0
$$
uniformly in $r$. On $[-3/2,3/2]$ with $R\ge2$ the smoothed difference of $M_r$ and $M_0$ is bounded in supremum by $Cr^c R^2$, by applying (10) to a translate of $\phi_R$ with its support in $[-3,3]$. The limit density $G_0=C|u|^{P-1}$ is Hölder of exponent $\alpha=\min(1,P-1)>0$ on that enlarged interval; smoothing it costs $O(R^{-\alpha})$ in supremum. Choose $R$ dyadic comparable to $r^{-c/4}$, obtaining (1) locally with a positive power rate. Other fixed $T$ follow by the exact scaling relation $G_r(Tu)=T^{P-1}G_{Tr}(u)$, which also holds for $G_0$. Integrate (1) on the two half-intervals to get (2).

## 6. Consequences and a formula for the coefficient

By Hölder's inequality, for every fixed $-T\le v<u\le T$,
$$
d(q+ru)-d(q+rv)
 =r^P\int_v^u C|t|^{P-1}dt+O_T(r^{P+\xi}|u-v|^{1-1/p}).
$$
On either shell $r/2\le |t-q|\le r$ the limit in scaled coordinates is bounded below by $C2^{1-P}$. Where $d'(t)$ vanishes, the normalized density error there is at least this strictly positive constant. Thus by (1) and Chebyshev the total scaled zero-density measure is $O(r^{p\xi})$. Scaling back proves that the total measure of that zero-derivative set in each shell, and hence total width of all dimension plateaus therein, is $O(r^{1+p\xi})$. This is a new convenient implication of the reviewed law; it is not an interval-inclusion theorem. No uniform lower bound survives for arbitrary tiny widths.

For completeness the limiting coefficient can be written without any singular integral. Use the entry mass
$$
E=\sum_{(P_*,Q_*,i_0)}\int_{I_{i_0}} |F_{P_*}'(y)|^\delta\,dm(y)
$$
and at terminal state $j$ fix a survivor $z_j$. On incoming paths $Z$ ending there use the backward probability
$$
|F_Z'(z_j)|^\delta H(i_1,F_Z(z_j))/H(j,z_j).
$$
Consistency is the eigenfunction equation for the finite transfer operator. Denote expectation over the resulting infinite backward path by $\mathbf E_j$, and let $p$ be the reverse-left fractional limit of that path. Each side emits infinitely many letters backward. Attach independent exterior tails $x,z$ of law $\kappa_q$ to the terminal outputs of the left and right past separately. Define $J_\infty$ on these two attached bilateral strings by requiring the last seven past positions and every exterior position safe at $q$. With $\Psi=\Psi_j(p,x,z)$, $\Gamma=\Gamma_j(p,x,z)$,
$$
C=\frac{a_q q^{-2s} E}{2 B(q)\chi}
\sum_j H(j,z_j)\,\mathbf E_j\!
  \int (1+pz_j)^{2\delta}\Gamma^{-2s} L_j(x)J_\infty
          |\Psi|^{-P}\Omega(1/|\Psi|,p)\,d\kappa_q(x)d\kappa_q(z).
                                                               \tag{11}
$$
The last factor is set to zero at $\Psi=0$, since the scale support of $\Omega$ is compact and thus it vanishes near zero. To see the identity, insert the explicit residue in (7) and multiply by $\ell_Z^\delta$. Since
$$
\ell_Z^\delta H(i_1,F_Z(z_j))
 = (1+p_Z z_j)^{2\delta} H(j,z_j)
     \frac{|F_Z'(z_j)|^\delta H(i_1,F_Z(z_j))}{H(j,z_j)},
$$
this is a probability sum on suffix paths, with uniformly bounded extra factor. Let their length go to infinity with $l$: the $p_Z$ converge to $p$, the finite digital tests $J_l$ decrease to $J_\infty$ on the two infinite backward/forward attachments (both tested lists and minimum-test windows expand), the exterior approximants converge, and bounded convergence applies to the compact $h$ range. The limiting functional has the final factor of (11) replaced by
$$
\int_0^\infty h^{P-1}\Omega(h,p)\big(f(h\Psi)+f(-h\Psi)\big)\,dh.
$$
For tests supported in $(1/2,3/2)$ just one sign can contribute. Set $v=h|\Psi|$; this gives a density $v^{P-1}$ times the factor with $\Omega(v/|\Psi|,p)$ in place of $\Omega(1/|\Psi|,p)$. Uniform boundedness and continuity in $v$ permit equality with the already identified $C v^{P-1}$ throughout this interval. Evaluate at $v=1$. Thus (11) is nonnegative, independent of arbitrary survivor choices and cutoff by uniqueness of the limit, and positive by the sharp pressure bound. No numerical evaluation is needed in the proof.

## 7. All-increments statement outside content-small exceptions

The proposal also derives a stronger type of local statement from (8) and (1). It is valid subject to the same input boundary, as follows.

Let $g_n=\phi_{2^n}*M_r$ and $e_n=g_n-g_{n-1}$. Apply (8) to the difference kernel and its spatial derivative (also of integral zero), with a smaller $0<\gamma<1$ if necessary:
$$
 \|e_n\|_{1,[-2,2]}+2^{-n}\|e_n'\|_{1,[-2,2]}\ll2^{-\gamma n}.
$$
In a dyadic cell $I$ of length $2^{-n}$, $\sup_I|e_n|\le |I|^{-1}\int_I|e_n|+\int_I|e_n'|$. Sum after multiplying by $|I|$; hence the number of cells where the supremum exceeds $2^{-\gamma n/3}$ is $O(2^{(1-2\gamma/3)n})$. Put $\epsilon=\gamma/4$, enlarge each bad cell by distance $4\cdot2^{-(1-\epsilon)n}$, and discard all these enlargements for $n>n_0=\lfloor(\xi/2)\log_2(1/r)\rfloor$. Pick $\tau<1$ with $(1-\epsilon)\tau>1-2\gamma/3$. Summing the $\tau$-powers of lengths yields content $O(r^\kappa)$ for some $\kappa>0$ of the exceptional set in $[-1,1]$.

At the starting scale, (1) and the compact support of $\phi$ give uniformly on $[-5/4,5/4]$
$$
\|g_{n_0}-G_0\|_\infty\ll 2^{n_0}r^\xi+2^{-\alpha n_0}.
$$
Outside the exceptional set, each subsequent difference at a base point $u$ has absolute value at most its summable threshold, so $g_n(u)$ converges to a number within $O(r^\kappa)$ of $G_0(u)$.

This number is the derivative there, not merely a chosen density representative. For fixed $r$ and $2^{-k-1}<|h|\le2^{-k}$ with $k\to\infty$, put $m=\lfloor k/4\rfloor>n_0$ and $n_*=\lfloor(1+\epsilon/2)k\rfloor$. On $|z-u|\le2^{1-k}$, the initial smoothing $g_m$ changes by $O(2^{2m-k})$ from its value at $u$, by the local mass bound. Every $e_n$ with $m<n\le n_*$ has supremum at most its threshold on that interval because $(1-\epsilon)n_*\le k$ and the base point is outside the enlarged bad cells. The tails at $u$ are summably small. Hence $g_{n_*}$ converges uniformly on that shrinking interval to the limiting value at $u$. Nonnegative smoothing bounds the actual $M_r$ mass of the interval from $u$ to $u+h$ between the integrals of $g_{n_*}$ on its shrunk and enlarged versions, with endpoints moved by $2^{-n_*}=o(|h|)$. The difference quotient therefore has the asserted two-sided limit. This proves differentiability of $d$ at $q+ru$ and normalized derivative within $O(r^\kappa)$ of $G_0(u)$.

For arbitrary $v\in[-1,1]$, $v\ne u$, if $|v-u|\ge2^{-n_0}$, divide the integral estimate following (1) by the width. If smaller, choose $k\ge n_0$ as just done; on the necessary enlarged interval, begin at the global approximation $g_{n_0}\approx G_0$ then sum the bounded differences up to $n_*$. Their total is $O(r^\kappa)$. The truncation boundary cost in the interval average is $O(2^{-\epsilon k/2})$ because $G_0$ is bounded. Decrease $\kappa$ once more if necessary. Thus outside that content-small exceptional set,
$$
 \left|\frac{d(q+rv)-d(q+ru)}{r^P(v-u)}
           -\frac1{v-u}\int_u^v G_0(t)\,dt\right|\ll r^\kappa
$$
simultaneously for all $v$, and the normalized derivative has the same pointwise error. For any fixed sequence $r_j\downarrow0$ with $\sum_j r_j^\kappa<\infty$, covering the limsup by summing the tails gives a single exceptional direction set of Hausdorff dimension at most $\tau$. This does not remove the exceptions or permit arbitrary scale sequences independently of their summability.

## Conclusion of the audit

The fixed-ceiling switch supplies the TV error on the *whole* small window; finite end-law smoothing, not a weak approximation at only dyadic scales, supplies uniform arbitrarily fine frequencies. Both are indispensable. The finite chart plus the *pole-free strip for both parities* provides the comparable-scale renewal and same positive coefficient. Under the explicit input package the proof establishes all displayed consequences (1)--(2), (11), and Section 7. It does not imply strict increase on every arbitrarily short interval or solve Berstein's conjecture. No new Lean theorem is claimed.
