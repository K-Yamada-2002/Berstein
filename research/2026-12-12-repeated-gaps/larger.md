# Larger Cantor sets in the common boundary

Use the same three root intervals and notation as in the
[binary proof](README.md). In each row use the indicated alphabet
$\mathcal A$ of **blocks**. Let $C_{\mathcal A}$ be the continued-fraction
tails obtained by infinite concatenation, and let $K^+=\Phi_P(C_{\mathcal A})$.
The following bounds concern $K^+$ in the corresponding row.

| Rows | Blocks in order | Lower bound for $\dim_H K^+$ | Upper bound |
|---|---|---|---|
| 1 and 2 | `3313`, `313`, `331213`, `31213` | $112/629>0.17806$ | $427/2398<0.17807$ |
| 3 | `3`, `3123`, `313` | $514/2147>0.2394$ | $159/664<0.23946$ |

**In every case $K^+\subset L\cap M\cap\partial L\cap\partial M$.**
Each point is a limit of infinitely many distinct common maximal gaps.
In particular the common boundary has Hausdorff dimension at least
$514/2147$ in every neighborhood of
$4.080629746426410048321588917924\ldots$. This is the old endpoint
$\Phi_P(t)$ in row three. Indeed $P=3B$, so every binary path is
also an allowed path in the new system. No upper bound on the dimension
of the whole boundary is asserted.

## Why the short blocks work

Write $Z=[0.2654,0.30625]\supset[\ell,t]$. Each block map preserves
both intervals. The block images of $Z$ within a row are pairwise
disjoint. This uses the actual intervals, even though `3` is an
initial digit of both other blocks in row three. The three endpoint
identities are $F_P(t)=t$, $F_B(t)=\ell$ and $F_3(\ell)=t$.
All other endpoint comparisons are strict and checked with rational
enclosures.

Take $W\in P\mathcal A^*$. As before $I_W=\Phi_W([\ell,t])$.
We show that every maximizing realization with value in $I_W$ has
outward prefixes $uW,vW$ up to reflection. The binary root test
establishes the base $W=P$. Suppose these prefixes are known and
we seek a value in $I_{WE}$ for $E\in\mathcal A$.

* In rows 1 and 2 add the context `31213` to `13313`, `23313` and
  `33313`. These four contexts are preserved by all four blocks.
  For the new context the same improving first-difference test for
  $t$ and $\ell$ uses only the eight original excluded words.
  Consequently the actual continuation of either arm is in $Z$.
  If it starts with any block $D\in\mathcal A$, its value is in
  $F_D(Z)$ by the same reasoning one block later.
* Row 3 requires a weaker hypothesis. Every $W$ ends in 3. If the
  continuation on one arm begins with $B=313$, the last five digits
  then have the form `d3313` with `d` a digit. Thus the continuation
  starting with this $B$ lies in $F_B(Z)$. Before this test use the
  full ternary range $J$. In particular a digit 3 by itself does
  **not** impose a bound $Z$ on the next digits of a hypothetical
  witness.

Here is an exact test uniform in all preceding $W$. Choose $z$ at the
midpoint of $F_E(Z)$. Divide signed differences from $\Phi_W(z)$ by
$g'(z)$, where $f=F_{uW}$ and $g=F_{vW}$. For actual tail arguments
$x,y$ the result is

$$
 \frac{3+f(x)+g(y)-\Phi_W(z)}{g'(z)}
   =R\,D(x,r_f)+D(y,r_g),\qquad
 D(q,r)=(q-z)\frac{1+rz}{1+rq}.
$$

Here $r_f,r_g$ are the two bottom row ratios. They lie in $[1/4,1/3]$
since $W$ ends in 3. For the bottom rows $(c,d)$ of $M_u$ and $(e,h')$
of $M_v$ the derivative ratio satisfies

$$
 R=\frac{f'(z)}{g'(z)}
 =\left(\frac{eF_W(z)+h'}{cF_W(z)+d}\right)^2>0,
 \qquad F_W(z)\in F_P(Z).
$$

The common derivative of $F_W$ cancels. The range of $R$ is bounded
by the endpoint quotients since this is the square of a positive
fractional-linear function. The function $D$ increases in $q$ and
decreases in $r$ by differentiation. Its $r$ derivative is
$-(q-z)^2/(1+rq)^2$. Enclose both terms independently, observing the
sign when multiplying by the positive interval for $R$.

First enclose the target using $x,y\in F_E(Z)$. Starting with two
empty continuations, extend the shorter by one digit in all three
ways. Intersect the resulting ternary cylinder with the appropriate
bounds above. Discard empty intersections and sums strictly separated
from the target. Stop a branch as soon as **both** sides start with
$E$. The depth limits are failure conditions only. The exact check
exhausts all other branches with these maximum depths in block order.

| Row | Maximum digits inspected on either arm | Nodes examined across all blocks |
|---|---|---:|
| 1 | 4, 3, 6, 5 | 124 |
| 2 | 4, 3, 6, 5 | 136 |
| 3 | 1, 5, 3 | 84 |

This proves the induction. In particular it rules out a change on
one side compensated by a different block on the other, including
the middle children of the larger alphabets.

## From forced blocks to gaps and dimension

The finite membership check now uses a queue of the last eight digits
at every possible block boundary, starting with each root arm including
$P$. Append every block to every reachable suffix and retain the new
suffix. Also check every exit to the three periodic endings $t,h,v_0$
and the seams to all 2s, as in the binary argument. Every length-nine
window is seen either at the center, in the initial arm, on one of
these transitions, or at an exit. The 71, 78 and 206 distinct windows
respectively all have central upper height below 4.08. The same growing
block argument realizes the limit along every infinite address in
both spectra.

For each $W$ go to the forced child $WB$. Its suffix has the form
`d3313`, so the two extremal comparisons and both first deviations
from the binary construction apply. The word $WB$ starts with $P$ and
ends with $B$, exactly the two requirements in the estimate
$b_D>5a_D$. Thus **both maximal gaps** given by the binary endpoint
formulas at node $WB$ are valid. Their endpoints use the legal exits
above. In row three the further block $P$ can be written as `3`
followed by $B$.

For any path take such gaps at successively longer prefixes.
Their diameters tend to zero and they converge to the given point,
so there must be infinitely many distinct ones. More quantitatively,
for $0<r\le |I_P|$, take the first $I_W$ on that path with
$|I_W|<r$. The same derivative distortion estimate as in the binary
proof gives $|I_W|\ge r/N$, with $N=50000$ for rows 1 and 2,
$N=2000$ for row 3. A $B$ child always has more than $1/300$ of the
parent length. The maximal gap adjacent to $I_{WBB}$ inside $I_{WB}$
therefore has length greater than $4r/(300^2N)$ and lies entirely in
the radius-$r$ ball.

For dimension apply the coordinate change and covering argument of the
[binary proof](README.md#boundary-scales-and-dimension). The table
lists the parameter $\rho$ of $\psi(x)=x/(1+\rho x)$ and the rational
comparison vectors in millionths, in the block order above. The
exponents are the lower and upper bounds in the first table.

| Rows | $\rho$ | Lower vector | Upper vector |
|---|---|---|---|
| 1 and 2 | 0.2655 | 243222, 372037, 152094, 232653 | 243214, 372029, 152092, 232651 |
| 3 | 0.3028 | 564360, 171019, 264636 | 564288, 170967, 264723 |

The lower vector sums to more than one and is strictly below the vector
of minimum absolute derivatives raised to the lower exponent. The
upper vector sums to less than one and strictly dominates the maximum
absolute derivatives raised to the upper exponent. All comparisons
use integer powers. The resulting Cantor sets and every cylinder copy
have the indicated bounds, since each fixed prefix and $\Phi_P$ are
bi-Lipschitz on the relevant intervals.

## Reproduction and scope

Same source pins as in the [binary record](README.md#research-record-and-reproduction).
The extension and finite checks were completed locally on 2026-12-12 JST.
Run from the repository root.

```sh
here=research/2026-12-12-repeated-gaps
python3 -B "$here/larger.py" | diff -u "$here/larger.json" -
node "$here/audit.mjs"
```

[Exact rational tests](larger.py) · [Results](larger.json) ·
[Second audit](audit.mjs). The second audit refines both arms
simultaneously with nine choices and uses direct denominator recursion
and integer bounds at scale $10^{60}$. It agrees on all depth limits,
window counts and strict height tests. The dimension tests are in the
Python verification.

The four-block trial on row three left possible compensations
`3313 / 33122` and `313 / 3122` in a coarse test. This was inconclusive.
Inspecting returns of the form `33313` and `3123313` suggested using
the shorter blocks directly, with a return to the old context after
`313`. The resulting proof does not rely on excluding those two coarse
pairs. The next question is whether mixed choices of unequal blocks can
also force further common gaps. No computation here classifies all of
$I_P$ or gives any exclusion in the conjectured range.
