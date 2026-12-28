# Changing the two most recent digits

This implements a case of the [return principle with rewrites](../../theory/verified/2026-12-26-projective-returns/return-with-rewrites.md).
The actual words, and in particular their actual last digits, are
kept throughout. A pair of labels with the same allowed future may
have different inverses for the operation of removing the last digit.

## From physical prefixes to four coordinates

Use $F_d(z)=1/(d+z)$ and $F_U$ for compositions in reading order.
The states are the longest suffix labels of [mid.json](mid.json).
The three forbidden factors are `1313`, `3131` and `21312`.
[return_map.py](return_map.py) checks the stated transitions on
all legal histories of length 1 through 4. Longer histories have
the same transitions as their last four digits.

At a given step let $U,V$ be the current words, at states $i,j$.
The reversed fraction $v=[0;U^{\rm rev}]$ is the ratio of the
bottom-left and bottom-right entries of $F_U$. Each state has
an interval of such shapes in `shapes`, divided by $S=2^{40}$.
We verify the actual immutable starting shapes, and the inclusion
$F_d(I_h)\subset I_i$ on every edge $h\xrightarrow{d}i$.
Here $I_h$ is the interval for state $h$.

Let $C_i$ be the increasing chart with entries $(a,b,c,d)$ from
`charts`. Its image of $J=[1/4,4/5]$ contains
$[-1/2-10^{-10},1/2+10^{-10}]$ in the interior. For tail variables
$x,y$ write $X=C_i(x)$, $Y=\sigma C_j(y)$,
$\sigma=(-1)^{|U|+|V|}$. In the first coordinate the denominator
of $F_U C_i^{-1}$ divided by its value at zero is $1+kX$ with
$$
 k=\frac{dv-c}{a-bv}.
$$
The denominator at zero, using the adjugate of the chart, is
positive. The function of $v$ is increasing. The second denominator
is $1+\ell Y$, where the analogous coefficient is multiplied by
$\sigma$. Both absolute coefficients are below $1/20$ on all
allowed shape intervals.

Subtract the values at zero, and multiply the central equation
$F_U(x)+F_V(y)=T-3$ by $(-1)^{|U|}$. Up to positive scale it becomes
$$
 \frac{\alpha X}{1+kX}+\frac{\beta Y}{1+\ell Y}=Z
 \qquad(\alpha,\beta>0).
$$
After clearing denominators write it as $PX+QY+GXY=Z$. Then
$$
 P=\alpha-Zk,\qquad Q=\beta-Z\ell,\qquad
 G=P\ell+Qk+Zk\ell. \tag{1}
$$
Exchanging the arms means interchanging $P,Q$ and multiplying
$G,Z$ by $\sigma$, since the new coordinates are $(\sigma Y,\sigma X)$.

## Four membership tests suffice for a physical pair

Normalize by $P+Q=1$, exchanging arms as needed. Use the 20 bins
between consecutive `cuts` divided by $S$ up to $1/2$.
Row $20(2(10i+j)+e)+s$ of [mid.txt](mid.txt), with $\sigma=(-1)^e$,
lists pairs $a,b$ before the bar. A pair has four tests
$$
 c_s(P+Q)\le S Q\le c_{s+1}(P+Q),\qquad
 f(a/112-1/2)\ge0,\quad f(b/112-1/2)\le0,
 \qquad f(z)=Z-(P+Q)z-Gz^2 .
$$

The tests themselves imply $P+Q\ge0$. Equality gives $P=Q=0$
and $|Z|\le |G|/4$, impossible by (1) and $\alpha>0$.
After normalization $P,Q>1/10$ and
$$
 |G|\le1/20+|Z|/400,\qquad
 |Z|\le0.5000000001+0.5000000001^2|G|.
$$
Consequently $|G|<0.052$, $|Z|<0.514$ and
$0.074<\alpha,\beta<1.03$. These bounds allow enlarging the $Q$
and diagonal limits on the parent by $10^{-10}$ on each side.
There is a unique diagonal zero between the two limits since
$z+Gz^2$ is strictly increasing there.

## Conditional parent cells

Suppose $U=U_0d$ with predecessor $h$ before $d$, and similarly
$V=V_0e$ with predecessor $l$ before $e$. Compute the two ranges
$[k_-,k_+]$, $[\ell_-,\ell_+]$ using $F_d(I_h)$ and $F_e(I_l)$.
In (1) both partial derivatives of the right side are positive
for all choices in these ranges, since $P,Q>1/10$ and $|Z|<0.514$.
Enclose $G$ between the two linear expressions
$$
 P\ell_-+Qk_-+Zk_-\ell_-\quad\text{and}\quad
 P\ell_++Qk_++Zk_+\ell_+ .
$$
No enlargement of this last pair of faces is needed. Conversely
every point cut out by these two bounds and the four enlarged
tests in the normalized hyperplane satisfies the same bounds on
$|G|,|Z|$ by the two displayed inequalities. Thus each pair of
opposite planes is strictly separated throughout the cell. A vertex
of this bounded intersection must meet one plane from each pair.
For any choice of three sides the solution is
$$
 G=\frac{P\ell+Qk+zk\ell}{1-z^2 k\ell},\qquad Z=z+Gz^2.
$$
All eight solutions obey the inequalities, with the other three
strict by the same bounds. They are the eight vertices of a
full-dimensional cell. The checker uses integer homogeneous rays.

## Legal moves and two checks

One move replaces $d,e$ with nonempty words $u,v$ such that
$1\le |u|+|v|-2\le7$. Start the new paths at **the supplied
predecessors** $h,l$. Discard illegal moves. Let $i',j'$ be their
actual terminal states and $\tau=\sigma(-1)^{|u|+|v|-2}$.
With $D_s=\operatorname{diag}(s,1)$ put
$$
 A=C_i F_d^{-1} F_u\operatorname{adj}(C_{i'}),\qquad
 B=D_\sigma C_j F_e^{-1} F_v\operatorname{adj}(C_{j'})D_\tau.
$$
The coefficients of the new equation are given by
$$
 H'=(-1)^{|u|-1}A^tHB,\qquad
 H=\begin{pmatrix}G&P\\ Q&-Z\end{pmatrix}.
$$
This is an identity of cleared matrices. In the physical prefix
products both old charts cancel up to **positive** determinants,
and $F_dF_d^{-1}=F_eF_e^{-1}=1$. No inclusion of the new cylinders
in the old cylinders is assumed. In particular no restriction from
an intermediate chart pole is introduced.

For each predecessor pair the enlarged parent is covered by the
preimages of the four original tests under legal moves and optional
exchange. Some points of these parent polytopes may not correspond
to actual prefixes. Only on a physical orbit do we infer (1) and
thus the conditional bounds for the next step. The new shape bounds
hold on that orbit by the inclusion along every edge from $h,l$.

[return_map.py](return_map.py) reuses the [integer ray splitting
algorithm](../2026-12-28-projective/cover.md#two-exact-checks)
with just the four exterior walls and the row-specific band cuts.
[alternate.py](alternate.py) separately applies the continued
fractions at 0 and 1 to obtain the four coefficients by differences,
using the literal operation $z\mapsto1/z-d$ when it removes the last
digit. It constructs the parent by triple intersections of halfspaces
and subtracts individual target cells in each order using
[planes.py](../2026-12-28-projective/planes.py).
Both checks use closed inequalities. The data comprise 4,000 rows,
6,650 bands and 47,582 cells with the predecessor pair specified.

## Infinite realization

Follow legal moves from an accepted actual entry. Each arm retains
its initial immutable part. Both lengths are nondecreasing, with
their sum strictly increasing. At every step the positive numbers
$\alpha,\beta$ are proportional, by the same factor, to the
magnitudes of the derivatives of the current prefix maps composed
with their inverse charts at zero. The charts form a fixed finite
list with nonzero derivatives of the inverses there. Each digit
contracts on $J$ by at most $16/25$, and bounded length gives
a positive lower derivative bound. The ratio bounds above therefore
force **both** lengths to tend to infinity.

All but the last digit of each arm are now permanently fixed at
that step. These nested immutable prefixes define legal infinite
arms. The current diagonal zero gives two real tails in $J$ solving
the prescribed physical equation. The immutable cylinders shrink
to the limit pair, so continuity proves the equation there.
The [separate guard check](README.md#direct-entries-and-gluing) uses
only the initial immutable parts.

For a control, $T=4.2495$ with initial words `11111` and `11122`
passes row 120, band $[2,111]$. If both words were fixed in full,
the 81 pairs of next two digits, even without any bans, would all
miss $T$ using the outer tail interval $J$. [replay.py](replay.py)
checks this failure. The actual conclusion at this entry permits
changing the last symbols. This example rules out reading the
table as a fixed-prefix assertion.
