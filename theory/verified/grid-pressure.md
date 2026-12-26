# Uniform sublevel word pressure and a local dimension-increment bound

Independent proof and integer checks, 2026-12-26 JST. Source in review: [PR #131 at d20e84e6142337f763224248a650604c01435490](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/grid.md), especially its four-choice splice argument. The analytical proof is reconstructed below, with independent finite pressure checks using different mesh, scale and number of steps. It does not require the full sharp 4.1 asymptotic or the later periodic-sum/absolute-continuity machinery.

For the ternary bilateral shift, define $X_t$ by all Perron heights $\le t$, and let $d(t)$ be the Hausdorff dimension of its one-sided fractional tail set. $\mathcal W_n(t)$ is its length-$n$ language. Write $\mathcal U_n(t)$ for the larger family of length-$n$ words for which some ternary bilateral extension has every height at the positions of the word itself $\le t$, without restrictions outside. Let $\ell_v$ denote the inverse square of the continuant denominator of a word $v$ (empty word scale 1). Set
$$Z_n(t,s)=\sum_{v\in\mathcal W_n(t)}\ell_v^s,\qquad
Z_n^*(t,s)=\sum_{v\in\mathcal U_n(t)}\ell_v^s.$$

**Theorems.** On every closed subinterval of $(4,4.4)$, uniformly in $t$ and $n$,
$$1\le Z_n(t,d(t))\le Z_n^*(t,d(t))\le C.$$
Moreover at each scale $0<h\le1$,
$$\sum_{v\in\bigcup_n\mathcal U_n(t),\ h/2<\ell_v\le h}\ell_v^{d(t)}\le C.$$
For $t<u$ in the same compact interval define $w=u-t$ and
$$E_{t,u}=\{(x,y):\text{some }a\in X_u\text{ has }t<h_0(a)\le u,
\ x=[0;a_{-1},\ldots],\ y=[0;a_1,\ldots]\}.$$
Then, with the covering number of radius-$w$ max-norm balls,
$$0\le d(u)-d(t)\le Cw^{2d(u)}N_w(E_{t,u})\le C' w^{d(u)}.\tag{1}$$

These theorems concern dimensions of arm languages, not dimensions or measures of the spectra themselves. Below 4.4 and above 4 the classical Markov sublevel equals its ternary version: a digit at least five is immediately impossible, and if all digits are at most four then a digit four has both fractional tails strictly greater than 1/5.

## 1. Elementary pressure and exact binary threshold

For all words we have the usual continuant and CF facts
$$
 \ell_v\ell_w/4\le\ell_{vw}\le\ell_v\ell_w,\quad
 16^{-|v|}\le\ell_v\le2^{1-|v|},\quad
 \ell_{vd}\ge\ell_v/16,\quad
 \ell_{v^{\rm rev}}=\ell_v,quad \ell_v/4\le |F_v'|\le\ell_v .
$$
The last bound is on $[0,1]$. Ternary fractional tails lie in the invariant hull $J=[1/4,4/5]$. Its three digit images are pairwise separated, and in order 1,2,3 decreasing. Thus first-stop cylinders at any scale $h$ (prefix length minimal with $\ell\le h$) are separated by a fixed positive multiple of $h$, have scales in $(h/16,h]$, and at most a constant number meet each interval of length $h$. The separation proof uses the common prefix before first differing digits: it has scale $>h$, and the lower derivative bound transports the one-digit gaps.

We recall the pressure formula and give the needed justification. By submultiplicativity the limit $P_t(s)=\lim_n n^{-1}\log Z_n(t,s)$ exists and equals its infimum. When $s$ is increased by $c>0$, it decreases by between $c\log2$ and $c\log16$. Its zero equals $d(t)$. Negative pressure gives arbitrarily small total $s$-power covers by fixed-length cylinders. Conversely if $s>d(t)$, cover the one-sided tail set by intervals with arbitrarily small sum of $s$ powers of their diameters. Intersect with first-stop cylinders at each interval's scale. The separation bound gives only boundedly many cylinders per interval, each of scale no larger than its diameter. Thus obtain a prefix-cylinder cover with $\sum \ell_v^s<1$. By compactness select a finite subcover (a symbolic prefix cylinder is relatively open); let its maximum word length be $p$. Every admissible finite word can be parsed, using any actual infinite extension, into words of this finite cover from left to right up to an arbitrary remainder of length less than $p$, since every shifted suffix of the extension belongs to the one-sided projection of $X_t$. Summing over all parsings and lengths gives
$$\sum_nZ_n(t,s)\le
\left(\sum_{k\ge0}(\sum_{v\text{ in cover}}\ell_v^s)^k\right)
\left(\sum_{j<p}\sum_{|u|=j}\ell_u^s\right)<\infty.$$
Some $Z_n<1$, so pressure is negative. The strict slope then gives the claimed zero and $Z_n(t,d(t))\ge1$.

The exponential growth rate of $Z_n^*(t,s)$ equals the same pressure. For fixed $p$, sufficiently far inside any internally admissible word every length-$p$ subword must belong to $\mathcal W_p(t)$. Otherwise translate one offending subword to the origin in successively longer actual extensions having longer internal windows in both directions; a subsequential limit lies in $X_t$ by compactness, contradiction. Thus cut out bounded initial and final remainders and use length-$p$ blocks to get growth rate at most $p^{-1}\log Z_p$. Let $p$ vary. The reverse inequality is immediate. In particular, for $s=d(t)$ and any $\epsilon>0$,
$$Z_n^*(t,s)\le C_{t,\epsilon}e^{\epsilon n}.\tag{2}$$

Two assertions used in the next sections have an independent exact finite verification in [check-binary-pressure.py](check-binary-pressure.py), [output](binary-pressure.json). For $s_0=11/20$, the language avoiding 13 and 31 has strictly positive pressure, and the language on digits 1,2 has strictly negative pressure. In the former, every 3 has both neighbors 2 or 3, so its height is at most $3+2/(2+1/4)<4$, while all other heights are $\le2+2(4/5)<4$. Consequently $d(t)>s_0$ for all $4<t<4.4$.

Here are the details connecting the integer check to pressure. For a prefix's denominator ratio $x=q_{n-1}/q_n\in[0,1]$, appending $k$ updates the ratio to $(k+x)^{-1}$ and multiplies $\ell^s$ by $(k+x)^{-2s}$. The program partitions $[0,1]$ into 96 closed equal bins, includes **all** bins intersecting each exact fractional image, and rounds the extremal factors at exponent $2s_0=11/10$ via integer tenth-power comparisons to grid $10^{-12}$. The lower and upper operators take the minimum and maximum, respectively, over next-bin values. Iterating from the all-one vector gives certified bounds on true 48-digit extension weight sums for every initial ratio, and in the lower case every preceding digit 1,2,3. The respective minimum lower and maximum upper numerators are 2,065,725,876,563 and 512,093,369,310 at scale $10^{12}$. Iterating these uniformly applicable 48-step inequalities proves exponential growth and decay respectively. The lower bound counts legitimate sublevel words because avoidance of 13/31 extends freely by 2. An arbitrary prefix tree without simultaneous 1- and 3-children has at most two children per node; map these in increasing order to digits 1,2 (a lone child to 1). This produces an injection of its words into binary words of the same length with coordinatewise no larger digits. Continuant denominators increase coordinatewise, so each original word has weight no larger than its binary image. For every $s\ge s_0$ the total weight of words at depth $n$ of such a tree is consequently at most $C_1e^{-\lambda n}$ for fixed $C_1,\lambda>0$.

## 2. Four branches or an exponential loss

Fix $t$, $s=d(t)$ and $m\ge1$. Let $E'$ be any set of ordered pairs in $\mathcal U_m(t)\times\mathcal U_m(t)$. Say there is a four-branch rectangle if for some prefixes $P,Q$ of lengths $<m$, every combination of left prefix $P1$ or $P3$ with right prefix $Q1$ or $Q3$ extends to a member of $E'$. Beyond the indicated branch digit no common continuation is required.

If there is no such rectangle, the total paired weight is exponentially small in $m$. To see this, put $l=\lfloor \theta m\rfloor$ with $0<\theta<\lambda/(4\log3)$. For each pair of length-$l$ left prefixes differing first by digits 1 and 3, consider the right words admitting completions with *both* left prefixes. Their right tree cannot have simultaneous 1/3 branch (else a rectangle), so their total weight is at most $C_1 e^{-\lambda m}$. There are at most $3^{2l}$ choices of left-prefix pairs. Discard all those right words, losing at most $3^{2l} C_1e^{-\lambda m}Z_m^*$ in paired weight; no multiplicity issue occurs because using a union bound is an upper estimate. For each remaining right word the tree of its possible length-$l$ left prefixes has no simultaneous 1/3 branch. Factor the left word after those $l$ digits. The remaining paired weight is at most $C_1e^{-\lambda l}Z_{m-l}^*Z_m^*$. By (2), choose $\epsilon>0$ small compared to $\lambda\theta$ and sum the two estimates to obtain constants $C_2,\beta>0$ with
$$\sum_{(x,y)\in E'}\ell_x^s\ell_y^s\le C_2e^{-\beta m}.\tag{3}$$

## 3. Splice and bounded fixed-length sums

For each central word $V$ of length $n-2m>0$, consider pairs of outward words $x,y$ of length $m$ for which $x^{\rm rev}Vy\in\mathcal U_n(t)$. If the pair set has a rectangle with prefixes $P,Q$, choose one such rectangle and set $B_V=2P^{\rm rev}VQ2$.

Every position of $B_V$ has height strictly less than $t$ for all ternary exterior tails. At a position inside $P^{\rm rev}VQ$ the height is strictly monotone in each outside fractional argument (the signs depend on prefix parity). Since every 2-leading tail is strictly between any 1-leading and 3-leading tails, choose 1 or 3 on each side in the increasing-height direction. By the rectangle property some original pair has these choices simultaneously and an extension with height at that position $\le t$. The candidate with the two 2-leading exteriors has strictly smaller height. The original pair may differ from one central position to the next; we need only the pointwise inequality. The two added 2 centers have height less than 4 directly. This proves the assertion without an unproved gluing hypothesis. Arbitrary concatenations of these words are therefore in $X_t$.

Group the selected $B_V$ by the lengths of $P$ and $Q$. Within each group they have equal length and are distinct (the designated central word is recoverable using those lengths). Thus
$$\sum_V\ell_{B_V}^s\le4^s$$
in each group. Otherwise $k$ concatenated words, uniquely parsed, would give exponential growth at pressure zero by the lower product bound. The scales of $B_V$ and $V$ are comparable by constants depending only on $m$. The number of original words with a fixed central $V$ is at most $3^{2m}$ and each of their weights is no larger than $\ell_V^s$. Hence all the good central words contribute bounded weight $C_3(m)$ independent of $n$ and $t$. For bad central words, (3) applies to their extension pairs and multiplication by $\ell_V^s$ gives
$$Z_n^*(t,s)\le C_3(m)+C_2e^{-\beta m}Z_{n-2m}^*(t,s).\tag{4}$$
Choosing $m$ large and using induction from the finitely many smaller lengths bounds every $Z_n^*(t,s)$ by $C(t)$.

## 4. Continuity and uniformity

With $C(t)$ now fixed, choose $m$ so that $C_2e^{-\beta m}C(t)<1/2$. The same argument using only original words from $\mathcal W_n(t)$ produces total good weight at least 1/2 for each $n>2m$. Thus in one group of lengths of $P,Q$ the corresponding selected $B_V$ have total $s$-weight at least $c(t)>0$ independent of $n$. All these safe words are at least $n-2m+2$ long. For any fixed $\delta>0$ with $s-\delta>0$, at exponent $s-\delta$ this group has weight sum exceeding $4^{s-\delta}$ when $n$ is large enough. Its finite words have a uniform strict height margin below $t$, because exteriors range over a compact space and every inequality in Section 3 is strict. Arbitrary concatenations then lie in some $X_{t'}$ with $4<t'<t$, yielding $d(t')\ge s-\delta$ by the same pressure argument. This proves left continuity of $d$. Right continuity follows from the finite word language: for a fixed $n$, $\mathcal W_n(t')=\mathcal W_n(t)$ for all $t'\ge t$ sufficiently close to $t$, by a compactness subsequence argument for any offending word. Take a negative-pressure test $Z_n(t,s+\delta)<1$ to bound $d(t')<s+\delta$. Hence $d$ is continuous.

For any fixed $\epsilon>0$ and every $t$, choose $n_t$ with $n_t^{-1}\log Z_{n_t}^*(t,d(t))<\epsilon/2$. By compactness of extensions for similarly fixed length, $\mathcal U_{n_t}(t')\subseteq\mathcal U_{n_t}(t)$ for all $t'$ close enough to $t$. By continuity of the exponent the same logarithmic bound is $<\epsilon$ there. Cover a compact $t$ interval by finitely many such neighborhoods, and split words into blocks of the selected length in each; the final remainder has uniformly bounded length and weight. This makes $C_{t,\epsilon}$ in (2) uniform, hence so are $C_2,\beta$, the choice of $m$ and the fixed-length bound from (4). This proves the first theorem. The argument also explains the stronger safe-word reorganization property: on each length $n$ use a fixed-size removal/replacement of both end portions (of length at most $m$ each) to produce a uniformly positive portion of the original weight among freely concatenable words, after accounting for bounded duplication. It is not claimed that every input word admits such a splice, or that the replacement words all have the same length before grouping.

## 5. Uniform sums at each geometric scale

Apply the same good/bad argument to all words with scales in $(h/2,h]$, ignoring the finitely many with length $\le2m$. Removing exterior words of length $m$ leaves a central $V$ whose scale satisfies
$$2^{2m-3}h<\ell_V\le16^{2m+1}h.$$
The lower inequality uses $\ell_x,\ell_y\le2^{1-m}$ and the upper product bound; the upper uses the lower product bound twice and $\ell_x,\ell_y\ge16^{-m}$.

For the good case the new safe words $B_V$ have scales in $[c_mh,C_mh]$ for positive constants depending only on $m$. Group them by the lengths of $P,Q$ and also by word length modulo an integer $D=D(m)$ chosen so large that $2^{1-D}C_m<c_m$. In any group, distinct words are prefix-free: same-length words are distinct by the recoverable central word; if lengths differ, they differ by at least $D$, and any prefix extension would reduce scale by at least the incompatible factor $2^{1-D}$. Unique parsing thus holds for arbitrary concatenations. Their total weight cannot exceed $4^s$, since otherwise $k$ concatenations would grow exponentially while their possible total lengths number at most linearly many in $k$, contradicting the uniform fixed-length bound. (For each fixed scale the original family is finite.) Hence the contributions of the good central words and originals are uniformly bounded as before.

For the bad case, each central word determines one original length and thus (3) still applies. Its own scale belongs to at most $8m+5$ strictly larger dyadic scale bins than the original bin, taking $m\ge2$. Multiplying their total weights by $C_2e^{-\beta m}$ bounds all bad originals. Choose $m$ large enough that this coefficient times the number of bins is less than 1/2. Induction down the dyadic scales bounds the weight sums by twice the uniform good-and-short-word bound. An arbitrary scale interval $(h/2,h]$ meets at most two such dyadic bins. This proves the second theorem.

## 6. The near-height witness cover controls the pressure difference

Write $s'=d(u)$, $s=d(t)$ and $R=N_w(E_{t,u})$. For $w>0$ sufficiently small, stop each arm at its first scale $\ell\le w$. Each stop word has length at most $h_0=O(1+\log(1/w))$ and scale in $(w/16,w]$. There are $O(R)$ possible pairs of stop words over $E_{t,u}$ because each radius-$w$ ball meets only boundedly many choices in each coordinate by separation. The weights of their marked concatenations (including the central digit) are $O(w^{2s'})$. Also $R=O(w^{-s'})$: all left stop words occur in $\mathcal U(u)$, so the scale estimate bounds their number by $O(w^{-s'})$ (over four dyadic bins). Given one left stop word, its possible left fractions occupy an interval of length at most $w$ and $x+y\in(t-e,u-e]$ for central digit $e$, so its right fractions occupy an interval of length at most $2w$ for each of the at most three digits. A bounded number of max-norm balls covers these choices. This proof of the bound for $R$ does not require an assumed regularity of the true near-height fiber.

Consider any $n>2h_0$, each word in $\mathcal W_n(u)$ with one actual bilateral extension chosen. If a site at least $h_0$ digits inside the ends has height $>t$, place its stopped left/right words and marked center there. There are $n$ choices of site, $O(R)$ marked choices (including scale lengths, implicitly in each stop word), each of weight $O(w^{2s'})$. Use the uniform word-sum bound on both exterior pieces of each resulting marked word at exponent $s'$. This bounds the sum of weights of all such original words by $C_4 nR w^{2s'}$. Overcounting is harmless. For words with no such site, the central substring of $n-2h_0$ digits is in $\mathcal U_{n-2h_0}(t)$. Its weight at exponent $s'$, summed over choices, is at most $C\,2^{(1-n+2h_0)(s'-s)}$, by the weight bound at $s$ and the uniform maximum scale. The exterior words again have bounded sums. Thus
$$1\le Z_n(u,s')\le C_4 nR w^{2s'}+C_5 2^{(1-n+2h_0)(s'-s)}.$$
If $R=0$, let $n\to\infty$ to deduce $s'=s$. Otherwise take $n=\lfloor(2C_4 Rw^{2s'})^{-1}\rfloor$, tending uniformly to infinity faster than $h_0$ because $R\ll w^{-s'}$ and $s'\ge.55$. The first term is at most 1/2 and the second forces $(s'-s)n=O(1)$. This proves (1) for small $w$; when $w$ is bounded away from zero, enlarge constants using $s'-s\le1$, $R\ge1$, and the first inequality for the empty case. The second inequality uses $R\ll w^{-s'}$; for non-small $w$ this bound can also be obtained trivially by covering the compact square with finitely many such balls.

## 7. Consequences and further exact replay at 4.1

For a genuine right gap endpoint $b\in(4,4.4)$, the [independent endpoint proof](gap-endpoint-fibers.md) gives $N_r(E_{b,b+r})\le N_r(D_b(r))=r^{-o(1)}$. Equation (1) yields
$$0\le d(b+r)-d(b)\le r^{2d(b)-o(1)}.$$
As $d(b)>.55$, the right derivative is zero. The left derivative is zero because $d$ is constant on $(a,b)$ (all $X_t=X_a$ there) and continuous at $b$. This is a theorem for every genuine gap of $M$ in this height range, including those with a nonperiodic right-end witness; it does not establish a gap adjacent to any particular point.

At $q=41/10$, the [independent actual-fiber audit](../../research/2026-12-25-fiber-410/README.md) bounds the **outer** equality pair fiber defined by necessary bans by upper box dimension strictly below 0.245. Its finite rational equality algorithm and the [general Lipschitz proximity theorem](../../research/2026-12-25-general-rational-fiber/README.md) show that all near-height pairs with global upper bound $q+r$ lie within $O(r)$ of this outer fiber: indeed the 1,159 necessary local exclusions have finitely many strict positive height margins in the exact audit, so they remain necessary at $q+r$ for small $r$, and the marked digit must be 3. The residual of the sum equation is at most $r$. We may therefore use $N_r(E)\ll r^{-0.245}$ on either side of $q$. No claim of proximity to a genuine globally safe $q$-witness is needed.

For a self-contained lower pressure input, [check-410-lower.py](check-410-lower.py) reconstructs the finite prefix graph of the already independently guarded 415-ban inner language from the main branch. All its heights are strictly below 4.09999 by [that guard audit](../../research/2026-12-25-fiber-410/README.md#1-exact-outer-and-inner-guards). This independent check retains all vertices with bi-infinite paths, includes an actual all-2 reachable recurrent state, and uses exact rational bounds on each ratio from its suffix context. At exponent $s=5/8$, the lower next-digit weight $(k+x)^{-5/4}$ is rounded *down* by integer fourth-power comparisons on grid $2^{-40}$. A positive vector $V$ with $A_sV>V$ (grid divided out) is found by deterministic integer iteration: the minimum positive slack before division is 47,921,828,984,442,984,400, with all 2,302 live vertices and 5,249 edges. Since the true weights dominate the rounded weights and the ratio interval is preserved by the actual suffix update, iteration gives positive exponential growth on paths from the recurrent entry; terminating vector entries are bounded by positive constants, and actual product weights differ from $\ell$ weights of the same length only by a constant for the fixed initial ratio. All paths from this entry are admissible and extend backward through all 2s. Thus $P(s)>0$, and $d(q-r)>5/8$ for small $r>0$, not merely $d(q)>5/8$.

Now (1) gives
$$d(q+r)-d(q)=O(r^{1.005}),\qquad d(q)-d(q-r)=O(r^{1.005}),$$
since $2(5/8)-0.245=1.005$. In particular $d'(4.1)=0$. This is a narrower independently justified conclusion than the proposed sharp two-sided $r^{2d(q)-\delta}$ asymptotic. It says nothing by itself about interiority at 4.1.

### Replay

From the repository root with these files in `theory/verified`:
```sh
D=theory/verified
python3 -B "$D/check-binary-pressure.py" | diff -u "$D/binary-pressure.json" -
python3 -B "$D/check-410-lower.py" research/2026-12-25-fiber-410/inner.bans | diff -u "$D/410-lower.json" -
```
The endpoint proof is a sibling theory file. Neither script relies on the draft's bin mesh, rounding scale, or source code. The 4.1 application additionally uses the already verified local guards, outer equality-fiber pressure and general rational Lipschitz theorem on main. The main increment bound only uses the independent binary check and the paper argument. No claim that the full dependent stack #130--134 has been reviewed.
