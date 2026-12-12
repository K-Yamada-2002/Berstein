# Common maximal gaps and Cantor sets in the boundary below 4.1

The [larger constructions](larger.md) give the strongest lower bounds
on the common boundary. They reach $112/629$ in the first two intervals
and **$514/2147>0.2394$** in the third. We first give the binary
construction, which has two explicit maximal gaps at **every** node
and a stronger uniform estimate for the size of the holes.

**Computer-assisted theorem, 2026-12-12.** In each of the three intervals
$I_P$ below there is a Cantor set $K$ contained in
$L\cap M\cap\partial L\cap\partial M$. Every point of $K$ is a limit of
infinitely many distinct maximal gaps common to the two classical spectra.
Each such $K$ satisfies

$$
 0.103879 < \frac{158}{1521}\le \dim_H K
 \le \frac{83}{799}<0.103880 .
$$

In fact, for each $y\in K$ and every $0<r\le |I_P|$, the ball $(y-r,y+r)$
contains an open interval of length at least $r/1000$ missing both spectra.
The dimension upper bound applies only to the constructed sets. The lower
bound applies to the common boundary even in arbitrarily small neighborhoods
of any of their points. All three constructions are **below** the proposed
Berstein interval.

| Outward arms $u/v$ | Lower end of $I_P$ | Upper end of $I_P$ |
|---|---|---|
| `1211331 / 2132121` | 4.080492608209746671580830524482… | 4.080492609606682987500609898702… |
| `123312121 / 211113321` | 4.080623129482949795621550791401… | 4.080623129548243567697436358835… |
| `123312211132 / 21111321321111` | 4.080629746426110788998285589315… | 4.080629746426410048321588917924… |

The first two start at the right endpoints of
[g491 and g623a](../2026-12-09-gap-40806-five/README.md). The third ends
at the left endpoint of [gap 3](../2026-11-23-below-4p1-gaps/README.md).
These earlier gaps suggested where to look. All checks below start afresh
from the digits. No claim of priority is made.

## The two letters and the endpoints

Use $F_d(x)=1/(d+x)$ and $F_{ab}=F_a\circ F_b$ for concatenation.
The empty word acts by the identity. Use two blocks $P=3313$ and $B=313$.
Define the positive fixed points $t$ of $F_P$ and $s$ of $F_{1333}$.
The following four tails suffice.

$$
 t=\frac{\sqrt{2805}-45}{26},\qquad
 \ell=F_B(t),\qquad h=F_{3312}(s),\qquad v_0=F_{312}(s),
 \qquad s=\frac{\sqrt{2805}-33}{26}.
$$

For any row in the table and any $W\in P\{P,B\}^*$ write
$f=F_{uW},\ g=F_{vW},\ A(x,y)=3+f(x)+g(y)$ and
$\Phi_W(x)=A(x,x)$. Put $I_W=\Phi_W([\ell,t])$. Both arms have the
same orientation by parity. The exact order

$$
 \ell < F_B(\ell) < v_0 < h < F_P(\ell) < t
$$

places the disjoint children $I_{WB},I_{WP}$ against the two ends of
$I_W$. For each $D=P,B$ set
$(z_P,m_P)=(t,h)$ and $(z_B,m_B)=(\ell,v_0)$. Take the open interval
between the following two numbers, sorting them by value.

* The inner edge of the child is $\Phi_W(F_D(\ell))$.
* For the first row take $A(z_D,m_D)$. For rows two and three take
  $A(m_D,z_D)$.

**Each such open interval is a full connected component of both
$\mathbb R\setminus M$ and $\mathbb R\setminus L$.**
All its endpoints belong to $\mathbb Q(\sqrt{2805})$.
For instance $W=D=P$ in row one gives the gap
$(4.080492608210244330645236012108\ldots,
4.080492608212721292471805596426\ldots)$.
The [report](verification.json) gives both initial gaps in each row.
The displayed decimals throughout this note truncate the exact endpoints.

## Why other sequences cannot fill these gaps

A Markov value in $(4.08,4.081)$ has a two-sided realization attaining
the maximum at the origin. Indeed, the digits are bounded by 4, so a
digit 4 would have height at least $4+2/5$. Translate a ternary sequence
to a sequence of positions approaching the supremum and take a convergent
subsequence in the compact digit shift. Heights are continuous since
cylinders shrink. Likewise at a one-sided limsup in this range the digits
are eventually at most 4. Taking the two-sided limit along positions
approaching the limsup realizes a Markov value with no larger height at
any fixed offset. This proves the exclusion for $L$ as well.

All ternary fractional tails are in $J=[5/19,19/24]$. One can first
bound them by $[1/4,4/5]$, improve the lower bound to $5/19$, then the
upper bound to $19/24$. The three digit cylinders in $J$ are disjoint
and ordered. A digit 1 or 2 cannot realize the maximum here.

**Forcing the first block.** From the marked 3 grow both sides by one
digit in all nine ways. At any visible position, enclose its height
by applying the known digits to the two endpoints of $J$ on each side.
Intersect the marked enclosure with an outward rational enclosure of
$I_P$ obtained using twelve periods at both ends. Reject an empty
intersection or a competing 3 whose lower height exceeds its upper end.
Stop a branch as soon as its two arms start with $uP,vP$ in either order.
There are no remaining branches by radii 12, 14 and 18 respectively.
Thus up to reflection we have forced these prefixes for the entire closed
root interval. No initial word restriction is used.

**What may follow $W$.** In either arm the previous five digits are
`13313`, `23313` or `33313`. Appending either block preserves this list.
Write $x$ for the actual continuation value. Then

$$
 \ell\le x\le t,\qquad
 x\le h\ \text{if it does not start with }P,\qquad
 x\ge v_0\ \text{if it does not start with }B .
$$

To see this, compare at the first differing digit in the alternating
order, first preferring smaller digits for an upper bound. In the last
two comparisons discard trials that already start with the excluded
block. For every improving change in each context the final six digits
are one of

```text
133131  133132  233131  233132  333131  333132  312131  312132
```

The fifth digit of every word has height strictly above 4.081 even
with arbitrary ternary ends. See `deviations` in [verify.py](verify.py)
for all eight rational lower bounds. For a preperiod of length $p$ it
suffices to check zero-based change indices $0\le i<p+5+4$. After five
periodic digits the context repeats with period four, preserving parity
and the outcome of the initial block test. This proves all four comparisons
without any assumption on the future digits.

**Uniform separation at every level.** Assume that realizations in
$I_W$ have been forced to start with $uW,vW$ up to reflection. Measure
distance from $\Phi_W(z_D)$ into $I_W$. Write
$\Delta_f(x,y)=|f(x)-f(y)|$. If both arms continue with $D$ the new
tail bounds give a height in $I_{WD}$ at distance at most

$$
 a_D=|I_{WD}|=\Delta_f(z_D,F_D(\ell))+\Delta_g(z_D,F_D(\ell)).
$$

Otherwise one arm must move at least to $m_D$ and the other cannot
compensate. The distance is at least

$$
 b_D=\min\{\Delta_f(z_D,m_D),\Delta_g(z_D,m_D)\}.
$$

Here $b_D>5a_D$ **uniformly in $W$**. For a proof use the matrix product
$M_w=\prod_{i\in w}\left(\begin{smallmatrix}0&1\\1&i\end{smallmatrix}\right)$
in digit order. Write $(c,d)$ for the bottom row of $M_u$, and $d_W$ for
the lower right entry of $M_W$. Multiplication gives the lower right
entry $d_W(d+c\eta)$ of $M_{uW}$ with $\eta=F_W(0)$. The bottom row
ratio is $r_f=F_{\mathrm{rev}(W)}(c/d)$ by transposing the product.
Since the determinant has magnitude one,

$$
 d_W^2\Delta_f(x,y)=
 \frac{|x-y|}{(d+c\eta)^2(1+r_fx)(1+r_fy)}.
$$

Use $\eta\in F_P([0,1])$ and $r_f\in F_B([0,1])$ since $W$ starts
with $P$ and ends in the palindrome $B$. Apply the same formula to
$g$. The common $d_W^2$ cancels. The function `scaled` bounds the
numerator by rational differences and each positive denominator factor
by its extreme corners. The smaller arm is separated strictly from the
other in every case.

| Row | Arm attaining $b_D$ | Lower bound for $b_P/a_P$ | Lower bound for $b_B/a_B$ |
|---|---|---:|---:|
| 1 | second | 5.962 | 5.964 |
| 2 | first | 6.156 | 6.158 |
| 3 | first | 7.180 | 7.183 |

Consequently every realization in the closed child must continue on
**both** arms with $D$, proving the induction. The open distances
$(a_D,b_D)$ are excluded. The mixed value $A(t,\ell)$ lies strictly
between the two open gaps with room on both sides, since changing a
single arm all the way from one end to the other exceeds the corresponding
$b_D$. Each deeper gap lies inside its own child. Thus all the listed
open gaps are distinct.

## Attainment on both spectra

Allow either arm, independently, to start with its prescribed prefix
including the first $P$, followed by arbitrary blocks $P,B$. Allow an
infinite block sequence or a finite one followed by any of $t,h,v_0$.
This includes $\ell$ as $B$ followed by $t$. Each residual tail lies
in $[\ell,t]$ by the displayed order and nested intervals. Thus the
marked height lies in $I_P$, above 4.08.

Every **other** height is strictly below 4.08. Use radius-four windows
with exterior bounds $J$. The eight noncentral windows meeting the mark
are fixed. For windows entirely in one arm the following finite check
also includes the cuts needed for $L$.

* Append zero through four arbitrary blocks, then one of the three
  endings. For $t$ append `3313` four times then `33`. For $h,v_0$
  append the respective stem and `1333` four times. Append nine 2s.
* Check every nine-digit window in those arms. A nine-digit window
  can meet at most four variable blocks since each has length at least
  three. Extra earlier or later blocks can be omitted for that window.
  The periodic stretches show every phase, both junctions, and are
  long enough to separate the two junctions. The cuts end in `1333`.
  Reversals have the same central height.

The three checks use 59, 66 and 79 distinct oriented windows.
An independent check closes the last eight digits under block transitions.
The marked maximum gives membership in $M$. For $L$, concatenate growing
centered blocks with long runs of 2s, reversing the left arm. Increase the
periodic tails to the cut phases above. On an infinite block arm copy
successively more blocks before appending the $t$ ending. All noncentral
windows still satisfy the bound, including windows at the joins. One-sided
initial effects vanish by cylinder shrinking. The marked heights tend
to the required value, so the limsup equals it.

This realizes the two ends of each excluded interval, proving maximality.
All these realizations use just digits 1, 2 and 3.

## Boundary, scales and dimension

Let $C$ be the set of tails coded by infinite words on $P,B$ and
$K=\Phi_P(C)$. The two disjoint child intervals and contraction give a
Cantor set. The two terms of $\Phi_P$ have the same derivative sign
and each derivative is bounded away from zero on $[\ell,t]$. Thus
$\Phi_P$ is bi-Lipschitz there. Every point of $K$ is realized as above
and has a nested chain of intervals $I_W$ shrinking to it. Each interval
carries two new common gaps, which proves the assertion about the boundary.
Every neighborhood contains the image of an entire deeper copy of $C$.

For the scale claim set $x_0=0.2654$, $x_1=0.30625$, so
$[\ell,t]\subset[x_0,x_1]$. Each summand in $\Phi_W$ has minimum
absolute derivative divided by maximum at least
$((1+x_0)/(1+x_1))^2$, since its bottom row ratio is between 0 and 1.
The same is true of their sum. For the bottom row $(c_D,d_D)$ of a
single block $D$, this gives

$$
 \frac{|I_{WD}|}{|I_W|}
 \ge \left(\frac{1+x_0}{1+x_1}\right)^2\frac{1}{(c_Dx_1+d_D)^2}
 >\frac1{3000}.
$$

Given $r$ as in the theorem take the first interval on the point's
chain of length $a\le 9r/10$. Its parent has length greater than
$9r/10$, so $a>3r/10000$. The neighboring gap from the parent has
length greater than $4a$, and its near end is at most $a$ from the
point. At least $r/1000$ of that gap fits inside the ball.

To bound dimension change coordinates by $\psi(x)=x/(1+\rho x)$ with
$\rho=531/2000$. This is bi-Lipschitz on $[x_0,x_1]$. The absolute
derivative of $\psi\circ F_D\circ\psi^{-1}$ at $\psi(x)$ is

$$
 \left(\frac{1+\rho x}{cx+d+\rho(ax+b)}\right)^2,\qquad
 M_D=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$

The minimum $l_D$ and maximum $u_D$ on the enlarged interval occur at
the endpoints. With $\alpha=158/1521$ and $\beta=83/799$, integer
powers give the following strict inequalities, in order $P,B$.

$$
 (l_P^\alpha,l_B^\alpha)>(438328,561673)/10^6,\qquad
 (u_P^\beta,u_B^\beta)<(438326,561671)/10^6 .
$$

The upper costs sum to less than one. At depth $n$ the sum of the
$\beta$ powers of cylinder diameters is bounded by the initial diameter
to that power times $(u_P^\beta+u_B^\beta)^n$, which tends to zero.
For the lower bound take independent block probabilities proportional
to $438328,561673$. Each probability is less than $l_D^\alpha$.
Stop a word as soon as the product of its lower derivative bounds drops
below $\delta$. Its mass is at most $\delta^\alpha$, while its interval
has length at least $\delta\min_D l_D$ times the initial diameter.
These stopped intervals have disjoint interiors. A ball of radius
$\delta$ therefore meets only a bounded number of them, uniformly in
$\delta$. The resulting mass bound implies a positive lower bound on
the sum of the $\alpha$ powers of diameters in any sufficiently fine
cover of the set. This proves the dimension bounds.

## Research record and reproduction

Base Berstein `51c1d64728649080428ce31b5e9aff7b1cdb4333`, read-only
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. Run locally from
the repository root with Python 3.10+ and Node.js.

```sh
here=research/2026-12-12-repeated-gaps
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
python3 -B "$here/larger.py" | diff -u "$here/larger.json" -
node "$here/audit.mjs"
node "$here/audit.mjs" PBBP
```

The [rational replay](verify.py) completed including both uniform
separations, the scale estimates and the dimension comparisons.
The [second replay](audit.mjs) independently checks the three forced
prefixes, the improving changes and every noncentral window with
directed integer arithmetic at scale $10^{60}$. It also checks the
displayed endpoints by exact quadratic arithmetic. The optional argument
is an address **after** the mandatory initial $P$, so `PBBP` asks for
$W=PPBBP$. Each output pair is in increasing order and a triple of
integer strings $[a,b,c]$ means $(a+b\sqrt{2805})/c$. The keys
`3313` and `313` select the adjacent child. Neither replay is a formal
proof in Lean.

The initial test used only repeated $P$ and a deeper starting prefix.
The three possible contexts and the two opposite first-deviation bounds
let the proof restart after either letter. This supersedes the one-branch
test. A remaining question is whether additional blocks can be forced
inside the region between the two gaps at each level. No classification
of that intermediate region, or of the rest of the boundary, is implied.
