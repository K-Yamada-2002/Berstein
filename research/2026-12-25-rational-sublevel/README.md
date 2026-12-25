# Finite-state obstructions at all 6,184 previously certified rational levels

2026-12-25 JST. Baseline main `688bf3a709898625e204203ef38fb0f0be33118f`.
This is a theorem about the **entire height sublevel shift**, not a new
interval, spectral gap, or obstruction for a single chosen generator.

Let $X_t=\{z\in\{1,2,3\}^{\mathbb Z}: \sup_i\lambda_i(z)\le t\}$.
For every reduced rational $t\in[4.1,4.52]$ of denominator at most 220,
**the shift $X_t$ is not sofic** (no finite labeled directed graph presents
all of it). The same splicing proof rules out a finite graph presentation of the
classical sublevel shift, since the witness labels and mixed labels
use only digits 1,2,3; no assumption about other allowed digits is needed.
This extends the previous exact nonsofic result at 4.2 to the 6,184
levels of the rational-returns certificate.

At 325 of these levels in $[4.29,4.31189]$ we also give explicit necessary
state counts and maximum-ban-length lower bounds for any sandwich
$X_t\subseteq Y\subseteq X_{t+\varepsilon}$. For arbitrary finite labeled
graphs presenting $Y$, at $t=73/17$ and $\varepsilon=10^{-80}$, at
least **132,064,890** vertices are necessary. For finite forbidden-word
presentations of $Y$, at $t=340/79$ and the same error, some forbidden
word must have length at least **341**. At $t=43/10$, the corresponding
lower bounds are **376,620** vertices and **270** digits. These are
obstructions to describing *all* of $X_t$ up to a uniform height error;
they do not bound the complexity of a useful safe proper subset or
a fixed interval proof.

## 1. Why each prior certificate supplies infinitely many exact witnesses

Use the existing compressed certificate
`../../research/2026-12-14-balanced-rational/pairs.txt.gz` in the original
repository (replay with its path from any current directory).
A row consists of a rational $t$, language type, stems $u,v$, and
two paired returns $(a,b),(c,d)$. The two arms are read outward
from a central 3. Each return preserves its initial suffix-automaton
state, is nonempty on both arms, and does not complete a forbidden
word after the stem. The first digits of $a,c$ differ.
All noncentral heights, including the stems and junctions, are
strictly less than $t$.

For a word $w$, let
$$
 C_w=\prod_{e\in w}\begin{pmatrix}0&1\\1&e\end{pmatrix}
$$
in word order, acting on the remaining tail by Möbius transformation.
Writing $t=p/n$ in reduced terms and
$$
 H=C_u^T\begin{pmatrix}0&n\\n&3n-p\end{pmatrix}C_v,
$$
each paired return $(w,z)$ satisfies
$C_w^THC_z=\pm H$. So does any finite concatenation of paired returns.
Repeat that concatenation periodically on both arms. The two positive
CF-period fixed point vectors $e_x=(x,1)^T,e_y=(y,1)^T$ satisfy
$C_we_x=\alpha e_x,C_ze_y=\beta e_y$ with $\alpha,\beta>1$:
the bottom entries of a nonempty CF word have $c,d\ge1$, and the fixed
point is positive. Hence
$$
 \alpha\beta e_x^THe_y=\pm e_x^THe_y,
 \quad e_x^THe_y=0.
$$
This is exactly the central height $t$ after the stems. Taking
periodic repetitions of longer and longer finite prefixes of an
arbitrary infinite choice sequence of the paired returns gives the
same equation in the limit, by shrinking CF cylinders. Every
choice sequence has the verified strict noncentral guard and so
belongs to $X_t$. Distinct choice sequences yield distinct left
tail values: the first differing return begins with different
digits, and unrestricted ternary first-digit cylinders are disjoint.

The new checker `audit.py` verifies every aspect needed above without
importing the existing checker. It uses independent rational matrix
multiplication and bilinear identities, the invariant CF hull
$J=[5/19,19/24]$, and separate two-/one-digit bulk guard tests.
For near-stem centers it directly enumerates all possible added
prefixes of length four or two of the two returns on that arm.
It checks **every** digit 3 in each stem and up to one/two digits
thereafter against the known opposite stem and unrestricted exterior
tails. Farther centers have their entire local radius window among
the newly appended digits, which avoid the language's forbidden
words. Digit 1/2 centers have a universal height bound. This avoids
assuming that exceptional stem types Y/X can inherit a bulk guard
inside the stem. The minimum exact margin over all verified rows is
$19/12900>0$. No numerical sampling is part of the proof.


### Two-sided accumulation in both spectra

The direct guard check is uniform for *independent* legal choices of
the two return words on the two arms, not just matched choices.
Fix the first six copies of one paired return. The checker verifies
that the resulting left cylinder has diameter less than the
strict guard margin, on every row. Hence the central value of any
cross pair of two exact witnesses from this smaller family is
still strictly above every noncentral height: the mixed values
are $t+x_1-x_2$, with $x_1,x_2$ in the matched left-tail set.
There are distinct arbitrarily close choices, producing values
strictly above and below $t$ arbitrarily near it.

These mixed values are also Lagrange values. The checker tests
every legal full suffix of length one less than the longest ban,
finds a short pad that can be followed by a tape of all 2s, and
checks every pair of padded suffixes joined by sufficiently many
2s. All bans are reflection invariant. Cut both arms far past the
stems and the preserved initial local guard windows. Append the
appropriate pad to each cut and separate longer and longer such
marked finite blocks by runs of 2s of length at least the longest
ban. At noncentral sites near each stem the same direct finite
guard applies regardless of the exterior; all other 3 centers are
in legal bulk windows, including across the pad and separator
seams. Digit 1/2 centers have the universal bound already checked.
The marked heights converge to the mixed value by continuity of
continued fractions. The limsup is exactly this value since all
noncentral heights stay strictly below it. Thus the mixed values
lie in both spectra, and each of the 6,184 rationals is a two-sided
accumulation point of both. This re-establishes the accumulation
consequence of the prior matched-return certificates; the new
nonsofic theorem below uses arbitrary splicing of a finite graph,
not merely splicing that respects the height bound.

## 2. Splicing at the central vertex gives the graph obstruction

Suppose a finite labeled graph presents a shift $Y$ satisfying
$X_t\subseteq Y\subseteq X_{t+\varepsilon}$. For each of the above
witnesses choose a bi-infinite path labeled by it. Cut every such path
immediately after the edge labeled by the central 3, using its
terminal vertex. If two witnesses with distinct left tail values
$x_1>x_2$ use the same cut vertex, concatenate the left path
(including the 3) of the first with the right path of the second.
The result is a path of $Y$, whose central sum is
$$
 3+x_1+(t-3-x_2)=t+(x_1-x_2).
$$
It is forbidden when the difference exceeds $\varepsilon$.
Thus the number of vertices is at least the cardinality of any
$\varepsilon$-separated family (strictly exceeding the error) of
left values of exact witnesses. For $\varepsilon=0$, infinitely many
witnesses already suffice, without a dimension argument or
deterministic-presentation assumption.

For the quantitative lower bound, let $U,A,C$ be the sums of the
bottom row of $C_u,C_a,C_c$, respectively. All CF matrices
have top row componentwise no larger than the bottom. The bottom
row sum is submultiplicative, and the absolute derivative
of a word map on $J$ is at least the reciprocal of its
squared bottom row sum. Let $\gamma>0$ be the distance between
the entire two first-return cylinder hulls $C_a(J), C_c(J)$.
If the common prefix's return cost product is $P$, the left
values of any two distinct descendants beginning in different
children differ by at least $\gamma/(UP)^2$.

Take the binary tree of return choices and split a node exactly when
$$
 P\le R,\qquad R=\max\{k\in\mathbb Z_{\ge0}:k^2<\gamma/(U^2\varepsilon)\}.
$$
Stop and choose one infinite extension at each leaf. The resulting
finite antichain is $\varepsilon$-separated by the preceding bound.
Its size can be counted by integer division without enumerating
the paths:
$$
 N(r)=\begin{cases}
 1&r<1,\\
 N(\lfloor r/A\rfloor)+N(\lfloor r/C\rfloor)&r\ge1.
 \end{cases}
$$
All comparisons are rational; integer square root handles the strict
inequality. This yields the state numbers in the audit.

## 3. An independent forbidden-word length obstruction

Repeat one paired return $k$ times, then compare the two exact
witnesses using opposite next return choices. They agree for at
least $L=|u|+k|a|$ digits left of the central 3 and
$R'=|v|+k|b|$ digits to the right (use $c,d$ for the other
return). The mixed witness with the larger left and right tails
has marked height at least
$$
 t+\gamma / P(ua^k)^2,
$$
where $P(w)$ is the exact bottom row sum of the word matrix.
Every finite word of the mixed witness of length at most
$L+R'+2$ appears in one of the two exact witnesses: a contiguous
word would have to reach first differing digits on *both* sides
to fail this property, and then would have length at least
$L+R'+3$. The entire $X_t$ is required to be in $Y$.
If $Y$ is defined by forbidden words of length at most
$L+R'+2$, none of those words occurs in the mixed witness.
But its height is greater than $t+\varepsilon$ whenever
$\gamma/P(ua^k)^2>\varepsilon$.
Thus at least one forbidden word has length at least
$L+R'+3$. We test exact matrix powers for each of the two
possible repeated pairs and take the stronger bound.

The bounds grow without limit as $\varepsilon\downarrow0$.
They concern finite-state approximations of the full sublevel,
not the short forbidden sets used in particular interval arguments.


## 4. Elementary characterization of exact SFT sublevels

For any finite-alphabet full shift and continuous real height
function $f$, set $H(z)=\sup_i f(\sigma^i z)$, $X_t=\{H\le t\}$,
and its dynamical Markov spectrum $M_f=\{H(z)\}$.
Then $X_t$ is of finite type if and only if
$M_f\cap(t,t+\delta)=\emptyset$ for some $\delta>0$.

Indeed, if a finite list of forbidden words defines $X_t$, the
cylinder of each such word is compact and disjoint from $X_t$.
The function $H$ is lower semicontinuous (a supremum of
continuous functions), so its minimum on that cylinder is attained
and is strictly greater than $t$. The finitely many positive
excesses have a positive minimum. Every sequence with height
strictly below $t$ plus this minimum avoids all the words, hence
has height at most $t$. (For an empty forbidden list the claim
is immediate.)

Conversely suppose there is a right gap of width $\delta$.
Uniform continuity of $f$ on the compact shift gives a radius
$r$ such that two sequences agreeing on their centered radius-$r$
window have heights at the central position differing by less
than $\delta/2$. Define the finite-type envelope by allowing
exactly the length-$2r+1$ words occurring in $X_t$. It contains
$X_t$. Every allowed sequence has every central window equal to one
in some sequence of $X_t$, so each of its local heights is bounded
by $t+\delta/2$. Its supremum belongs to $M_f$, and the assumed gap
forces the supremum to be at most $t$. Thus the envelope equals
$X_t$. This also covers an empty $X_t$.
For bounded classical Perron sublevels one first restricts to
a finite alphabet containing all digits of every sequence of
height at most $t+\delta/2$; a digit alone is a lower bound
on the height. The finite-type equivalence then applies.

In particular a right accumulation point of the spectrum cannot
have an exact finite-marked-word sublevel. The previous sections'
obstruction to *all finite labeled graphs* is strictly stronger
and provides quantitative state-size estimates even for approximate
sandwiches.

## Replay

From the repository root, run

```sh
python -B research/2026-12-25-rational-sublevel/audit.py \
  research/2026-12-14-balanced-rational/pairs.txt.gz | \
  diff -u research/2026-12-25-rational-sublevel/audit.json -
```

The optional `--full` flag emits the exact summaries for all 325
target rationals, whose canonical JSON digest is checked in the
smaller receipt. Standard Python only; no floating arithmetic, search,
prior checker imports, or dependencies on draft/local work.
The theorem proof above is separate from the arithmetic verification.
No change to prior interval registry, figures, Lean, or upstream.
