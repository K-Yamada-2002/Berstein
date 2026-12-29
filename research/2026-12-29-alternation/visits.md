# One occurrence, recurrence and the ordinary interior

Use the notation and [three witness constructions](thresholds.md).
Consider the following two sets of numbers.

* $M_G$ consists of suprema $H$ on bilateral sequences for which
  some Perron height belongs to $G$.
* $L_G$ consists of forward limsups $\lambda$ of heights for which
  some forward subsequence of heights converges to a member of $G$.
  In particular the subsequence is required to have a limit
  **strictly inside** one of the four gaps.

With $T=4.5217505$ we have
$$
   M_G\cap(-\infty,T]=[C,T],\qquad
   L_G\cap(-\infty,T]=[R,T].
 \tag{7}
$$
The whole interval $[4.521744,T]$ lies in $L_3\cap M_3$, for
ordinary spectra on digits up to 3. No conclusion that $C$ is in
the ordinary difference $M\setminus L$ would follow from its
marked witness. In fact it is an interior point of both spectra.

## Limits forced by one periodic arm

The bound $H\ge C$ for a visit was proved in (4),(5).
When $H<R$, every visit lies in gap 3 and, in one orientation,
has $x=X$, $B\le y\le Z$. No later site *in that direction*
has height in $G$. At multiples of 9 the height
$3+X+g^j(y)$ differs from $P$ by less than $2.2\cdot10^{-11}$
for $j\ge1$, so exceeds every gap endpoint. At other positions
in that direction compare with the periodic word, changing
$1/(3+Y)$ to $1/(3+y)$ by less than $.000002$.
The periodic heights at these positions are at most $230P/232$
by the phase check, hence stay below every left endpoint. Thus
there are at most two visits in the entire sequence. If there
are two they force periodic ends on opposite sides, so the
sequences with two visits and $H<R$ are at most countable.
Both counts 1 and 2 occur. For one use the minimizer at $C$.
All its remaining positions are below the third gap by the
noncentral bounds, with the other three gaps excluded by the
common finite test. For two, cut on the $Z$ arm after long
whole periods, pad with 2s, and join a reflected copy across
the pad. The two central heights stay in the gap by convergence,
and the supremum tends to $C$ by the join checks. In particular
the infimum for two visits is also $C$, and is not attained
by uniqueness of the minimizer with one visit.

A periodic word with a visit cannot have $H<R$. For an arbitrary
finite forward limsup $\lambda$ and subsequential limit $s\in G$,
each $\epsilon>0$ permits a periodic word with a visit and
$H\le\lambda+\epsilon$. To see this take a sufficiently large
radius $k$ for the changes allowed in a height to be less than
both $\epsilon/2$ and a quarter of the distance from $s$ to the
complement of $G$. The digits are bounded far enough along the
sequence. There are two occurrences of the same radius-$2k$
block at positions arbitrarily far apart with central heights
sufficiently close to $s$. Beyond a fixed position all the
heights are below $\lambda+\epsilon/2$. Repeat the segment
from one occurrence up to just before the other. Every radius-$k$
window occurs in the original tail, including those through
the join. This gives the claim. Combined with the construction
at $n=2$, the minimum forward limsup is exactly $R$.

## Ordinary values throughout the window

Use the [strict projective cover](../2026-12-28-projective/README.md)
on the two fixed arms `1213213` and `1312313`. The
[entry check](entries.py) requires no change to that table.
The band $[1,21]$ on row 1418 in its grid gives exactly the
following entry interval by intersecting the linear inequalities.
$$
 \left[
 \frac{706377973791110964234211497}{156218038627047576689006563},
 \frac{21992467599498587042947737}{4863706463375278716580123}
 \right].
$$
It contains $[4.521744,T]$ in its interior. The 13 noncentral
bounds, including two periodic comparisons, give a common upper
bound below 4.483. The cover gives infinite arms and hence the
Markov assertion. After any sufficiently long pair of prefixes
one can join to 2s using the same state-dependent pads as there.
The noncentral bound is unchanged since all continuations were
tested. Consequently any such level is the limit of single peaks
of words with constant 2 ends. The gluing argument in the cited
proof gives the Lagrange assertion.

For $R<t\le T$ alternate progressively longer padded copies of
the witness at $R$ with progressively better padded peaks at $t$.
The 2 runs between them tend to infinity. Every site on one
piece agrees to a radius tending uniformly to infinity with
its isolated padded copy, by assigning each half of a separating
run to its nearer piece. This gives $\lambda=t$ and a subsequence
converging to the central visit of the witness at $R$.

For $C<t\le T$ retain a single visit from the $C$ example,
with the $X$ arm unchanged, and pad far along the $Z$ arm.
Its supremum stays strictly below $t$ and the visit remains
in $G$. Extend on the padded side by a sequence of padded single
peaks tending to $t$ **from below** and all strictly below $t$.
Use the interior entry, approximating levels below $t$ with
errors smaller than their distance to $t$. At each separating
run take the length so large that the changes from the isolated
copies on both adjacent pieces are less than half the respective
remaining margins, also tending to zero and preserving the first
visit. The same half-run argument permits all these choices
simultaneously. The supremum is exactly $t$. It need not be
attained at a site in this last construction. This proves (7).

## The set of possible visits

Write $V_c=\{s\in G:h_0=s,\ H\le c\text{ for some sequence}\}$.
It is empty for $c<C$ and a singleton at $C$. For $C<c\le R$,
$$
                     \dim_H V_c=\dim_P V_c=d(c),
 \tag{8}
$$
where $d$ is the usual sublevel arm dimension. In fact for
$c<R$ the left arm in the above orientation is fixed at $X$,
so the other arm suffices for the upper bound. At $R$ there is
only one additional pair up to reflection by (4). The arm projection
has upper box dimension $d(c)$ by the
[pressure argument](../2026-12-28-components/support.md#1-dimension-facts).

For the lower bound keep $X$ and cut the $Z$ arm very far out,
as above. After a long pad of 2s append arbitrary concatenations
of the same large length $m$ of the
[safe words](../2026-12-28-absolutely/words.md#5-other-end-conditions-including-safe-words)
for $c$ on the alphabet $1,\ldots,4$. All heights on the new
words are at most $c$ by the test with all exteriors. The joining
margin and cylinder contraction bound all earlier sites by $c$
and keep the visit in $G$. For any $u<d(c)$ the sum of
$(\min |F_w'|)^u$ over the length-$m$ choices exceeds one for
large $m$, by the uniform positive lower bound on the sum of
$Q_w^{-2d(c)}$ there and exponential diameter decay. The separated
block construction with those normalized weights gives dimension
at least $u$ on the free arm. Its map to the height is bi-Lipschitz,
since the prefix is fixed. Let $u$ increase to $d(c)$. Only
(8) uses this additional analytic input.
