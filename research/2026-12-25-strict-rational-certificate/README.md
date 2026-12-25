# Completeness of periodic-arm certificates for rational strict generators

2026-12-25 JST. Corollary of the general finite rational CF equality
automaton. No assertion of literature novelty, new interval or gap.

Let $\lambda_i$ be classical Perron height of a bilateral
positive-integer word and $H=\sup_i\lambda_i$. Call a rational marked
height $t$ a **strict finite-escape witness** when there exists a
bilateral word with $\lambda_0=t=H$ and
$$\sup_{i\ne0}\lambda_i<t.$$
This is a witness condition, not a property of all representations of
$t$, nor the assertion that $t$ is an interior point. The word can
have infinitely many unrelated heights below the margin.

**Proposition 1.** Every rational strict finite-escape witness can
be approximated, agreeing on any prescribed finite central word,
by witnesses of the same exact Markov height $t$ with both outward
continued-fraction arms eventually periodic. The new witnesses
retain a uniform positive noncentral margin (at least half the
original one). Hence eventually periodic-arm certificates are
complete for this strict rational generation mechanism.

Choose a finite alphabet containing the original digits (digit
$a_i$ itself is a lower bound on Perron height). Fix a compact
invariant fractional-tail interval $J\subset(0,1)$ for that
alphabet. Let $\eta=t-\sup_{i\ne0}\lambda_i>0$.
By uniform cylinder contraction, choose a radius $r$ for which each
centered local-height interval computed from the two exterior arms
in $J$ has diameter less than $\eta/2$.
Put $c=t-\eta/2$. Forbid the finite list of centered words of length
$2r+1$ whose upper endpoint exceeds $c$.
Every centered window of the original witness other than the
marked central window avoids this list: its actual height is at
most $t-\eta$ and its cylinder variation is less than $\eta/2$.

Consequently each separate outward arm avoids the forbidden list
(and its reversal; the list is reflection-symmetric by symmetry
of the two fractional-tail bounds). Specify its first $2r$ digits,
or any longer chosen finite stem. Within this regular arm language,
any pair of legal continuations has noncentral heights at most $c$:
- if $|i|>r$, its radius-$r$ window lies entirely in one legal arm;
- if $0<|i|\le r$, the fixed stems and central digit determine
  its complete radius-$r$ window, equal to the original safe one.

If the original central digit is $k$, the exact marked equality is
$x+y=t-k\in\mathbb Q$. Both arm languages, including the fixed stems,
are regular safety languages. Their rational equality graph is finite
by the balanced exact-zero policy theorem, and nonempty by the original
witness. Every nonempty exact graph admits a reachable cycle, and
repeating it consumes digits in both arms and produces eventually
periodic continued fractions. This gives the claimed witness.
Fixing arbitrarily long stems proves approximation in the original
bilateral word's cylinder topology.

**Variant.** If a rational $t$ is attained at some finite nonempty
set of positions and both infinite-direction tail limsups are below
$t$, it has a witness with eventual periodic arms. If there is just
one occurrence, the finite-escape tail bound gives a uniform strict
margin to all other positions and Proposition 1 applies. If there
are at least two occurrences, the separate equal-Perron-height theorem
already shows both arms of that original rational witness are
eventually periodic. (In fact a nonperiodic word can take any local
height at most twice, and periodic words have irrational heights.)

These results concern Markov witness existence. A Lagrange realization
requires a suitable way of returning between or padding the two
background arms; it is not automatic for an eventual periodic
bilateral word. The separate 4.1 fiber proof explicitly verifies this
extra return property.

## Rational nonmembership and a two-sided semidecision scheme

**Proposition 2.** There is a terminating exact-arithmetic procedure
certifying $t\notin M$ whenever a given rational $t$ is outside the
classical Markov spectrum. It uses a finite rational equality graph
at each successively increasing local radius. Combined with exhaustive
eventual-periodic-arm certificates, it decides the alternatives
"outside $M$" vs "has a finite-escape rational witness", whenever
one of those alternatives holds. It need not terminate for other
points of $M$.

If $t$ is below the digit lower bound there is nothing to check.
Otherwise fix a finite alphabet including every digit of any word
of global height at most $t$ (e.g. digits through $\lfloor t\rfloor$).
If $t\in M$ it has a marked witness with $\lambda_0=t=H$:
shift a sequence of near-maximal positions to the origin and take
a convergent subsequence in the compact finite-alphabet shift;
continuity of every local height and the global upper bound pass
to the limit.

At radius $r$, use the finite *necessary* forbidden list of centered
words whose lower Perron endpoint (over free exteriors $J$) exceeds
$t$. The resulting finite-type shift $Y_r$ contains $X_t$ and all
its heights are bounded by $t+E_r$ for a computable uniform
cylinder error $E_r\to0$. For each possible marked digit $k$,
enumerate the two finite initial arm words of length $2r$.
Reject those for which a known window crossing the mark is forbidden.
For each surviving pair, form the two regular arm languages with
those stems and with the necessary bans enforced wholly inside
each arm. The regular rational equality algorithm decides whether
there is a continuation with $x+y=t-k$.
These tests are exhaustive: all crossing windows are fixed, and all
remaining windows are wholly inside an arm. If every test is empty,
no marked height-$t$ word in $X_t$ exists, so $t\notin M$.

If these tests were nonempty for every increasing radius, choose one
marked witness from each radius. Compactness gives a convergent
subsequence. Its central height is still exactly $t$ by continuity,
and all local heights are at most $t$ in the limit since $E_r\to0$.
It would be a true Markov witness. Thus if $t\notin M$, some finite
radius rejects all tests and the procedure terminates.

For the positive semidecision, enumerate all finite arm stems,
nonempty digit periods and possible central digits. Exact quadratic
arithmetic checks the marked height. To certify a finite escape,
enumerate a finite central radius and a tail-window radius:
each eventually periodic arm has only finitely many distinct windows
far enough from the mark. Check a strict rational upper margin below
$t$ on all of these using free exterior interval bounds, and check
the remaining finite central local heights exactly (quadratic
arithmetic, or their common real quadratic fields). Whenever a
rational finite-escape witness exists, the first proposition or its
variant supplies an eventual-periodic-arm witness, and the strict
tail margin guarantees some finite search radius passes.

Dovetail the two procedures. The conclusion is limited to their
promise classes; it does not claim rational membership in $M$ is
decidable for all rationals, and does not address rational interior
points or Berstein's conjecture directly.
