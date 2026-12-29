# Isolated orbits at a non-Lagrange right endpoint

Let $(a,b)$ be a gap of $M$ with $4<a<b$, $b\notin L$. We impose
the following condition in this note and [the cutoff calculation](rate.md).

> No word of height $b$ attains $b$ twice at odd distance.

We call this condition (E). It permits maxima that occur twice at
even distance. It holds in particular when $b$ has degree four.
We **do not** assume a classification of the components at the
all-2 word.

Write $h_i$ for the Perron height of a bilateral word at $i$,
$H=\sup_i h_i$ and $X_s=\{H\le s\}$. Work on a bounded alphabet
containing all the digits through $\lfloor b\rfloor$. We will show that
$$
                    X_b\setminus X_a
$$
consists of **finitely many shift orbits**, every point of each
isolated in $X_b$. Every orbit is eventually periodic in both
directions. In particular $X_b$ is sofic. This finiteness is
stronger than countability from the quadratic-arm theorem.

## Preliminaries

The [finite-marker theorem](../../theory/verified/right-end-finite-markers.md)
gives the following facts. A word with $H=b$ has one-sided limsups
at most $a$ since each belongs to $L$. Thus its maximum is attained
and each arm is eventually periodic. There are either one or two
positions of height $b$, by the [three-height theorem](../2026-12-25-height-multiplicity/README.md).
A pair of these positions forces $b$ to be of degree at most two.
For each such word the other heights are uniformly below $b$. The
two eventual periodic words have maxima at most $a$. Each shift
orbit will be represented with its **first** maximum at 0, calling
its last maximum $r\ge0$. By (E), $r$ is even. We distinguish the
two directions of reading the words.

There is a fixed finite directed graph $Y$ containing $X_b$, and
a fixed integer $J$, such that no path in $Y$ contains more than
$J$ high positions. More precisely fix $\theta\in(a,b)$. Use the
[transient graph argument](../2026-12-29-cutoff/transient.md).
Choose $e>0$ so that $[\theta-e,b+e]$ misses $L$, using closedness.
Take windows of radius $m$ so long that their height oscillations
are less than $e$. All windows whose minimum height is at most $b$
are edges, overlapping in $2m$ digits. Mark edges whose maximum
is at least $\theta$. No marked edge belongs to a cycle, since
a repetition would give a periodic maximum in $[\theta-e,b+e]$.
Use the number of marked edges for $J$. In particular the graph
can be used for all the words in $X_b$ simultaneously. It also
contains all words with $H\le b+\eta$ for some fixed $\eta>0$,
by the finitely many strict exclusions.

## Joining two words

An oriented join of an orbit $A$ to an orbit $B$ is possible when
their facing periodic tails coincide in the direction of reading,
up to translation. For $A$ keep its past, and for $B$ keep its
future, translating $B$ far to the right of $A$. Require agreement
of their two periodic tails in the region between their finite
heads. Choose the parity of the translation once and for all from
those possible arbitrarily far out. The join $AB$ uses $A$ through
a cut in this common periodic part and $B$ thereafter. The position
of that cut within the overlap does not matter.

The words differ both to the right and to the left. Indeed agreement
on the whole right half from a cut would make $B$ agree with the
low periodic word on the whole line, and similarly on the left.
As viewed from the last maximum of $A$, the right arm in $AB$
differs from the original there first at a fixed offset from $B$.
Thus its change has constant nonzero sign for all large separations
of the chosen parity, by the first differing digit rule. There is
a similar nonzero change in the left arm at the first maximum of $B$.
The other arms at those two sites are unchanged. A change at one
of these peaks has the same sign at any second peak of the same
word, by (E) and strict monotonicity through an even number of
digits. Its absolute value there is comparable, by the nonzero
derivative of this fixed finite map on $[0,1]$.

The remaining sites have a uniform margin below $b$ as the
separations tend to infinity. At bounded distance from either
head this follows by convergence to the respective word. Far
from both, every shifted limit is one of the low periodic words.
It follows that **both changes cannot be negative**. If they
were, we would have $a<H(AB)<b$ for all large separations.

Draw a directed edge $A\to B$ when the change at $A$ is negative
for at least one allowed parity. The change at $B$ is then positive.
We keep a witnessing parity on the edge. Even before knowing
finiteness, any directed walk lists at most $J$ vertices, counting
with multiplicity. Indeed splice the indicated words at wide
separations in succession. Each radius-$m$ window is copied from
one word and each of the listed first peaks gives a marked edge.
This also bars cycles, including loops. The same argument bounds
walks even if one forgets the sign condition but keeps the order
from left to right. Reversing the whole construction gives the
corresponding bound for travel to the left.

## Propagation of a decrease

Suppose $w_n$ agree in the limit about the origin with the above
representative of $A$. Their right fractions at its last peak are
strictly **smaller** than in $A$. We allow either of the following.

* They belong to $X_b$.
* They are growing segments with both exterior fractions specified,
  all included digits in the bounded alphabet and all tested
  heights there at most $b$. At each end interpret the rest by a
  continued fraction in $[0,1]$, possibly terminating. The distance
  of the first differing right digit from the right end must tend
  to infinity. We only compare digits inside the segment.

In both cases the first differing digit is at a position $d_n\to
\infty$. Center there and take a limit $W$, fixing the phase in
the periodic tail of $A$, the parity of $d_n$ and the new digit.
The finite-segment case gives $W\in X_b$ too, since every fixed
window has a growing surrounding collar and heights are continuous
with errors uniform in the external fractions. The whole negative
half of $W$ follows the periodic tail of $A$ and the digit at
position zero departs from it.

If $W\in X_a$, join $A$ to this new future at the indicated offsets.
The joined word agrees with $A$ up to just before $d_n$ and makes
the very same digit change at $d_n$. Thus the height at every peak
of $A$ is strictly lowered, by (E). Every other height is bounded
away from $b$ for large $n$ by the same shifted-limit argument as
for two joined words, using $H(W)\le a$. This contradicts the gap.
Consequently $W$ is a translate of a representative $B$ with $H=b$.
Place its first peak at $l_n=d_n+O(1)$, where the offset is fixed.
The join at this alignment is exactly one defining $A\to B$.

The left fraction of $w_n$ seen at $l_n$ is now strictly **larger**
than that of $B$. To see this, the digits in the long middle are
exactly those of the join. They agree with $A$ up to $d_n-1$,
and any needed fixed part about $d_n$ agrees with $W$. Reading to
the left in the join, the first difference from $B$ is at a fixed
offset from $A$ and is copied by $w_n$ as well. Thus the signs are
the same. The new right fraction at $l_n$ must decrease by at
least this increase, since $h_{l_n}(w_n)\le b$. At the last peak
of $B$ its change is again negative and comparable in size by (E).

Here is the quantitative version used below. Let $s_n$ be the
continuant of the block strictly between the last peak of $A$
and the first peak of $B$. The starting decrease and the new
increase both have magnitude $\asymp s_n^{-2}$. Each comparison
has common prefix continuant comparable to $s_n$, by deletion
or insertion of a bounded number of bounded digits. At the first
difference the values are separated uniformly after taking
subsequences, since the two limiting fractions there have
different first digits and infinite bounded tails. Finally a word
of continuant $s$ acts on $[0,1]$ with derivative of absolute
value between $1/(4s^2)$ and $1/s^2$. Constants here may depend
on the two fixed words. No uniformity over undiscovered words
is required.

## Isolation

Suppose distinct words of $X_b$ tend to $A$. At the first peak
of $A$ their two fractional changes sum to a nonpositive number
and cannot both vanish by uniqueness of infinite continued
fractions. Pass to a subsequence and reflect if needed to make
the right change negative. In reflecting, re-center at the
new first peak. Passing through the fixed peak separation preserves
the required sign by (E). The right change at the last peak is
therefore also negative.

Propagate it as above. The translated sequence at $B$ is again
in $X_b$ with the required decrease on the right. Iterating only
$J$ times, taking subsequences as needed, gives a walk forbidden
by the graph bound. This proves isolation. The set in $X_b$
with $h_0=b$ is compact and all its members are isolated, so
it is finite. Every orbit in the difference $X_b\setminus X_a$
meets this set.

Finally $X_a$ is a subshift of finite type by the
[left endpoint lemma](../../theory/verified/gap-endpoint-fibers.md#1-a-finite-local-marker-and-the-left-endpoint).
For each of the finitely many new orbits take the graph with
its two end cycles and the finite path between them, using
separate copies of the cycles. It presents just that orbit and
the end periodic orbits, which already lie in $X_a$. The disjoint
union with a presentation of $X_a$ gives the asserted sofic
presentation. This does not assert that $X_b$ is of finite type.
