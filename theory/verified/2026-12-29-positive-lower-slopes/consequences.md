# Pointwise derivative, inverse moments and support: exact scope

Use the lower estimates (I1)--(I2) of [lower.md](lower.md) on compact $J\subset(4.082,4.52173)$, and the independently proved [global fixed-ceiling density and translation modulus](../2026-12-29-ceiling-tangent/fixed-ceiling.md#5-densities-uniform-tv-law-and-plateau-criterion). Here $U,V$ refer to supremum and infimum of the two nonnegative arm-dimension difference quotients over $0<r\le r_0$, on $J$. We may reduce positive exponents as needed.

## 1. Pointwise differentiability outside a Hausdorff-small exceptional set

For completeness derive this directly from the power translation modulus, rather than assuming differentiability at every surviving point of the marker construction. On $[A,A+1]$, $A\ge4$, write $\nu$ for the Stieltjes measure extended by zero outside; it has $L^p$ density $g$ for some $p>1$ and
$$
                 \|g(\cdot+y)-g\|_1\ll |y|^\gamma
$$
for some $\gamma>0$. Take $0<\gamma<1$, a nonnegative smooth compactly supported kernel $\phi$ of integral one and support in $[-1,1]$, and $g_n=\phi_{2^n}*\nu$, $e_n=g_n-g_{n-1}$. Zero integral of the difference kernel and its derivative gives
$$
            \|e_n\|_1+2^{-n}\|e_n'\|_1\ll 2^{-\gamma n}.
$$
Indeed $\psi_R*g(x)=\int\psi(y)(g(x-y/R)-g(x))\,dy$ and use the translation bound; apply also to $\psi'$. In each dyadic cell of length $2^{-n}$, the supremum of $|e_n|$ is bounded by its average plus the integral of $|e_n'|$. Thus the number of cells where the supremum exceeds $2^{-\gamma n/3}$ is $O(2^{(1-2\gamma/3)n})$. Enlarge these cells by distance $4\cdot2^{-(1-\epsilon)n}$, $\epsilon=\gamma/4$, on both sides. Their limsup $E_0$ has Hausdorff dimension at most
$$
                        (1-2\gamma/3)/(1-\epsilon)<1.
$$

At a point $x$ in the interior outside $E_0$ the dyadic smoothing sequence converges to some finite $L_x\ge0$ by the summable thresholds. It gives a two-sided derivative there. Indeed for $2^{-k-1}<|h|\le2^{-k}$, start at $m=\lfloor k/4\rfloor$ and finish at $n_*=\lfloor(1+\epsilon/2)k\rfloor$. On $|z-x|\le2^{1-k}$ the initial smoothing $g_m$ changes by $O(2^{2m-k})$, using its derivative bound from bounded total measure. Every difference $e_n$ with $m<n\le n_*$ is at most $2^{-\gamma n/3}$ throughout that interval for large $k$, because $x$ is outside the enlarged bad cells and $(1-\epsilon)n_*\le k$. The same geometric tail bounds the convergence $g_m(x)\to L_x$. Therefore $g_{n_*}(z)=L_x+O_x(2^{-\beta k})$ there for some common $\beta>0$. Integrate this nonnegative kernel smoothing over the interval from $x$ to $x+h$ shrunk or enlarged by $2^{-n_*}$ at both ends. The two integrals bound the actual mass between them because the kernel is nonnegative, of integral one and supported at radius $2^{-n_*}$. Their edge errors divided by the interval length are $O_x(2^{-\epsilon k/2})$. Hence
$$
           d(x+h)=d(x)+L_x h+O_x(|h|^{1+\beta'})
$$
for some $\beta'>0$, both signs. In particular $d'(x)=L_x$. Finitely many adjacent integer-parameter intervals cover a compact subset of $(4,\infty)$; add their endpoints to the exceptions and decrease the common exponents. This proves pointwise differentiability and a power remainder outside a set of dimension strictly below 1 on such compact subsets.

Also $U(x)<\infty$ there: the differentiability bounds small-radius quotients and larger radii cost a finite constant. Its $L^p$ moment on $J$ is finite by the strong Hardy--Littlewood maximal estimate applied to $g$, extended by zero off $[4,5]$, because each one-sided quotient is bounded by twice the centered maximal average. An elementary proof of the needed maximal bound is to use three translated dyadic grids: every bounded interval sits in a containing grid cell of comparable length, by their separated boundaries. For any such dyadic maximal operator (first finitely many levels), disjoint maximal cells at threshold $\lambda$ give $\lambda|\{Mg>\lambda\}|\le\int_{\{Mg>\lambda\}}|g|$. Integrating over $\lambda$ yields $\|Mg\|_p^p\le p/(p-1)\int |g|(Mg)^{p-1}$, and Hölder plus a monotone limit proves the bound. Bounded large scales are harmless.

Combining this pointwise result with (I1)--(I2), there is a subset of $M\cap J$ of Hausdorff dimension strictly below 1 outside which $d'$ exists and is **strictly positive**: indeed $d'(x)\ge V(x)>0$. The inverse moment of $d'$ on $M\cap J$ is finite at almost every point for any exponent $q$ as in (I2); it follows from the stronger moment of $V^{-q}$ there. The assertion is not positivity outside $M$. In particular points like $4.1$, where the derivative is zero by the common tangent law, may belong to the exceptional set. There is no contradiction.

## 2. Support and mutually absolutely continuous restrictions

We can deduce the needed support inclusion without invoking any additional unreviewed global component theorem. Let $S=\operatorname{supp}\nu$ in $(4,5)$. Then $S\subset L\subset M$ there. Here is a direct proof from (F) of the new independent [uniform word foundation](../2026-12-29-periodic-normalization/foundation.md), extending the ternary pressure-support argument.

For $4\le a<b\le5$ with $d(b)>d(a)$, arbitrarily long families of words safe under all four-digit exteriors at ceiling $b$ have total $\ell^{d(b)}$ weight bounded below, by the safe-word supply. If all those words passed the separate-site minimum test at $a$, their total weight would be bounded by $C2^{(1-n)(d(b)-d(a))}$ for length $n$, by (F) at $a$, a contradiction for large $n$. Choose one such safe word failing the minimum test at $a$ at some site. Its periodic repetition gives a Lagrange/Markov value in $(a,b]$: every height is $\le b$ by arbitrary-exterior safety, while the identified site's height is $>a$ for every completion. Given any open interval meeting $S$, choose its two internal endpoints $a,b$ with $d(b)>d(a)$ by the definition of support. The periodic value lies in that interval. Closedness of the classical Lagrange spectrum gives the inclusion $S\subset L$; the standard Perron representation gives $L\subset M$, also closed on this bounded range. This is not a claim that every point of either spectrum lies in $S$.

Because $\nu$ is absolutely continuous and supported on $S$, its derivative vanishes almost everywhere on the open complement of $S$. The positivity almost everywhere on $M\cap J$ just proved then forces $|(M\setminus S)\cap J|=0$. More strongly, every point of $(M\setminus S)\cap J$ is in an open interval of constancy of $d$; it has $V=0$, so this set (and hence $(M\setminus L)\cap J$) has dimension at most the bound in (I1). Consequently $\nu|_J$ and Lebesgue measure restricted to $S\cap J,L\cap J,M\cap J$ are mutually absolutely continuous. For every Borel set $E\subset J$,
$$
             c_J |E\cap M|^{1+1/q}
                \le \nu(E)
                \le C_J |E\cap M|^{1-1/p}.
$$
For the lower bound apply Hölder to $\int_{E\cap M}1=\int(d')^{q/(q+1)}(d')^{-q/(q+1)}$ and the inverse moment. The upper is the $L^p$ density bound, and $\nu(E)=\int_{E\cap M}d'$ since $S\subset M$. These exponents are existence bounds on general Borel sets, not sharp interval estimates.

## 3. Countably bi-Lipschitz pieces and image dimension

On $M\cap J$ off the exceptional set from (I1) and Section 1 we have $0<V(x)\le U(x)<\infty$. Partition $J$ into finitely many intervals short enough that any two points are within distance $r_0$. Within each interval take subsets where $V(x)\ge1/k$, $U(x)\le k$ ($k=1,2,\ldots$). For any two points in one subset, use either point's difference quotient to obtain
$$
       k^{-1}|x-y|\le |d(x)-d(y)|\le k|x-y|.
$$
Thus these are countably many bi-Lipschitz pieces, covering $M\cap J$ up to a set of Hausdorff dimension $s<1$. The image of that exceptional set also has dimension $<1$. For a disjoint interval cover $I_j$, use $d$'s $L^p$ derivative and Hölder twice:
$$
 \sum_j |d(I_j)|^z
 \le \|d'\|_p^z
    \left(\sum_j |I_j|^{z(p-1)/(p-z)}\right)^{1-z/p}
         \qquad (0<z<1).
$$
Merge overlapping covering intervals if necessary, which cannot increase the relevant sum because that exponent is below one. For any $z>ps/(p-1+s)$ the image Hausdorff measure in dimension $z$ is zero by arbitrarily fine covers of the exceptional set. In particular the image dimension is at most $ps/(p-1+s)<1$. Since each bi-Lipschitz piece preserves dimensions, $d$ preserves the Hausdorff dimension of any subset of $M\cap J$ whose dimension is greater than this bound. No assertion of global bi-Lipschitzness on the whole target is made.

## 4. Exact relation to Berstein, without claiming progress on interval length

Take $J=[4.1,4.52]$. If Berstein's inclusion $J\subset L$ holds, then $M\cap J=J$ and the statements above imply all of the following:
- $d'>0$ almost everywhere with respect to **ordinary** Lebesgue measure on $J$;
- $\int_J V^{-q}<\infty$ for some $q>0$, and equivalently for the present characterization $\int_J (d\prime)^{-q}<\infty$ for some $q>0$ (the inverse of the a.e. derivative may be assigned arbitrarily on its null undefined set);
- $\dim_H\{x\in J: V(x)=0\}<1$.

Conversely, any one of these rules out a relative open gap in $L$ meeting $J$. Such a gap, if it exists, contains a nondegenerate open interval in the conjecture range by closedness. Since $S\subset L$, the function $d$ is constant on this open interval, its derivative is zero there, and $V=0$ there. (A missing endpoint alone would contradict closedness if all nearby points of $J$ were present.) Hence each of the ambient-interval conditions, including integrability of the inverse a.e. derivative since it implies ordinary-a.e. positivity, is equivalent to the desired inclusion. None is proved here: we establish exactly their counterparts on $M\cap J$. Those counterparts are compatible with any tiny open gap disjoint from $M$, and the quantitative inverse moment has no guaranteed extension to those points.
