# Pressure lower bounds from readable markers and freely concatenable background words

Independent simplification of part of the sharp-power proposal in #130, 2026-12-26 JST. The [grid-pressure theorem](grid-pressure.md) established independently from #131 supplies the background and uniform word-sum estimates. This eliminates the need for the seven-ban special-cut pressure and empty-region arguments in [#130 pressure/README.md](https://github.com/K-Yamada-2002/Berstein/blob/4e362ea80c10b2c850c2ea92b5def54c3f4ff8ac/research/2026-12-25-revisable/pressure/README.md) when proving a **lower** increment from readable markers. A concrete application uses only a small, fully protected binary return code at 4.1 and a new independent exact check. This is a weaker bound than the entire sharp-power proposal, not a claim to verify that proposal or its short-window extension.

## 1. A general insertion principle

Use the notation $X_t,d(t),\ell_v,P_t(s)$ of the grid-pressure theorem. Fix $t_1<t_2$ in a compact subinterval of $(4,4.4)$ and set $s=d(t_1)$. Let $\mathcal A(t_1)$ be the family of nonempty finite words whose **every position** has height strictly below $t_1$ for all ternary bilateral exterior tails. The good-splice proof in Sections 3--4 of the grid theorem gives uniform constants $m,c>0$ such that for every sufficiently large integer $n$,
$$\sum_{a\in\mathcal A(t_1),\ n-2m\le |a|\le n+2}\ell_a^s\ge c .\tag{1}$$
Indeed choose $m$ uniformly so that the bad-rectangle term is at most half of the original weight, which is at least 1. The good-splice map then retains a positive fraction of this weight, since its replacement lengths are bounded and fiber cardinalities at most $3^{2m}$, uniformly for $.55\le s\le1$. The resulting labels are among the stated safe words. Choosing $n$ spaced by $2m+3$ (or larger) gives disjoint length windows, so with $z>0$ small
$$A(z)=\sum_{a\in\mathcal A(t_1)}\ell_a^s e^{-z|a|}\ge c'/z.\tag{2}$$
This step uses an inequality, not any special cut-cylinder renewal limit.

Now suppose we have a finite set of nonempty words $\mathcal I$ with a single designated center satisfying the following.

* Under **arbitrary ternary exterior tails**, the marked center has height in $(t_1,t_2]$, and every other position of the marker word has height at most $t_1$.
* From the marked position and available letters of that marker word, both endpoints of the word are uniquely determined, by a common stopping rule valid for all $\mathcal I$. Thus any further exterior information is unnecessary.
* $|v|\le L$ for $v\in\mathcal I$, and $\sum_{v\in\mathcal I}\ell_v^s\ge h>0$.

Concatenate any finite sequence of ordered pairs (safe word, marker word), padding the entire finite concatenation on both sides by all 2s to test it as a sublevel word. It belongs to $X_{t_2}$ because every component's conditions hold for arbitrary exteriors. The decomposition is unique: exactly the designated centers have height $>t_1$ in the padded bilateral word, the deterministic stopping rule recovers each marker's endpoints, and the intervening words and initial safe word are then fixed. Padding by all 2s is used only to define a single unambiguous height for each site in the *same* finite concatenation when comparing two possible parsings. No joint numerical test is substituted for the individual arbitrary-exterior conditions.

Consequently for $z>P_{t_2}(s)$ the convergent pressure generating series satisfies
$$
 \sum_{n\ge0}Z_n(t_2,s)e^{-zn}
 \ge \sum_{k\ge1}\left(4^{-2s}A(z)I(z)\right)^k,
 \qquad I(z)=\sum_{v\in\mathcal I}\ell_v^s e^{-z|v|}\ge he^{-zL}.
$$
The lower product bound permits one factor of $4^{-s}$ per concatenated component, using $2k$ rather than $2k-1$ as a weaker bound. Uniqueness of parsing prevents counting one word twice even across different numbers of pairs or lengths. In particular $4^{-2s}A(z)I(z)<1$.

If $h\to0$ and $hL\to0$ in a family of such problems (with the same compact $t$ subinterval), then
$$P_{t_2}(s)\ge c_0h,\qquad d(t_2)-d(t_1)\ge c_0h/\log16,\tag{3}$$
for some fixed $c_0>0$ and all sufficiently small $h$. Indeed if $P_{t_2}(s)<z=c_0h$, (2) and $I(z)\ge h/2$ for small $h$ would give $4^{-2s}A(z)I(z)\ge c'/(32c_0)$, contradiction for sufficiently small fixed $c_0$. The pressure slope bound then yields the dimension inequality. Nothing here uses a geometric theory of renewal beyond the elementary lower concatenation inequality.

## 2. Explicit protected binary marker supply at 4.1

Set $q=41/10$ and $\sigma=7/50=0.14$. Use only the following four synchronized return pairs, known in the [binary 4.1 study](../../research/2026-11-24-near-4p1/binary-exact-fiber.md):
$$
\begin{array}{c|c}
P & Q\\\hline
12221&22112\\
1221122&2212211\\
122111112&221211111\\
122111212&221212111
\end{array}
$$
All arms are binary, so *every* noncentral position whose digit is 1 or 2 is safely below 4 even with arbitrary ternary exteriors. We do not need completeness of this four-pair classification for the present theorem.

Write $K$ for the Cantor set of binary fractions obtained from infinite concatenations of the four left code words $P$. The right code is matched in the same order. The exact relations
$$
 T(v)=(9-7v)/(8v+4),\qquad (11/10)-F_{12}(v)=F_{21}(T(v)),\qquad
 T F_P=F_QT
$$
ensure that with stems 12 and 21, every pair is an equality witness. More explicitly start at $v=1/2$ and $T(v)=11/16$ in the invariant binary hull $J=[1/3,3/4]$. Iterate a finite prefix of matched return words on this pair and let the prefix length tend to infinity. Shrinking of the CF cylinders and continuity of $T$ give exact equality for every infinite matched symbol sequence. The left fractions form $F_{12}(K)$, with the right fraction uniquely $11/10-x$ for every such fraction $x$.

The small [exact independent check](check-binary-insertion.py), [output](binary-insertion.json), verifies all identities as rational matrix proportionalities, both prefix-free code lists, invariant hull, and pairwise separated left branch images. It also verifies by integer 25th-power comparisons that the sum of lower bounds on
$$m_P^\sigma=\left(\min_{z\in J}|F'_P(z)|\right)^{7/50}
=(c_P\cdot3/4+d_P)^{-7/25}$$
is $1.027368>1$ (individual rounded-down millionths 364525, 251671, 215735, 195437).

Choose a Bernoulli measure on infinite left code symbols with probabilities proportional to $m_P^\sigma$. Then the mass of a code cylinder is at most the product of these minima to the power $\sigma$, hence at most $C\ell_{12W}^{\sigma}$ when the finite return-word concatenation is $W$ and the stem 12 is included. For this last comparison, the product of minima is bounded by the maximum derivative of the composition $F_W$, at most $\ell_W$, and $\ell_{12W}\ge\ell_{12}\ell_W/4$.

Fix a small constant $\theta>0$. At scale $r>0$ stop separately along each infinite left code at the first whole return block with $\ell_{12W}\le\theta r$. Because the code words have bounded length, the lower product bound gives
$$c_1\theta r<\ell_{12W}\le\theta r$$
for fixed $c_1>0$. The total Bernoulli mass is 1, so the number of stop code words is at least $c_2 r^{-\sigma}$. The code stop family is prefix-free in the return-code alphabet. Distinct stopped cylinders are separated by $c_3\theta r$ in the fractional coordinate: their common code prefix, followed by the fixed stem, has scale above $\theta r$, and the first differing return branches have disjoint images separated by a fixed positive gap. The derivative lower bound transports that gap.

In each stopped cylinder, choose two fixed distinct legal extensions of the return code (for example, repeat the first return forever or repeat the second return forever). Their fractional values after the stopped prefix, in increasing order $x_-<x_+$, satisfy
$$c_4\theta r < x_+-x_-\le\theta r$$
with $c_4>0$ fixed by their separation and the lower derivative bound. Form mixed exact-arm pairs $(x_+,11/10-x_-)$ and $(x_-,11/10-x_+)$. Their central heights differ from $q$ by positive and negative magnitudes, respectively, between $c_4\theta r$ and $\theta r$. All remaining digits are binary. For either sign, different stop code choices give separated left fractional values, independently of the corresponding right choices.

Take $\theta<1/4$. To produce finite marker words, preserve in each of the two binary arms the first digit prefix whose scale becomes at most $\kappa r$, for a sufficiently small fixed $\kappa>0$ satisfying $2\kappa<c_4\theta/2$ and $\kappa<c_3\theta/2$. Concatenate the reversed fixed left prefix, the digit 3, and the fixed right prefix. Arbitrarily changing further tails to ternary now alters the central height by at most $2\kappa r$. Thus for $(t_1,t_2)=(q,q+r)$ use the positive sign, and for $(q-r,q)$ use the negative sign: in each case the central height is strictly between $t_1$ and $t_2$ under all exteriors. Other positions have digit 1 or 2 and are uniformly below 4. These finite markers satisfy the deterministic decoding rule, which simply reads both arms from the center until the first digit stop scale $\ell\le\kappa r$. No code choices outside each fixed marker need to be recovered.

There are at least $c_2r^{-\sigma}$ distinct marker words: the left fractional values originating in different code stop cylinders have separation $>2\kappa r$, hence cannot yield identical fixed digit prefixes of scale $\le\kappa r$. Both preserved arm scales are in $(\kappa r/16,\kappa r]$. Their combined marked scale is comparable to $r^2$ by the product bounds and the fixed central digit 3. All marker lengths are $O(1+\log(1/r))$. Therefore at any $s\in[.55,1]$,
$$\sum_{v\in\mathcal I_r}\ell_v^s\ge c_5 r^{2s-\sigma}.$$
Here the scale comparison constants may be small but are independent of $s,r$.

Apply (3) with $h=c_5 r^{2s-\sigma}$, $L=O(1+\log(1/r))$, and $s=d(t_1)$; $hL\to0$ uniformly. As $d(q-r)\le d(q)$, both signs yield the following uniform lower bound.

**Corollary (independently checked).** For small $r>0$,
$$
 d(q+r)-d(q)\ge c_6 r^{2d(q)-0.14},\qquad
 d(q)-d(q-r)\ge c_6 r^{2d(q)-0.14}.
$$
Combining with the independent upper bound $O(r^{1.005})$ in the grid theorem gives genuine strict variation at both sides on every sufficiently small scale, together with the derivative zero. This still permits plateaus on intervals strictly on either side of $q$ and shrinking relative width; it establishes no contained interval and no absence of accumulating gaps. In particular it is not the exact exponent $2d(q)-\dim_H D_q$ proposed in #130.

### Replay

```sh
D=theory/verified
python3 -B "$D/check-binary-insertion.py" | diff -u "$D/binary-insertion.json" -
```
No other computations are used here besides those in the common grid proof. The independent check uses a tighter integer grid than the earlier binary-code certificate; the code completeness and near-height theorem of that older study are not required.

## 3. Reduction of the unresolved sharper exponent

This argument isolates exactly what would suffice to recover the stronger assertion in the #130 pressure proof, without any special-cut language comparison. Suppose for some $\delta>0$ the exact fiber admits readable markers with total weight $\gg r^{2s-\delta}$ and length $O(\log(1/r))$ uniformly for each sign as above. Then (3) gives the sharp-power **lower** estimate. If additionally all actual near-height pairs with global height $\le q+r$ have $N_r=O(r^{-\delta})$ (e.g. audited proximity to an Ahlfors $\delta$-regular exact fiber), equation (1) gives the matching upper estimate. On the negative side, the exponent at $d(q-r)$ can be compared to that at $d(q)$: the grid theorem already gives uniform Hölder continuity, so powers $r^{2(d(q)-d(q-r))}$ are bounded away from zero and infinity. Thus the remaining exact-sharp burdens reduce to the full fiber regularity/proximity and readable-marker supply at its full dimension. The four-branch proof handles the background languages and pressure increase on both sides without the seven-word cutting and separate small-complement estimates. This is a conditional simplification of the stronger proposal, not an independent certification of the full exact-fiber classification or the 358 switching cases on which that proposal relies.
