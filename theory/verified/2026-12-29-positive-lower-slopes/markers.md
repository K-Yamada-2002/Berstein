# Frequent robust marked words on the Markov spectrum

Independent reconstruction of the finite-cut selection and robust-maximum step in the pinned [slices marked/trees](https://github.com/K-Yamada-2002/Berstein/tree/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-slices) and [absolutely/typical.md](https://github.com/K-Yamada-2002/Berstein/blob/7cc4d21d98fc67d9bc76c3eaec28ca7e70615a50/research/2026-12-28-absolutely/typical.md). The proof below constructs robust markers at many scales, not a common interval of actual heights.

Work in $I=(4.082,4.52173)$, with a compact interval $J\subset I$. Choose $r_0>0$ so $J+[-r_0,r_0]\subset(4,5)$, $r_0\le1$. At each $t\in M\cap J$ a centered Markov representation exists: take a bilateral word of supremum $t$, shift sites approaching the supremum to zero, and pass to a compact subsequence on the bounded alphabet. Then $h_0=t$ and all sites have height $\le t$. Every such word is on digits $1,2,3,4$.

We give explicit cut data, an independent certificate for their inequalities, and the general counting and marker argument. No independence of the two original arms is assumed.

## 1. Finite cut tests and pressure data

Use the uniform invariant hulls $J_3=[2637/10000,3957/5000]$, $J_4=[1/5,5/6]$. Every digit image lies within the appropriate hull, and the images of consecutive digits are separated by a positive gap. For a word $v$ let $\operatorname{span}(v)=F_v(J_A)$, $F_d(x)=1/(d+x)$. Its endpoints follow by exact integer Möbius matrix multiplication. Reversal invariance of the continuant gives the familiar bounds
$$
 \ell_v/4\le |F_v'|\le\ell_v,\quad
 \ell_{uv}\le\ell_u\ell_v,\quad
 \ell_{ud}\ge\ell_u/25,\quad
 \ell_v\le2^{1-|v|}.
$$
A first stop at scale $r$ has $\ell\in(r/25,r]$.

For the four-letter case the six forbidden words are $14,41,24,42,343,31313$. Indeed the first four force height at the 4 to exceed $4.52173$ even using minimal opposite exterior. For $343$ use $4+2\min\operatorname{span}(3)>4.52173$; for $31313$ use $3+2\min\operatorname{span}(13)>4.52173$. Moreover a mixed transition at a 4 adjacent to 3 has opposite arm starting with 3, 43, or 44, and
$$
 4+\min\operatorname{span}(3)+
             \min\{\min\operatorname{span}(3),\min\operatorname{span}(43),
                         \min\operatorname{span}(44)\}=310/69>4.49.
$$
Consequently below height $4.49$ all centered representations use the ternary alphabet unless they are constantly 4, a single exceptional height $\sqrt{20}$. At and above $4.49$ use four letters. Our counts and constructions below are uniform in these two cases.

A cut at an arm-tree node (the already fixed prefix is nonempty) means that there are two infinite continuations from that node whose fractional values strictly bracket the **entire** cylinder of one of the finite bridges below, terminated by 60 digits of 2 and any tail in the appropriate alphabet. The distance to either witness is at least $\tau$. Every digit of the bridge and pad is uniformly safe below $4.082$ in the ternary range or $4.49$ in the four-letter range. When a 4 branch exists the previous digit must be 3 or 4, by the forbidden pairs; the few tests needing this fact are indicated. A cut is a property of that projected node, not of whether the particular path through the node is one of its two witnesses.

Direct cuts always work for a split 1/3 in either alphabet (bridge empty, then pad); for 1/4 in the four-letter case use the same; for 2/4 use bridge 3 then pad, taking into account the previous digit. For adjacent branches the tests are:

|alphabet|split|bridge before pad|forced prefixes if no cut (respective children)|
|---|---|---|---|
|both|1/2|1133 or 23111|113 / 231|
|ternary|2/3|2133 or 331|213 / 331|
|four|2/3|21312 or 331|2131 / 33 or 34|
|four|3/4|31312|31312 / 4|

In each row for each indicated bridge, the opposite child lies entirely on one side of the bridge cylinder. Every admissible prefix in the tested child's side of the relevant finite length except the listed forced alternatives lies strictly on the other side. This proves the forced-prefix implication in the absence of any cut. The test does not assert that every forced alternative really prevents a cut.

### Independent check

[check_guards_independent.py](check_guards_independent.py) makes no imports from the pinned source. It computes exact hull endpoints by integer matrices, checks invariance and separation, all forbidden inequalities, all 32 ternary and 149 quaternary non-forced prefixes, and every internal bridge 3 using its exact known local letters plus a free hull for the remaining exterior(s). Digits 1 and 2 are automatically safe. The independent ternary comparison uses the slightly sharper invariant hull above. Min separation margins rounded down in units $10^{-12}$ exceed $1932966464$ (ternary) and $191497427$ (four-letter); slack at bridge heights exceeds $9643413050$ and $14777276784$ in the same units.

For later construction use $\tau=1/20000$ and slack $>0.008$ in both alphabets, even when arbitrary four-digit exteriors are finally attached to a ternary word with bridges and pads at both ends. Indeed first compare to the same finite word completed by all 2s: any change reaching a cut value or a bridge position from either unknown exterior crosses an entire pad of length 60. The change in one continued-fraction contribution is at most $2^{1-60}$, and the sum of two changes is at most $2^{2-60}$. This is smaller than the explicitly retained margins. All core digits in the ternary case stay ternary; digit-2 pad positions remain safe even for the four-letter exterior. Thus the arbitrary-four-exterior assertion is justified without applying ternary-only bounds to arbitrary nearby four-digit pasts.

The same script verifies the weighted lists of no-cut successors. Given old denominator ratio $x\ge1/(A+1)$, appending a word multiplies its denominator by a positive affine function of $x$ (last coordinate of the row vector $(x,1)$ times its digit matrix). Hence its relative $\ell^{4/25}$ weight is bounded by the multiplier evaluated at $1/(A+1)$ to power $-8/25$. Exact upward integer rational-power bounds in units $10^{-12}$ give the following sums:
- ternary: $113,231$: $992687005652$; $213,331$: $881277316539$;
- four-letter: $113,231$: $999972959382$; $2131,33$: $890176691523$; $2131,34$: $852144779930$; $2131,331312,344$: $881108868006$; $31312,4$: $907878556600$.
All are strictly below $10^{12}$.

In the third four-letter row, if both 33 and 34 occur, there is another split at the node after the initial 3. When no cut is possible there, its 3 branch must continue by 31312 (so the resulting total extension is 331312), and the 4 branch is forced to continue 4 since 341,342,343 are banned. This is why the three-word list appears. If a cut occurs at that intermediate node and the stopping scale has not yet been reached, the paths through it have already left the no-cut family. If they stop exactly there, count that stopped prefix once, using one representative bounded extension if needed to control its scale. This is not a claim that the entire three-word extension is forced before checking the intermediate cut. All possible three-letter/ four-letter triple splits have a direct cut (they contain a nonadjacent pair), so only these listed two-way cases and unary nodes are relevant.

For unrestricted stopping counts, the script also repeats the four-forbidden-neighbor pressure estimate at exponent $18/25=.72$, using **256** closed ratio bins rather than the source's 128. At a bin $[x_-,x_+]$, adjoining digit $d$ gives new ratio in $[1/(d+x_+),1/(d+x_-)]$, and upper relative $\ell^{.72}$ weight $(1/(d+x_-))^{36/25}$. Round that power upward by integer comparison and maximize the previous-stage value over every touching closed ratio bin. The sum over allowed next choices is computed for each previous digit. At length 80 the upper bound is $488420701409/10^{12}<1$ uniformly in previous digit and ratio. Iterating in blocks of 80 with bounded remainders gives summability of unrestricted path weights over all lengths at exponent .72. The initial previous digit 3 allows any first digit. This also bounds the ternary unrestricted language.

## 2. Counting at two successive stopping scales

Fix $B>25$, later large but held fixed. For any nonempty prefix stopped at scale $r$, and **any subset** of its possible actual continuations within either range, count distinct next-stop prefixes at scale $r/B$. We have
$$
            N_{\rm all}\le C_0 B^{.72},\qquad
            N_{\rm no\ cut}\le C_0 B^{.16}.                    \tag{C}
$$
The first follows from the absolute pressure bound just checked: the relative scale of a new stop is $\ell_{\rm new}/\ell_{\rm old}>1/(25 B)$, and the sum of its .72 weights is bounded by the all-length estimate.

For the second, keep only paths not visiting any cut node from the old stop inclusive to the new stop exclusive. Advance unary nodes by one digit; their relative weight is at most one. At a cut-free split use the indicated forced successor list and its weight bound at .16. Check potential cut nodes inside each forced continuation unless the scale has already been reached. If a surviving ordinary stop occurs before the end of that bounded-length extension, charge it to one representative full extension, retaining at least a fixed positive factor of its stopping scale. Distinct ordinary stops are prefix-free and their representative extensions are disjoint. In the intermediate 33/34 situation the qualification in Section 1 applies. Thus the compressed stopping frontier has total relative .16 weight at most one and every represented stopping scale is $\ge c/B$ relative to the old scale. This proves (C). Its constants are independent of $B$, the group, and the old prefix because the forced-length bound and pressure estimates were uniform.

At scales $r_k=B^{-k}$, group centered Markov representations by their two first-stop outward prefixes and center digit, keeping all those with centered maximum in $J$ in the given alphabet range. The two projected arm trees consist of the actual continuations in that group, not arbitrary independent pairs. A path is called successful if **both** of its two projected paths reach a cut node before their next stop. Given an old prefix pair, the number of child pairs reached by unsuccessful paths is at most $2 C_0^2 B^{.88}$, by (C) on the failing side and the unrestricted bound on the other. The number of all child pairs is at most $C_0^2 B^{1.44}$. These counts are for actual paths only and remain valid if earlier restrictions narrow their selection while success continues to be defined in the original group tree.

## 3. A successful path yields a robust marked word

Take one successful representation $t$ and one cut on each arm before the next stop. Denote the retained outward prefixes by $U,V$. Both include the initial prefixes of scale $r=r_k$, and their scales are in $(r/B,r]$. Select the indicated strict bridge and pad on each side and use arbitrary new exterior tails, now in the four-letter hull on both sides. All original centered witnesses in the group have maxima in $[t-2r,t+2r]$, because both initial prefixes agree, and the new central height lies in that same band.

At a retained right-arm site $j>0$, write $V=A_j D_j$ with $|A_j|=j$. Compare with the right cut witness giving the larger outward contribution at that site, holding its original opposite tail. The new cut value is at uniform distance at least $\tau$ inside the witness values. Thus the outward term decreases by at least $\tau \ell_{D_j}/4$, using the derivative lower bound; the comparison remains strict for all new four-digit exterior tails by the pad margin. The left initial stop prefix is still common, so replacing the opposite witness arm changes this site's inward term by at most $r$ (continued-fraction maps beyond that prefix have Lipschitz constant at most 1). Every height in that witness is at most $t+2r$. Since $\ell_{D_j}\ge \ell_V/\ell_{A_j}> r/(B\ell_{A_j})$, the new site's height is at most
$$
                  t+3r-\tau r/(4 B\ell_{A_j}).                \tag{H}
$$
The same argument works on the left. Witnesses for the two cuts or different positions need not be the same representation; all belong to the same initial group, which is exactly what makes the other-arm error small. Since $\ell_{A_j}\le2^{1-j}$, choose a fixed $j_0$ (depending on $B,\tau$) so every retained site with $|j|>j_0$ is strictly below $t-4r$. Bridges and pads are also below that value for sufficiently small $r$, because $J$ is compact in $I$, the bridge bounds have fixed slack below $4.082$ or $4.49$, and pad heights are $<4$.

It remains to secure one uniquely highest site near zero, without assuming its uniqueness in the old representation. For each candidate site $j$ with $|j|\le j_0$, its height is a fixed digit plus $f_j(x)+g_j(z)$ in the residual exterior arguments after the bridges and pads. Both fractional maps have absolute first derivative between $c r$ and $C r$ and second derivative $O(r)$ uniformly on the four-letter hull (indeed on $[0,1]$). Adding fixed-length words to $U,V$ and changing origin by at most $j_0$ changes their scales only by fixed factors.

For $j<k$, the left fractional term at $k$ is obtained from that at $j$ by applying the $k-j$ intervening reversed digit maps. Every point on the relevant argument interval is in the invariant hull $[1/5,5/6]$, so each extra map has absolute derivative at most $25/36<1$. By the chain rule the difference of the two heights, as a function of $x$ with $z$ fixed, has absolute derivative at least $(1-25/36)c r$ and is strictly monotone. Fix $z$ equal to the all-2 tail, and choose a fixed list of distinct binary fractions $x$ longer than the number of candidate site pairs. Their minimum separation is positive. For sufficiently small fixed $\xi>0$, each pair of heights can differ by less than $2\xi r$ at at most one list point. At a remaining point all candidate heights differ pairwise by at least $2\xi r$. Their greatest lies in $[t-2r,t+3r]$ by the central bound and (H). Distant sites had a margin $>2r$, so the winner is globally unique within the entire fixed word, even if the old marked height was tied.

Freeze sufficiently many of these chosen binary digits on both sides, a fixed number, to make the variation of any near-center height under arbitrary further four-digit exteriors less than $\min(\xi/4,1/4)r$, using the uniform derivative upper bound and cylinder diameters. New frozen digits 1 or 2 have height $<4$. After recentering at the winning site, its two arm scales remain comparable to $r$. Its height lies in $[t-3r,t+4r)$ and every other position of the resulting finite word has height below the **minimum possible** winning height by $c' r>0$ over all arbitrary four-digit exteriors.

More precisely the maximum before freezing was $\le t+3r$ and the variation at most $r/4$, so after freezing the range is contained in $[t-9r/4,t+13r/4]$, well within $[t-4r,t+4r]$. This uniform maximum/minimum separation and the two-arm scale bounds are exactly the finite marker requirements for [lower.md](lower.md).

## 4. Many flagged ancestors outside a low-dimensional cover

Choose $B=2^m$ sufficiently large and fix it, then choose $k_0$ sufficiently large for all preceding estimates. Starting from the finitely many prefix pairs at $r_{k_0}$, count paths with at most $N/10$ successful steps up to $r_{k_0+N}$. By (C) and summing over position patterns of successful steps, the number of their final prefix pairs is at most
$$
 C_1(2C_2)^N B^{(.88+.56/10)N}\le C_1 B^{.97 N}.
$$
Indeed $.88+.056=.936<.97$, and $C_2$ is independent of $m$. A final pair covers an interval of center heights of length at most $2 r_{k_0+N}$. Thus at that depth this bad set has a cover by $O(B^{.97N})$ intervals and total length $O(B^{-.03N})$. Its limsup has Hausdorff dimension at most .97. This is a bound on the heights of **any** failing representation; outside it every centered representation has more than $N/10$ successes for every sufficiently large $N$.

Use the three dyadic grids translated by $0,1/3,2/3$, each nested within itself. At depth $n_k=mk-6$ cell lengths equal $64 r_k$; the three boundary sets are mutually separated by at least $64 r_k/3$ at that depth. Hence some grid's cell contains $[t-4r_k,t+4r_k]$ for every successful interpolation at this scale. Flag any such cells and choose one marker from one successful construction per flagged cell. Its center range is separated from the flag-cell boundary by at least $r_k/2$, and its two scales and maximum margin meet [lower.md](lower.md) with uniform constants after scaling to that cell. A flag means only existence of one marker in the cell; it does **not** mean each point in that cell has such a representation. Choose $k_0$ still larger to ensure the size restrictions of the lower proof.

At depth $n=m(k_0+N)-6$, every point of $J\cap M$ outside the bad set at that depth and the single constant-4 height has at least $\alpha n$ flagged ancestor cells in some one grid, with $\alpha=1/(60m)>0$ for all sufficiently large $N$. To see this choose a centered representation, with $N/10$ or more successes, and assign each successful scale to a grid whose cell contains the constructed marker and $t$; at least $N/30$ are in one grid, which is more than $\alpha n$ eventually. The grid may depend on $N$, but there are only three. Exceptional covers can be replaced by a bounded number of cells per interval of comparable length (endpoints of the translated grids are countable and may be set aside). The one-depth cover thus has $O(2^{.97 n})$ intervals of length $O(2^{-n})$, and the same limsup dimension bound. This finite-frequency statement is sufficient both for the Hausdorff estimate and inverse-moment estimate.

The analytic rejection rule and accounting use these flags, not actual interval inclusion.
