# Two physical interior cells at the same scale

2026-12-17. Take entry $A=$ `1221111 / 1113211` of the
[17-ban problem](../2026-12-16-menu-thresholds/README.md).
Read both arms outwards from a marked 3. Each avoids
[G](../2026-12-15-wide-step/ridge.json) separately. A pair of prefixes
specifies the compact set of all heights $3+[0;u]+[0;v]$ of its legal
infinite continuations. A *branch* below fixes both prefixes.

**One physical branch exhibits both phenomena in geometry 251, bin −106,
slice 0** (16 slices, 64 equal height atoms, zero-based).

```text
122111112212122131111 / 1113211232132112111111
```

* In atom 50 an entire open gap has width about $2.2900 \times 10^{-20}$.
  It contains the closed interval
  $[4.343542983326462323320,\ 4.343542983326462323342]$.
  A single *different* branch of A approximates every height in the
  **full closed gap** within $10^{-24}$ by points of $S=L_3\cap M_3$.
* In atom 36 the point at $4.3435429833261154297533771948744\ldots$
  has a unique representation within this branch. In the chart below,
  every nested proof path following it eventually stays in twelve cells.
  The limiting worst relative distance near it is below $0.0000874$.
  We give an exact criterion for that limit superior to vanish.
* The local gap and the uniqueness result recur together on arbitrarily
  deep branches inside **every open interval meeting A**. The alternate
  branch estimate above concerns only the displayed example.

These are restrictions on particular choices of prefixes. No gap in A
or S, inclusion of an interval, or change of the verified lower endpoint
follows. In particular the location of the unique point in the interior
of the atom does not imply that it is interior to the sum set.

## Coordinates and the physical gap

Let $F_d(x)=1/(d+x)$ and compose in word order, with the first digit
outermost. Write $F_w(x)=(ax+b)/(cx+d)$, and use $r=c/d$ as the left
shape and $s$ as the right shape. The state is the longest suffix that
is a proper prefix of a ban. All states admit successors. The three
images of $J=[1/4,4/5]$ are disjoint subsets of J, so taking greedy
digits in alternating order attains the extremes. [inner.py](inner.py)
encloses each by 80 greedy digits followed by J. All comparisons are
rational. The two states here are `111` with last two digits `11`,
left odd, right even (side indices 2 and 1 in the
[#88 chart](../2026-12-15-wide-step/experiments.md#zero-error-pilots),
$2\cdot125+1=251$). Let K be the allowed fractional tails from this
state and $W=\min K,\ Z=\max K$.

For branch $w/v$ put $m=3+F_w(Z)+F_v(W)$,
$D=|F_w'(Z)|$ and $t=|F_v'(W)|/D$. Subtracting two values of a
unimodular fractional map gives the height $m+D N(x,y)$ with

$$
f(r,x,z)=\frac{(x-z)(1+rz)}{1+rx},\qquad
N(x,y)=-f(r,x,Z)+t f(s,y,W),\qquad x,y\in K .
$$

The variable $64N/U$ indexes atoms, where $U=N(W,Z)$.
For fixed sign, checking corners suffices for $f$ since it increases
in $x$ and decreases in $r,z$ on the stated domain. For instance the
numerator of the derivative in $r$ is $-(x-z)^2$.
We work uniformly on the closed box of radius $10^{-10}$ in each
coordinate around

$$
(r,s,t)=(0.6092959752,\ 0.61723048584,\ 0.15108260146).
$$

The literal triple lies inside. With $P=509/500$ the entire box satisfies
$P^{-1696}<t^{16}<P^{-1695}$. The literal hull lies strictly inside
$[4.34350056,4.3437003]$.

For each rectangle of continuation words split the wider projected
arm into **all** legal next digits until its sum hull lies strictly
below or strictly above $[0.567833226,0.567833235]$ in N coordinates.
There are 37 terminal rectangles below and 13 above. The largest of
the lower group's maxima and the smallest of the upper group's minima
are attained. Taking the corresponding max and min of their outward
bounds encloses both endpoints of the actual complementary component,
even if the maximizing words were to vary. This places the entire
closed gap at atom coordinates between 50.310135324 and 50.310136287.
See [inner.json](inner.json) for the physical endpoints to 31 places.
As a cross-check [exact.py](exact.py) splits the shorter word,
uses the periodic extrema of #93 directly in physical height and
partitions the tree at the midpoint between the reported enclosures.
All 39 lower and 13 upper leaves separate. [exact.json](exact.json)
gives the winning prefix pairs and the coefficients $a,b$ of each
endpoint $a+b\sqrt{10}$, in increasing endpoint order. The two
calculations share the state and matrix routines.

Thus merely enforcing realizability of shapes cannot validate the
whole slice's atom 50. A method which chooses the branch for only a
smaller part of the atom may still work.

## Recurrence inside A

Fix any open interval meeting A. Choose a representing pair and take
prefixes long enough that the whole product hull maps into that interval.
Lengths may be increased arbitrarily before continuing. From each state
at most one extra digit suffices to enter a run of ten twos. After this
run, append $2^n$ on the left and $3^m$ on the right (exponents denote
repetitions), then ten twos on each side, then the respective **whole**
literal words displayed above. These joins are checked at length 20 for
each variable run. This covers all lengths at least 20 since bans have
length at most ten. Choose the two length parities to restore odd/even.
The final shapes always belong to the box since reversing each fixed
suffix and applying it to $[0,1]$ already lands strictly inside.

It remains to tune the derivative ratio. For fixed earlier words and
fixed final words the two denominators $cz+d$ at the respective anchors
are asymptotic to $C_2(1+\sqrt2)^n$ and $C_3((3+\sqrt{13})/2)^m$
with positive constants. This follows by diagonalizing the matrices
of the individual repeated digits, whose leading eigenvectors are
positive. The logs of the two bases have irrational ratio. A common
positive even power from each field would be rational by the trivial
intersection of the fields, yet conjugation sends it to its reciprocal.
Irrational rotation therefore makes twice the log difference dense
even with the two prescribed parities and both lengths arbitrarily
large. The vanishing errors preserve hits in the open t interval.
This proves recurrence without assuming the three physical parameters
can be chosen independently.

## A forced representation in atom 36

Set $g=(\sqrt5-1)/2$, $\alpha=g^2$, $u=2312\,1^6$ and $v=3\,1^8$.
From here $u,v$ denote words **after** the branch prefixes. The target
$N_0=N(F_u(g),F_v(g))$ lies between atom coordinates 36.017075726
and 36.017075735 throughout the box. Following the prefixes $u,v$
and splitting one arm at a time rejects all 37 siblings by strict
separation greater than $10^{-10}$ from $N_0$. Both states return to
`111`, both orientations now decrease, and `1` preserves the state.

Let $D_L,D_R$ be the magnitudes of the two derivatives with respect
to the remaining tails at $g$ in N coordinates, **including** the
factor $t$ on the right. For the left arm with matrix of $u$ one gets

$$
D_L=\left(\frac{1+rZ}{cg+d+r(ag+b)}\right)^2,\qquad
r'=\frac{c+ra}{d+rb}.
$$

Use $s,W,v$ on the right and multiply its derivative by $t$.
The checks give $q=D_R/D_L\in[1.145865534,1.145865536]$, and both
updated shapes differ from $g$ by less than $0.005$.

In the coordinate $H(x)=f(g,x,g)$ one has $H(F_1(x))=-\alpha H(x)$.
For a tail starting with 2 or 3 the greedy endpoint bounds give
$0.191<-H(x)<0.415$. Thus after $k$ initial ones the nonzero sign is
$(-1)^{k+1}$ and the magnitude lies between those bounds times
$\alpha^k$. The factor converting $H(x)$ to $f(r',x,g)$ is

$$
B(x)=\frac{(1+r'g)(1+gx)}{(1+r'x)(1+g^2)}
=1+\frac{(r'-g)(g-x)}{(1+r'x)(1+g^2)}\in[0.995,1.005].
$$

The change in N is $-D_L$ times the sum of the two corrected H values
with weights $1,q$. Opposite signs require counts differing by at
least one. If the earliest departure is after $k$ ones, the magnitude
of the change divided by $D_L\alpha^k$ is bounded below by

$$
0.995\cdot0.191-1.15\cdot1.005\cdot0.382\cdot0.415>0.005 .
$$

The same bound holds for equal signs or one zero term, since $q>1$.
This proves uniqueness, including infinite tails. More quantitatively,
every representation within $10^{-10}\alpha^n$ of $N_0$ must start
with $u1^n,v1^n$, since $0.005D_L>10^{-10}$.

## Exact reduction of the relative distance problem

Write $C=N(K,K)$, $T_q=H(K)+qH(K)$ and
$E=\{h:0.006\alpha\le |h|\le0.006\}$. Then

$$
\limsup_{z\to N_0,\ z\ne N_0}
\frac{\operatorname{dist}(z,C)}{|z-N_0|}
=\max_{h\in E}\frac{\operatorname{dist}(h,T_q)}{|h|}
<0.0000874 .
$$

Indeed, use $z=N_0-D_L(-\alpha)^n h$. For large $n$ a closest point
of C has the forced prefixes $u1^n,v1^n$. The earlier siblings have
fixed positive separation, and an earlier departure from the ones
costs at least $0.005 D_L\alpha^{n-1}>2|z-N_0|$, while $N_0$ itself
is available. In the forced branch write $x=F_1^n(X)$, $y=F_1^n(Y)$
with $X,Y\in K$ arbitrary. Then $|H(x)|\le0.415\alpha^n$ and
$|g-x|\le2|H(x)|$. The same estimates hold for y. Replacing both B
factors by 1 costs at most

$$
2\cdot0.005\cdot0.415^2(1+q)\alpha^{2n}<0.004\alpha^{2n}
$$

in units of $D_L$. After scaling by $-D_L(-\alpha)^n$ around $N_0$,
the forced branch therefore has Hausdorff distance at most
$0.004\alpha^n$ from $T_q$. This bounds the error in the distance
function uniformly. The signed rescalings of E cover a punctured
neighborhood and any fixed $h\in E$ can be reused for every n.
Compactness now gives the equality.

In particular, a missing point of E gives gaps of positive relative
size at arbitrarily small scales. Conversely $E\subset T_q$ implies
$\operatorname{dist}(z,C)=O(|z-N_0|^2)$ and is necessary for an
interval around $N_0$. Quadratic accuracy alone would still leave
the interval question open. For the numerical upper bound,
[repair.py](repair.py) checks both bands $0.00229\le |h|\le0.006$
to radius $2\cdot10^{-7}$ uniformly in the stated q interval.
The two lists contain 10,862 and 10,869 witnesses. Divide by 0.00229
to obtain the claimed bound. The ratio is unchanged in physical units.

## Twelve eventual cells

Consider any nested refinement following $N_0$ that grows both arms
and keeps low-anchor derivative ratios in $[P^{-155},P^{155}]$.
Keep the original left and right labels, undoing chart swaps.
Uniqueness forces all further digits after $u,v$ to be ones. Write
$d$ for the number of extra ones on the right minus those on the left
and $p,h$ for current left and right parity. Then $h=p+d\bmod 2$.
Each additional 1 multiplies derivative magnitude at $g$ by
$|F_1'(g)|=g^2$, so the ratio there is exactly $qg^{2d}$. The two
shapes approach $g$ as both runs grow. Returning to the low anchors
$z_0=W,\ z_1=Z$, the limiting ratio at fixed d and parities is

$$
t_* = qg^{2d}\left(\frac{1+gz_p}{1+gz_h}\right)^2.
$$

For $|d|\ge4$ even the bounds using factors $(1+gZ)^{\pm2}$ in the
limit are strictly outside the chart. This also excludes unbounded d
eventually since the anchor corrections converge uniformly over the
four parity pairs. Of the 14 remaining cases two are also outside.
For each other case substitute shapes $g,g$, ratio $t_*$, and tails
$g,g$ into the corresponding signed chart. Divide by its full width.
All bin, slice and atom comparisons have strict margins over the q
range from the box. Thus **eventually every step** belongs to this
list, regardless of how many digits the steps append.

| d | parities | bin | slice | atom |
|---:|:---:|---:|---:|---:|
| −3 | 01 | 142 | 3 | 19 |
| −2 | 00 | 115 | 8 | 46 |
| −2 | 11 | 115 | 8 | 17 |
| −1 | 01 | 34 | 5 | 24 |
| −1 | 10 | 88 | 13 | 39 |
| 0 | 00 | 7 | 10 | 46 |
| 0 | 11 | 7 | 10 | 17 |
| 1 | 01 | −74 | 6 | 37 |
| 1 | 10 | −20 | 15 | 26 |
| 2 | 00 | −101 | 11 | 46 |
| 2 | 11 | −101 | 11 | 17 |
| 3 | 10 | −127 | 0 | 19 |

The list is a necessary restriction. A path need not visit all twelve.
A first calculation incorrectly used $g^{4d}$ by squaring a derivative
twice. As a control, `direct_check` now recomputes all twelve cells
from the physical prefix matrices with 40 or 41 further left digits
and the corresponding right counts, independently of the limit formula.

## Alternate branch and verification

The other pair is

```text
12211111211213113112112211311211 / 1113211223111331222111121211213
```

[repair.py](repair.py) constructs 13,412 witness pairs extending this
pair. It starts at an outward lower bound for the physical gap and
stops beyond the outward upper bound. At each step, take the sum of
the attained greedy minima of a chosen pair, enclosed by $[l,h]$.
At error e this one point certifies $[h-e,l+e]$. Check coverage of
the frontier and advance it by at least e. Search order and the
2,000-node cap per witness have no role in acceptance. The same sweep
checks the two bands in the H coordinate, with interval q and signed
directed rounding. [repair.json](repair.json) records the counts and
SHA-256 of the ordered lines `left/right` followed by LF.

The literal hull and every physical witness used for the alternate
branch exceed the guard $4.343461952988399153$. The two
[guard checks](../2026-12-15-bridge/corner.py) pass for the common
root `12211 / 11132`, radius 30, all 60 noncentral positions,
278 and 1,274 ordinary visits and all 4,096 context joins.
The [spectral argument](../2026-12-16-menu-thresholds/README.md#spectral-witnesses)
applies directly. The marked height dominates all noncentral heights.
For the Lagrange value concatenate growing centered blocks with the
checked pads and growing runs of twos. Limits at bounded offsets from
marks obey the near check and limits far from marks obey the ordinary
bound. Reversal preserves G. The marked subsequence attains the
required limsup. Thus any open interval missing S wholly inside the
literal gap has width at most $2\cdot10^{-24}$.

## Provenance, replay and open question

Base [2be3eca](https://github.com/K-Yamada-2002/Berstein/commit/2be3ecaedee115cfcb80b2f45e3271f4f7b91c2e),
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The [physical-shape experiment](https://github.com/K-Yamada-2002/Berstein/tree/1d181cb64f9ff4c90b59b832961e68b8d16188a1/research/2026-12-16-physical-shape)
had a nonphysical example in slice 0, a physical one in slice 3,
and a bounded slice-0 probe through word length 15. Discovery here
sampled reversed suffixes starting `1111` with 10 extra ternary digits
(seed 3, 600 draws), then matched continuant denominators near
$t=0.1510829728215054$ within $4\cdot10^{-7}$, varying up to eight
digits per arm before fixed suffixes. These floating searches only
selected inputs. The final words have lengths 21 and 22.
No exploratory mask, scratch graph or unmerged code is needed.

All three replays completed on a single process. Use Python 3.10+ with
assertions enabled and Node.js for the second guard implementation.

```sh
set -eo pipefail
d=research/2026-12-17-inner-slices
python3 -B "$d/inner.py" | diff -u "$d/inner.json" -
python3 -B "$d/exact.py" | diff -u "$d/exact.json" -
python3 -B "$d/repair.py" | diff -u "$d/repair.json" -
```

**Open.** Does $E\subset H(K)+qH(K)$ hold for the literal q?
One strict exclusion would reject full coverage of atom 36 on this
branch. In the positive direction, a proof must control the nonlinear
remainders as well to obtain exact interval coverage. At the entry
level the outstanding task is a closed choice of branches for A's
window, allowing a switch before entering the atom-50 gap.
