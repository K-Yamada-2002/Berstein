# Stronger forced continued-fraction words at denominator peaks of rational-hole covers

Independent extension of the owner's rational-hole construction from
`3ef5164734b67a055364158f544887b1540ae5b3`,
[rational-hole proof](https://github.com/K-Yamada-2002/Berstein/blob/3ef5164734b67a055364158f544887b1540ae5b3/research/2026-12-29-rational-holes/README.md) (not yet on main at the
start of this run, main `d19ccc07d87c5c6aa010896b08b6cb3f4de02e92`).
The pinned upstream remains `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.

No new spectral gap, included interval, or endpoint is claimed. This
concerns necessary patterns of a hypothetical exclusion certificate in
the classical Markov spectrum, not an exclusion certificate itself.

## Result

Put
$$
 U=\bigcup_{p/q\ \mathrm{reduced}}
       (p/q-\beta_q,p/q+\alpha_q),\quad
 \beta_q=(\sqrt{t^2+4/q^2}-t)/2,\quad
 \alpha_q=(t-\sqrt{t^2-4/q^2})/2
$$
on the unit circle, optionally truncated to denominator $N$.
By the exact indefinite-form criterion in the owner's
[fixed-commit criterion](https://github.com/K-Yamada-2002/Berstein/blob/3ef5164734b67a055364158f544887b1540ae5b3/research/2026-12-28-forms/criterion.md), $t\notin M$ iff
$U\cup(t-U)$ covers the circle in the untruncated case; a truncated
cover is already sufficient for exclusion. Indeed
$|(p-qx)(p-q(x-t))|<1$ is exactly this pair of open holes, and
the complement is equivalent to the existence of a discriminant
$t^2$ indefinite form of minimum absolute value 1. Equivalently the
unimodular continued-fraction cut identity is $t/h_j$ for convergent
denominators; Legendre's criterion handles putative smaller form
values, and compactness attains a maximal central height of any
bilateral word.

In every irredundant finite cover by components of the two colors,
take a local maximum of the cyclic sequence of representative
denominators, allowing ties. A representative is the reduced center
of least denominator in its component. Write $Q$ for the middle
denominator and $a\le b\le Q$ for the outer denominators, undoing
reflection so their representatives have the same color.

* For $4.209\le t\le4.32$, the smaller representative is a proper
  convergent of the larger in its canonical finite CF. Its continuation
  begins with 3, **cannot start with 33 or 321**, and, if the extension
  consists of the single digit 3, then $Q<2b$.
* For $4.25\le t\le4.32$, also **322 is impossible**, and the single-3
  case gives $Q<15b/8$.
* Throughout the first range all component lengths are
  $<0.491/q^2$ and each facing radius $<0.265/q^2$. For
  representatives $q\ge2$, the bounds improve to $0.489/q^2$
  and $0.251/q^2$.

The owner's earlier necessary pattern only forced the first digit 3.
The new statements restrict a local obstruction even at arbitrarily
large certificate denominator. They do not assert that all
representatives avoid these words, only extensions spanning the
two same-color neighbors of a weak denominator peak.

## Exact barrier construction

For a representative $p/q$, $q\ge2$, its two Farey parents
have denominators $r,q-r<q$. Neither parent's forbidden interval
intersects the representative interval; intersection would contradict
the smallest denominator. Since $n^2\beta_n>0.21$ for all $n$
on the stated range (checked in `audit.py`), the two determinant-one
distances force $0.21<r/q<0.79$.
Take the smaller reverse ratio $\theta\in(0.21,0.5]$ and the
other ratio $1-\theta$.

Given a continued fraction for $p/q$ with reverse ratio $\theta$,
append $3,w,\overline2$, for a finite word $w$ in 1,2,3.
The resulting point lies on the appropriate side at distance
$$
 \frac{D}{q^2},\quad D=(3+\theta+[0;w,\overline2])^{-1}.
$$
It avoids the hole of a convergent of denominator $n$ iff
$A^2-tA+\sigma/n^2\le0$, where $A$ is the sum of next digit,
reverse ratio and forward fractional part, and $\sigma$ is + on the
right and - on the left. This follows by substituting distance
$1/(n^2A)$ into $n^2 h(t-\sigma h)\ge1$.
The independent verifier multiplies integer fractional-linear matrices
to enclose all suffix and reverse-ratio values with exact fractions.
The initial case $q=1$ has fixed ratios 0/1 and 1/1, with signs
respectively + and -. Both signs for all $q\ge2$ are covered by
the harder positive test. Every later sign is also treated as positive.
All infinitely many final digits 2 are covered by reverse ratio in
[0,1], tail $\sqrt2-1$ and denominator at least 3.

All hole radii are $<1/(2n^2)$. Legendre implies that a hole
containing this barrier point must be centered at one of its
convergents. Any earlier convergent other than the chosen $p/q$
has smaller denominator. In the integer alternate expansion
([p-1;1]) the other denominator-one convergent (p-1) is more
than 1/2 away (the barrier radius is <0.226). Hence the barrier
cannot belong to the chosen component; a smaller-denominator hole
also cannot belong to that component. This argument works for both
finite and infinite unions. The two barriers bound the component
diameter; it is smaller than $1/q$, giving uniqueness of the
least-denominator representative. For an open component wrapping
through 0 use a periodic real lift throughout.

The finite files record barrier words in `[q,l,h,w_left,w_right]`
order. For 4.209 the domains exactly cover every coprime reverse ratio
for $2\le q<32$, plus 290 contiguous closed subintervals of
[.21,.50] for $q\ge32$, plus the integer case. The other two
tables use exact denominators 1,2,3 and 290 subintervals for $q\ge4$.
All fixed charts use independently validated upper enclosures for both
radii and their sum; no floating-point numbers enter the proof.
Monotonicity in (t) permits reusing the barriers at every larger
height in the claimed range.

## Peak inequality and forced first digit

All component widths are <1/2. In an irredundant finite circle
cover neither color component can contain a chosen opposite-color
component. Each chosen component's two endpoints lie in distinct
opposite-color components; these are precisely its cyclic neighbors.
Indeed same-color components are disjoint, each endpoint must be
covered, and an extra opposite component meeting the interval would
have to be contained in it. Thus a cyclic alternating chain of at
least four distinct components results.

Let outer representatives be $P/a,R/b$ with the lift along the
intervening opposite-color peak component. Put $d=|Pb-Ra|>0$,
$r=a/b\in(0,1]$, $e=b/Q\le1$. The intervening peak bounds
the gap between the outer components strictly by its own length.
With $D$ the facing radius bound of the smaller representative,
$B$ the facing bound for the larger, and $W$ the width bound for
the middle, the center-distance inequality is
$$
  dr < D+(B+We^2)r^2.                                      (1)
$$
Use initially $D<.265$, $B+W<.756$.
If $r\le1/2$, this gives $dr<1/2$. If $r>1/2$ and
$d\ge2$, the inequality $2r>.265+.756r^2$ throughout
$[1/2,1]$ contradicts (1). If $d=1$ and $r>1/2$,
then $a<b$ (equal reduced denominators cannot have determinant 1
except the integer case, the same representative on the circle).
The two fractions are in the Farey-parent relation, so $r<.79$.
Now $a\ge2$ (since no integer ratio $1/b>1/2$ for $b\ge2$),
and $r>.251+.756r^2$ on $[1/2,.79]$ contradicts (1).
All these scalar inequalities are verified at the endpoints by
concavity. Hence Legendre identifies the smaller as a proper
convergent in the larger's finite CF. Its only possible alternative
noncanonical penultimate convergent has denominator at least $b/2$
and determinant 1, contradicting $dr<1/2$.

The digits of the canonical finite representative are at most 3 in
this range. At any proper convergent the representative itself lies
outside the convergent's hole, so the same quadratic inequality for
$A$ applies (allow empty tail for last digit). It gives $A<5$.
At denominator 1 the first digit 4 could only be terminal, since the
positive-sign upper root is below 4.08 and a nonempty tail is at least
1/5. But such a center distance 1/4 gives overlapping holes, because
$\alpha_1>1/4.08$ and $\beta_4>.22/16$.
If a digit 1 has already been read at denominator 1, the reverse
ratio is 1, also excluding 4. At larger denominators the inequality
gives $A<4.38$; a nonterminal 4 has reverse ratio and remaining
tail each at least 1/5 and is impossible. For a terminal 4 the
previous ratio is at least 1/4, so $r=n/b\le4/17$ where $n$
is the previous denominator. But nonintersection of the two holes
gives $r>.228+.22r^2>.228+.22(.228)^2>4/17$.
The root comparisons and rational bounds are asserted in `audit.py`.

Let $k$ be the first extension digit and $z$ the remaining
finite tail, as a reduced fraction (or 0/1 if none). Write
$S=k+\theta+z$. Then $dr=1/S$, and $d$ is precisely the
reduced denominator of $z$, by the unimodular CF matrix. Since
$dr<1/2$, $S>2$.
Equation (1) becomes
$$
  d^2(S-DS^2)<B+W e^2.                                   (2)
$$
If $k\le2,d=1$, then $z=0$ and $k=2$; the exact barrier
tests give $(2+\theta)-D(2+\theta)^2>.756$.
If $k\le2,d\ge2$, then $z\le5/6$ (since nonempty
canonical tails have digits at most 4 and last at least 2).
Use $S\in[2,2+.79+5/6]$ with $D<.251$ when $a\ge2$;
at $a=1$ use [2,2+5/6] with $D<.265$ for the integer
canonical side, and [2,3+5/6] with $D<.226$ for its alternate.
At both endpoints of every range $S-DS^2>.756/4$, as asserted
in `audit.py`); concavity covers the interior. This again
contradicts (2). Hence $k=3$ and $b\ge3a\ge3$.

Consequently $B<.251,W<.489$, so (2) has right-hand side
strictly less than .740. If the extension begins 33, then
$0<z\le1/3,d\ge3$. For every barrier parameter box the code
checks
$$
 9\min_{S\in[3+l,3+h+1/3]}(S-DS^2)>.740,
$$
including either orientation of the box. The two endpoint checks
suffice by concavity, even with the enclosure for $D$ fixed across
the entire interval; in particular the minimum is strictly positive.
This excludes 33. Similarly extension beginning 321 has
$z=[0;2,1,\ldots]<2/5$ and $d\ge8$, since the canonical
expansion cannot end in 1. The corresponding bound with factor
64 and upper tail 2/5 excludes 321. At $t\ge4.25$, extension
322 has either exactly $z=2/5,d=5$ or $z=[0;2,2,\ldots]\le3/7$
and $d\ge12$. The corresponding checked factors 25 and 144
exclude both. Finally, if the whole extension is the single 3, then
$z=0,d=1$. The lower bound for $S-DS^2$ exceeds
$.251+.489/4$ in the first table, forcing $e>1/2$. In the
higher table it exceeds $.251+.489(8/15)^2$, forcing $e>8/15$.
This proves the denominator comparison as well. □

## Reproduction

The checker `verify.py` does not import the owner's code. It
uses only standard-library exact rational arithmetic and separately
computed integer matrices, with a rigorous enclosure of $\sqrt2-1$.
`audit.py` checks the exact domains, all barrier inequalities,
global width and radius bounds, and every scalar bound in this
proof. All files contain only finite words and rational parameters.

```sh
python3 -BS audit.py
```

The stored `audit.log` is a fresh complete run of 382+293+293 =
968 pairs (1936 barriers), including the intermediate 4.224 result.
It reports outward-rounded bounds at scale 10^9. The independent
discovery scripts `search.py` and `optimize.py` use float arithmetic,
and their output served only as candidate generation; the exact
proof uses only the saved words and independent validator.
`optimize.log` records the tested lower thresholds. The smallest
threshold obtained here is not claimed optimal.

The work began approximately 13:02:40 UTC Dec 30; the experiments
and audit were done serially on the shared cloud, separate from
the E11 computation. The exact replay takes seconds, uses no paid
compute, and does not affect the main interval registry, figure,
or Lean progress. No claims are made about the full owner's much
larger PR, later theory, or priority in the literature.
