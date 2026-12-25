# Two distinct spectral gap certificates from a finite outer language

This is an independent, small review unit for the all-2-component sieve
in [PR #131](https://github.com/K-Yamada-2002/Berstein/pull/131).
It does not require its pressure estimates, a new interval, or the
full replay of PR #127. It establishes a criterion, not a newly found
gap in the Berstein range.

## Relation to existing literature

The graph distinction itself has a direct precedent in Vincent Delecroix,
Carlos Matheus and Carlos Gustavo Moreira,
[*Approximations of the Lagrange and Markov Spectra*](https://arxiv.org/pdf/1908.03773#page=5),
Sections 4–5 (Figure 3 and Theorems 7–9). Their graph approximation
uses an edge on a cycle for Lagrange values and an edge on a path
between cycles for Markov values, with weights bounded by the
designated edge. The formulation here retains that distinction,
but uses exact continued-fraction extrema and a rational safety
threshold to obtain explicit complementary intervals. The graph
distinction is not claimed as new.

## Theorem

Let $4<t<4.4$. Take any finite set of ternary forbidden words,
each certified to force the Perron height at a specified position
strictly above $t$; let $U$ be the minimum of their certified
lower bounds and $4.4$ (use $4.4$ for the empty list).
Let $Y$ be the full forbidden-word shift and $G$ its finite
labelled presentation by the canonical forbidden-word automaton. Define

* $A$: the maximum central Perron height over all bilateral paths in
  $G$, including transitions between distinct strongly connected
  components;
* $B$: the maximum over bilateral paths confined to any one cyclic
  strongly connected component of $G$.

Then $A\in M$, $B\in L$, $B\le A$, and
$$
 (A,U)\cap M=\varnothing,\qquad
 (B,U)\cap L=\varnothing.
$$
In particular $B<A<U$ explicitly produces $A\in M\setminus L$.
An empty interval is not a certificate; the entire all-2 component is
only one of the components contributing to these maxima.

### Proof

All classical bilateral witnesses of height $<U$ are ternary:
digits at least 5 are excluded, and a 4 would have two fractional
tails each at least $1/5$. A classical one-sided witness of limsup
$<U$ is eventually ternary by the same estimate after discarding
a sufficiently long initial segment. A finite forbidden window would
force a height at least its certified bound. For a one-sided witness,
the error from the finite left arm tends uniformly to zero as the
center tends to infinity (or follows directly from the CF cylinder
diameter). The strict margin below $U$ therefore implies there are
only finitely many forbidden occurrences.

The labels of all bilateral paths form a compact shift-invariant
space. The center-height function is continuous. A maximizing path
has center height $A$, and every shifted center has height at most
$A$. Thus its Markov value is $A$; any witness below $U$ belongs
to this space and has height at most $A$.

In a cyclic strongly connected component attaining $B$, choose
an extremal bilateral path. Concatenate its centered finite windows
of increasing lengths, using connecting paths within that component.
The resulting one-sided label word has Perron heights tending to
$B$ along chosen centers; all its bilateral shift limits remain
in the component and have heights at most $B$. Hence its
Lagrange value is $B$. Conversely, an eventually allowed
one-sided tail admits a path in the canonical automaton (read it
from the empty-prefix state), and the path
eventually remains in one cyclic strongly connected component,
because the condensation graph is acyclic. Every shift limit is
realized within that component. Its limsup is at most $B$.
This proves the claims. The all-2 sequence has height below $t$
and ensures nonemptiness.

## Effective computation

For $A$, remove vertices without an infinite past or future
(equivalently retain vertices reachable from a cycle and able to
reach a cycle). Then enumerate every remaining edge, including
inter-component edges. For $B$, enumerate edges internal to each
cyclic SCC separately. Fixing an edge with central label $d$
makes its two outward tails independent; maximize their continued
fractions separately and add $d$. The alternating lexicographic
order on digits gives extremal eventually-periodic tails via
finite-state refinement (use the doubled states recording parity).
In the left direction use the reversed edges. Each resulting value
is a sum of two quadratic CF tails plus a digit. Exact algebraic
comparison or disjoint rational enclosures suffice; never turn
overlapping enclosures into a strict comparison. In implementation,
report both peaks, their witness tails, and the strict safety
threshold separately. A finite-prefix maximum alone is insufficient.

Regression fixture: alphabet {1,2}, sole forbidden word 21. Its two
cyclic components are the constant loops, both of which contribute
to $B=2\sqrt2$. There is a bilateral path with all 1s on the left
and all 2s on the right. The first 2 is the maximum:
$$
 A=2+(\sqrt5-1)/2+(\sqrt2-1)>2\sqrt2=B.
$$
All later 2s have left tails less than $1/2$, and digit-1
centers have height below 3. The exact inequalities can also be
checked by integer square-root bounds at denominator $10^{18}$:
$3.032247551122989896<A<3.032247551122989899$,
$2.828427124746190096<B<2.828427124746190098$.
This fixture is a check of the finite-language extrema distinction,
not a claim that this ban is sound for the classical spectra at
these heights.

## Completeness in principle

For fixed $t\in(4,4.4)$, use the centered-window outer SFT from
the [finite-memory sandwich](https://github.com/K-Yamada-2002/Berstein/blob/0ccb5a67a7979b150953bb4ceb646a1ef91bfaa6/research/2026-12-25-memory-upper/README.md)
with error $E_r\to0$; every local ban has lower bound $>t$.
For each radius both peaks are at most $t+E_r$ and belong
to their respective classical spectra. If $t$ is in a gap of
one of the closed spectra, choose $E_r$ smaller than the distance
from $t$ to the next spectral point above. The corresponding
peak must be strictly below $t$; hence it is the true left
endpoint of the gap containing $t$, and the explicit certificate
covers $t$ since $U>t$. This gives a semidecision by finite
enumeration for each actual spectrum separately, not an efficiency
guarantee or a termination proof on spectral points.

The proof and regression example are independent of the unreviewed
density and endpoint-fiber dimension arguments in #131. A future
sieve implementation should distinguish the all-2 peak, $A$, and
$B$; no new numerical certificate for $4.1$ is asserted here.

## Return tests for an individual centered witness

A useful refinement is to specify not just a height but the
bilateral word realizing it. Let $x\in(4,4.4)$, and let a ternary
bilateral word $y$ satisfy $\lambda_0(y)=x$ and
$\sup_i\lambda_i(y)=x$. Use the full centered radius-$r$
de Bruijn graph $G_r(x)$: vertices are length-$2r$ words, and
edges are length-$2r+1$ words, retained precisely when the
rational lower bound of their central Perron value is at most
$x$. The bounds are those of the finite-memory sandwich above;
write $I_r(e)=[l_r(e),u_r(e)]$ for the rational enclosure
of an edge and $E_r$ for the common width bound tending to zero.

**Witness-level criterion.** The word $y$ is a subsequential
forward shift limit of a single orbit with Lagrange value $x$
if and only if its centered window belongs to a closed walk
of $G_r(x)$ for every $r$.

For necessity, the positive separation between $x$ and the
finitely many excluded lower bounds implies a limsup-$x$ orbit
eventually obeys the graph at each fixed radius. The given
centered window recurs arbitrarily late along the shifts
converging to $y$. Two occurrences of its edge give a return.

For sufficiency, for each positive integer $r$ choose one closed
walk carrying the marked window. Its repeated label sequence
is periodic, agrees with $y$ on $[-r,r]$ in the marked phase,
and has all heights at most $x+E_r$. Concatenate segments
consisting of whole periods of these sequences in order of
increasing $r$, starting each at its marked phase. Repeat the
period enough times that the segment has an interior marked
center at distance at least $r$ from both seams, and length
greater than $4r+2$. For any fixed observation radius $k$,
all sufficiently late seams join words agreeing with $y$
on $[-2k,2k]$ around the shared phase. Thus a radius-$k$
window crossing such a seam also occurs in an adjacent
periodic word. Other windows lie entirely within segments.
Uniform continuity of the Perron height bounds the upper
limsup by $x$, by first letting the segment index tend to
infinity and then $k\to\infty$. The designated interior
centers converge to $y$ and their heights tend to $x$.
This proves the criterion without requiring an orbit bounded
by $x$ at every position. In particular, it is not a
bounded-gap recurrence assertion.

### Exhaust the entire candidate fiber for nonmembership

For each radius form
$$
 C_r(x)=\{e\in G_r(x):l_r(e)\le x\le u_r(e)\}.
$$
If no edge of $C_r(x)$ belongs to a cyclic SCC (equivalently,
lies on a closed walk), then $x\notin L$. If no such edge has
both an infinite past and an infinite future in $G_r(x)$,
then $x\notin M$. These are finite negative certificates even
when the exact global peaks $A$ and $B$ of this outer language
are both at least $x$. Rejecting just the edge of a single
known representation cannot exclude the height.

For the first assertion, any limsup-$x$ witness has arbitrarily
late near-maximal centers. For fixed $r$, a recurrent
central edge along a subsequence of these centers must have
an enclosure containing $x$ and be cyclic. Conversely,
a cyclic candidate at arbitrarily large radii produces
periodic sequences of Markov (hence Lagrange) value between
$x-E_r$ and $x+E_r$: the marked central height supplies the
lower bound and the retained edges the common upper bound.
Closedness of $L$ gives membership. For the Markov test the
same argument uses bilateral paths with the candidate edge.
A Markov witness whose supremum is not attained can be
shifted along a maximizing subsequence and compactness
gives a centered witness of the same height. If bilateral
candidate paths exist at arbitrarily large radii, their
centered subsequential limit realizes the Markov value $x$.
Thus both tests eventually reject nonmembers, although the
explicit graph sizes can be prohibitive.

For a designated edge with source $u$ and target $v$, record
$1+\operatorname{dist}_{G_r(x)}(v,u)$, or infinity if there is
no return, together with $E_r$. This is the shortest period
of a closed walk carrying the marked window, not necessarily
the least period of a particular chosen period word.
It is a lower bound for the period of any periodic witness
of height at most $x$ matching the window. If $y$ is
nonperiodic this profile cannot stay bounded on an
unbounded set of radii: bounded-period label sequences
form a finite set, so arbitrarily long matching windows
would force $y$ periodic. Different centered witnesses of
the same height can have different profiles. This provides
a symbolic diagnostic for the generator geometry, without
identifying it with any particular interval verifier's
parameters.

No new numerical nonmembership claim is made here.
