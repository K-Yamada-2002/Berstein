# Rational stationary values and approximation in measure

Here $L,M$ are the classical spectra, $J=[4.1,4.52]$ and
$|E|$ denotes Lebesgue measure. We give a sequence of **finite
rational tests** independent of the spectra. They approximate
both spectra in measure with a rate. They impose a relation
between the two bottom rows, even where the transfer condition
(H) is unknown. The proof uses the
[simultaneous local limit](../2026-12-30-local-tests/windows.md),
including its external renewal input.

## Definition

Take an integer $N$ sufficiently large and a real $0<\delta<1$.
Write $R=N^{-2}$. Use every central digit $j=3,4$ and pair of
nonempty words $P,Q$ on $1,\ldots,4$ with matrices
$$
        B=\begin{pmatrix}a&b\\ c&d\end{pmatrix},\qquad
        H=\begin{pmatrix}a'&b'\\ e&f\end{pmatrix}
$$
of opposite determinant. For $u=e-c$ require
$$
 \begin{gathered}
       N\le d,f\le 2N,\qquad
       10^{-5}\delta N\le |u|\le 100\delta N,\\
       \zeta=(d-f)/u\in[2/5,3/7].
 \end{gathered}                                                 \tag{18}
$$
Put $T=j+F_P(\zeta)+F_Q(\zeta)$. Require $4.08\le T\le4.54$.
On the fixed arms require **each** site of the two words to
have height at most $T-20R$ for **all independent real tails**
in $[0,1]$ after the words. Use the fixed central digit in the
inward fraction. These are rational endpoint tests since each
direction is monotone in its own real tail. The height of the
mark is not tested at those endpoints.

Include $[T-R\delta,T+R\delta]$ for each survivor. Write $U(N,\delta)$
for the union, **without** truncation to $J$. This union is finite,
since continuants grow at least as fast as Fibonacci numbers. All
its tests and endpoints are rational for rational $\delta$.

## Statement

There exist absolute $v,c_0,c_1>0$ such that for all sufficiently
large $N$ and $N^{-v}\le\delta\le\delta_0$ with $\delta_0>0$
sufficiently small, the following hold, writing $U=U(N,\delta)$.
$$
 \begin{aligned}
  |(M\cap J)\setminus U|&\ll N^{-c_0},\\
  |U\setminus(L\cap M)|&\ll\delta^{c_1},\\
  \sup_{t\in U}\operatorname{dist}(t,L\cap M)
      &\ll R\delta^{1+c_1}.                                    \tag{19}
 \end{aligned}
$$
In the first line one can use $U$ with radii halved, or
require the choice of either sign of $u$ at will. In the other
two lines the constructed witnesses have strict maxima, with
both tails eventually binary. Below $4.49$ one can use only
ternary words for the **first** line except for the single
constant-4 height, and then obtain ternary witnesses for the
last two lines for the resulting subunion.

In particular the explicit sequence $N=2^n,\ \delta=1/n$ gives
$$
 \boxed{\quad [4.1,4.52]\subset L\quad\Longleftrightarrow\quad
    \liminf_{n\to\infty}|J\setminus U(2^n,1/n)|=0 .\quad}           \tag{20}
$$
The lengths in (20) actually converge to $|J\setminus L|$.
In the affirmative case they decrease at least as fast as a
constant times $2^{-c_0 n}$ in the sense of an upper bound,
with no monotonicity required. Indeed $L\subset M$ and both
are closed. A relatively open nonempty subset of $J$ has
positive measure. These implications use the uniformity in
(19). They do not prove the liminf in (20) is zero.

## Why these are stationary values

The derivative of $j+F_P(x)+F_Q(x)$ vanishes precisely at
$x=\zeta$ in $(0,1)$, since the two positive denominators are
then equal and the determinants are opposite. In particular
$T$ has a rational expression with integer denominator
$$
   m=cf-de=-u(c\zeta+d),\qquad
   T=j+\frac{(a+a')(f-d)-(b+b')u}{m},
       \qquad |m|\asymp\delta N^2 .                             \tag{21}
$$
No reduction of the fraction is required. In these formulas the
central reflection at $T$ has a particularly simple form.
Writing $G_t=\left(\begin{smallmatrix}-1&t-j\\0&1\end{smallmatrix}\right)$,
$$
     B^{-1}G_T H=
          I+\frac{u}{c\zeta+d}
                \begin{pmatrix}\zeta\\1\end{pmatrix}(1,-\zeta).
                                                                    \tag{22}
$$
Indeed the left side has determinant one and fixes the vector
$(\zeta,1)^t$ exactly. In a basis starting with this vector it
is upper triangular with both diagonal entries 1. Its deviation
from $I$ thus has the indicated form up to a scalar. Multiply
on the left by $(c,d)$ to obtain that scalar. This proves
$\|B^{-1}G_t H-I\|\ll\delta$ throughout the included interval,
since $\|B^{-1}\|,\|H\|=O(N)$.

## The cost of the part outside the spectra

Let $K$ be the full binary continued-fraction set. For each
included interval $I$ consider
$$
                     Y=j+F_P(K)+F_Q(K).
$$
This whole compact set lies in $L\cap M$. Indeed any choice
of real tails in $[0,1]$ changes the center by at most $2R$.
The two old arms thus meet the required strict bounds.
All binary positions have height below 4. For the limsup
concatenate increasing finite sections about the mark, with
between them runs of 2s increasing in length. Each position
with digit above 2 in either fixed arm retains the uniform
bound for all independent exteriors, and the marked heights
converge to their prescribed value.

By (22) each map $S=B^{-1}G_t H$, $t\in I$, has the form
$x+\delta a(x)$ on $K$ with uniformly bounded sup and Lipschitz
norms for $a$. By the [approach to the diagonal (1)](../2026-12-29-zooms/copies.md#two-auxiliary-bounds)
there are $x,y\in K$ with $|Sx-y|\ll\delta^{1+\kappa}$ for a
fixed $\kappa>0$. Apply $B$, whose derivative here is $O(R)$.
Thus
$$
                  \sup_{t\in I}\operatorname{dist}(t,Y)
                         \ll R\delta^{1+\kappa}.                \tag{23}
$$
The binary block law used for that estimate exists by the
[binary choice](../2026-12-28-slices/binary.md). Dividing heights
by $R$ and translating, the maps $F_P,F_Q$ meet the uniform
derivative and second derivative bounds for
[the local gaps estimate (2)](../2026-12-29-zooms/copies.md#two-auxiliary-bounds).
Hence the components $V$ of $I\setminus Y$, truncated at the
ends, satisfy $\sum |V|^s\ll |I|^s$ for some $s<1$. By (23)
their lengths are $O(R\delta^{1+\kappa})$. Consequently
$|I\setminus Y|\ll |I|\delta^{\kappa(1-s)}$.

A minimal subcover of the finite union by its own intervals
has multiplicity at most two, since among three intervals
sharing a point one could discard the middle one. Their total
length is bounded, proving the last two lines of (19).
In the presence of the cp35 hypothesis (H) the entire $U\cap J$
would lie in $L\cap M$ for small $\delta$. Indeed append a fixed
long pad of 2s to both words, conjugating $S$ by its matrix.
Near-identity contact from the all-2 state and the strict cp35
ceiling then suffice as in [the patch argument](criterion.md).
This conditional refinement is not needed in (19).

## Obtaining a stationary pair on one compact set

We give the details for the first line of (19), including
uniformity when the starting cell shrinks with $N$.
Use a dyadic cell $I$ of length $l\ge N^{-1}$ and two fixed
outward prefixes $P_0,Q_0$ of even lengths and continuant scales
$\asymp l$. Assume the following with common constants.

* The whole image $j+F_{P_0}(K)+F_{Q_0}(K)$ lies in the interior
  of $I$. Its central heights are in $(4.08,4.54)$ with fixed
  slack at the ends.
* For any two independent tails in $[0,1]$ all old sites are
  at least $c l$ below the resulting center, for a fixed $c>0$.

On the normalized image apply the
[compact simultaneous selection (7)](../2026-12-30-local-tests/windows.md#simultaneous-choices-on-a-compact-set-of-targets)
with the binary block law. The summands are $F_{P_0}/l$ and
$F_{Q_0}/l$ up to translations and meet all uniform derivative
bounds. The chosen compact set has a uniform rejection estimate
as in that lemma. We show that **every** height in this compact
set, in the original units, is in the union with radii halved.
All scale thresholds below are independent of $I$.

Let $\rho=\sqrt2-1$. Take $m$ largest with
$\ell_{2^m}\ge\delta$, so $\delta\le\ell_{2^m}<9\delta$.
Prescribe the suffixes
$$
                 X_1=11\,2^m,\qquad X_2=2\,2^m,
$$
in either order. Use the input $x_i=F_{X_i}(\rho)$ on each arm.
Then $|F_{X_i}'(\rho)|\asymp\delta$. Take the small fixed
parameter $a_*>0$ allowed as $a$ in (7), and put
$$
 \begin{split}
   W&=\log(l\delta/R),\qquad n=\lfloor(1-a_*/3)W\rfloor,\\
   n_i&=W+\log\big(|F_{X_i}'(\rho)|/\delta\big)+2\log(3/2).
 \end{split}
$$
Since $W\ge(1-v)\log N$ we have $|n_i-n|\le a_* n$ for large
$N$. Use (7) at time $n$ with target times $n_i$ and zero
output shift. Take $v>0$ sufficiently small, for example
$v<\min(a_*/100,1/100)$ after decreasing $a_*$ below $1/10$.

We obtain two binary words $W_1,W_2$ of even lengths. Put
$P=P_0 W_1 X_1,\ Q=Q_0 W_2 X_2$. They have opposite parities,
and for the target $t$ in original units
$$
 \begin{aligned}
  c\rho+d,\ e\rho+f
       &= (3N/2)\big(1+O(e^{-a_*n})\big),\\
  |j+F_P(\rho)+F_Q(\rho)-t|
       &\le 4l e^{-(1+a_*)n}=o(R\delta).
 \end{aligned}                                                   \tag{24}
$$
In the first line the estimate is for each quantity separately.
Indeed the chosen derivative before appending $X_i$ in physical
units is $l e^{-n_i}$ up to the indicated relative error.
Multiplication by $|F_{X_i}'(\rho)|$ makes it $4R/9$ up to
that error. For the second line use
$l e^{-(1+a_*)n}\ll (R/\delta)e^{-a_*W/2}$.
All little-oh bounds are uniform for $\delta\ge N^{-v}$.

In reverse reading the two bottom ratios $r_1=c/d,r_2=e/f$
start with $2^m$, then respectively $11$ and $2$ or the
opposite. Before appending $X_i$ each ratio is in $[1/5,1]$
for large $N$ by (24) and the prefix scales. Applying
$F_{11}$ and $F_2$ to this range gives intervals separated
by $1/11$. Consequently
$$
               \delta/44\le |r_1-r_2|\le9\delta.
$$
Both are within $9\delta$ of $\rho$. Choose $\delta_0$ small
enough that $N\le d,f\le 2N$ by (24). The formula
$$
 e-c=\frac{3N}{2}
         \frac{r_2-r_1}{(1+\rho r_1)(1+\rho r_2)}
          +O(N e^{-a_*n})
$$
gives (18) for $u$, since $e^{-a_*n}=o(\delta)$.
Exchanging the two suffixes gives the other sign, regardless
of the new choices of $W_i$. Also
$|\zeta-\rho|\ll e^{-a_*n}/\delta=o(1)$ by (24).
Hence $\zeta\in[2/5,3/7]$.

The derivative of $F_P(x)+F_Q(x)$ on $[0,1]$ has size
$O(R\delta|x-\zeta|)$ by subtraction of the two inverse
squares. Thus $|T-t|=o(R\delta)$. All noncentral old sites
in $P_0,Q_0$ have gap at least $c l$ to any resulting center,
and the remaining binary digits have height at most 4, also
for real tails at the endpoints. This includes the convention
of a possible exterior equal to zero. Every such center differs
from $T$ by at most $2R$. Thus the guard $T-20R$ holds for
large $N$. The construction puts $t$ inside an interval of the
specified sign with radius halved.

## Covering the Markov spectrum up to small measure

We recall how to obtain the stated cells with common constants.
Use the [successful blocks and choice of a winning site](../2026-12-28-slices/marked.md#successful-blocks),
with the [binary choice](../2026-12-28-slices/binary.md).
As there, below $4.49$ work on the ternary alphabet except
for the constant-4 word. In the upper part use the four digits.
Only these two ranges are needed since the free tails are
binary and a fixed margin above 4 is available. At a successful
scale $r_k=B_0^{-k}$, $B_0=2^{m_0}$ large and fixed, the two
strict bridge insertions and pads leave only a fixed number
of possible maximal sites. All others are below the original
height by at least $4r_k$. These comparisons persist with any
infinite binary continuation. Recenter at one of those sites
that wins by at least $c' r_k$ after prescribing a bounded
number of additional binary blocks, as proved in the cited
argument. The new center is within $3r_k$ of the source height.
Use a cell of length $l=64r_k$ from the three grids there
containing the closed radius-$4r_k$ interval about the source
height in its interior.

For precision about the free endpoints, the distant-site
comparisons in the bridge argument use only that the digits
after the pad have their fractions in the working alphabet
hull, and a fixed strict slack at the inserted bridges.
One may ensure the comparison for real tails in $[0,1]$ by
retaining a fixed number of extra 2s. More explicitly, the
cut fraction stays a fixed distance from each bracketing
witness after any further real continuation once the pad is
long enough, by uniform contraction. Use half the original
distance in the choice of the bounded central window in that
argument. The same contraction gives the slack on the finite
bridges. At the remaining boundedly many sites, changes from
arbitrary tails after $m'$ extra twos affect the heights by
$O(2^{-m'}r_k)$, because the earlier maps there have derivative
$O(r_k)$. Starting with the all-2 continuations after the
winning choices, take $m'$ uniformly large and add one more
2 on either side as needed for even parity of both prefixes.
This gives the two assumptions preceding (24), with
$\ell_{P_0},\ell_{Q_0}\asymp r_k$. Start at a sufficiently
large fixed $k_0$ for the slack at $4.08,4.54$.

Flag cells admitting these choices, and put one compact set
as above in each flagged cell. Use
[the count and three grids](../2026-12-28-slices/tree.md#many-scales-or-few-prefix-pairs)
up to the **last** $k=k_0+K$ with $64r_k\ge N^{-1}$.
At most $O(B_0^{.97 K})$ intervals of length $2r_k$ suffice
for representations with at most $K/10$ successes over
these steps. Their total length is $O(N^{-.03})$. Every
remaining height has at least $\alpha n_0$ flagged ancestors
in one grid, where $n_0=m_0 k-6=\log_2 N+O(1)$ and $\alpha>0$
is fixed. Ignore grid boundaries of measure zero.

For clarity this is a finite-depth use of
[charging the whole duration](../2026-12-28-slices/tree.md#charging-the-whole-duration).
Stop launching attempts at depth $n_0$. A height not included
by the preceding construction avoids each compact set launched
before this cutoff. Every such attempt ends in a rejected cell,
possibly after $n_0$. At a flagged launch the sum over rejections
of relative lengths to power $s<1$ is at most $\omega<1$
uniformly. Waits between attempts cost at most one in length.
Thus at completion of attempt $i$ the sum of cell lengths
multiplied by $2^{(1-s)D_i}$ is at most $\omega^i$, where $D_i$
is the total number of depths spent in attempts. At the last
completion for any avoiding path with the required flags,
$D_i\ge\alpha n_0$. Summing over $i$ bounds the missed measure
by $O(2^{-(1-s)\alpha n_0})$. This proves the first line of
(19). The same argument covers the two height ranges and the
choice of either sign, by a finite sum.

In fact the union of the missed sets along the dyadic
sequence in (20) has limsup of Hausdorff dimension strictly
below 1. The insufficient-success intervals have summable
cost for each exponent above $.97$. At the last completion
at depth $q$ in the other case,
$D_i\ge\alpha n_0+\max(0,q-n_0)$. Hence at exponent
$1-\alpha(1-s)/2$ the extra factor $2^{q\alpha(1-s)/2}$
in the length cost still leaves exponential summability in
$n_0$, by the same weighted inequality. Cell lengths tend
to zero since $q\ge D_i\ge\alpha n_0$. This controls missed
**Markov heights**. The opposite difference in (19) uses
a measure estimate, with no such limsup assertion here.
