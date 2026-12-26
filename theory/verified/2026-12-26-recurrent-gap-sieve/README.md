# Recurrent-component gap certificates and compressed all-path search

2026-12-26 JST. Based on main `248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae`,
the independently reviewed classical Markov all-path sieve of 26 December,
and the existing rank C++ finder. **No new global gap or interval is
claimed.** The theoretical stopping criterion below is for the entire
classical Lagrange spectrum, not a selected Cantor set or a single recurrent
component. The finite experiments are separate from that theorem.

## 1. All-SCC right-gap semidecision for the classical Lagrange spectrum

For rational $4<t<22/5$, there is an exact mathematical procedure
which halts if and only if some $(t,t+\delta)$ is disjoint from $L$.
At a halt it produces a finite set of necessary ordinary forbidden words,
a number $\theta_L\in L$, and a rational $U>t$ such that
$\theta_L\le t$, $U\le22/5$ and $(\theta_L,U)\cap L=\varnothing$.
This detects a gap immediately to the right of $t$, including a gap with
left endpoint $t$; it does not decide membership or prove there is a
gap in the Markov spectrum.

### Necessary bans for eventual Lagrange tails

Write $h_j=a_j+[0;a_{j-1},\ldots]+[0;a_{j+1},\ldots]$ on bilateral
words. For one-sided sequences the left continued fraction is truncated.
If the limsup of the latter heights is $\ell<22/5$, its digits are
eventually ternary. Indeed digits at least five cannot occur far out, and
once all digits are at most four, either neighboring tail of a far-out
digit four is strictly larger than $1/5$; such a digit four forces a
height greater than $22/5$. Once the digits are ternary, sufficiently far
out both the future and truncated past tails lie in $[1/4,4/5]$:
using a positive tail below 1 gives $>1/4$, and applying one more
ternary reciprocal map gives $<4/5$. The same interval contains every
bilateral ternary tail.

A strike is a finite word $w$ with a marked position whose exact rational
height lower bound over unrestricted exteriors in $[1/4,4/5]$ is
$z_w>t$. Put $U=\min(22/5,\min_w z_w)$ (ignore the second minimum
if there are no strikes). Any sufficiently far-out occurrence of $w$
in a one-sided continued fraction with limsup $\ell<U$ would force
height at least $z_w\ge U>\ell$. This is impossible sufficiently far
out. Hence its ternary suffix eventually avoids **all** the strike words.

### All recurrent edges, not just one component

Construct the ordinary suffix automaton of the finite bans. Its states
can be the empty word and the proper prefixes of forbidden words.
Appending a digit follows the longest such suffix unless a ban is
completed. After sufficiently much past, the state is determined by
the past suffix. Its bi-infinite labeled paths therefore give exactly
the corresponding avoidance shift.

Let $G^{\rm rec}$ retain every edge belonging to a directed cycle,
equivalently every edge internal to a strongly connected component
(SCC), over **all** cyclic SCCs. This discards inter-SCC edges even
when they admit a bi-infinite path, unlike the classical Markov sieve.
A one-sided infinite path in a finite graph eventually stays within
one SCC: the condensation graph is a finite directed acyclic graph.
Its eventual labels can then be extended indefinitely to the left
inside that SCC. Truncating the left continued fraction instead of
using this extension changes its value by an error tending to zero;
this follows from the standard convergent denominator bound.

For an internal directed edge, maximize the two outward tails
independently over paths in its SCC, starting at its source and target.
Concatenation is legal. Thus the sum of those maxima and the central
digit is the largest height at the edge. Let $\theta_L$ be the
maximum over the edges of $G^{\rm rec}$. Compactness realizes each
maximum; that over a finite graph is attained. Every ternary point in
the eventual avoidance suffix described above has limsup at most
$\theta_L$, so
$$
L\cap(-\infty,U)\subseteq(-\infty,\theta_L].
$$

In fact $\theta_L\in L$. Choose an extremizing edge and a bilateral
path in its SCC achieving that central height. Join finite centered
segments of that path, with radii tending to infinity, using finite
return paths in the same SCC (strong connectivity). The resulting
infinite forward graph path extends to a bilateral path in the SCC.
All its bilateral heights are at most $\theta_L$, and the heights
at the selected center positions converge to $\theta_L$ by uniform
continued-fraction continuity. The truncated past in the one-sided
Perron formula differs by an error tending to zero. Its limsup is
therefore exactly $\theta_L$. Equivalently, close longer centered
segments individually to periodic paths in that SCC, whose maxima
converge to $\theta_L$.

The graph is nonempty at each stage: the constant-2 word survives all
strict strikes at $t>4$. It even has a recurrent cap greater than 4:
start with one 3 whose two outward tails are
$[0;\overline{2}]=\sqrt2-1$ and
$[0;1,1,\overline{2}]=2-\sqrt2$.
The height is 4. Alter a sufficiently distant digit 2 to 1 in the arm
at the parity increasing its value; the central height then lies in
$(4,t)$, and all other digits are 1 or 2. Periodically repeat a long
centered block separated by a long 2-run. Its maxima converge to this
height, so a periodic ternary word has height in $(4,t)$ and
survives every strict strike.

### Stopping and converse

The algorithm uses the exact `all-path-gap-sieve` extrema procedure
inside $G^{\rm rec}$: alternating lexicographic greedy selection on
an infinite legal path, retaining all reachable endpoints when needed,
gives an eventually periodic extremal tail, with finite state-set/parity
repetition. Its quadratic value can be compared exactly; sums of two
such values are exactly comparable to rational $t$ by algebraic
arithmetic (including equality).

If $\theta_L\le t$, stop. The preceding inequality proves
$(\theta_L,U)\cap L=\varnothing$. In particular, for $\theta_L<t$
the left endpoint of the component of the complement containing $t$
is the exact maximum $\theta_L\in L$.
If $\theta_L>t$, take an extremizing edge and read finite outward
prefixes of both arms, extending each time the arm with smaller
convergent denominator. The unrestricted rational lower height
bounds converge to $\theta_L$. Eventually their sum exceeds $t$;
add that centered strike (and optionally its reverse), and repeat.

Conversely, if $(t,t+\delta)\cap L=\varnothing$, every nonhalting
$\theta_L>t$ belongs to $L$ by construction and thus
$\theta_L\ge t+\delta$. The uncertainty in a tail after denominator
$q$ is at most $q^{-2}$. The balanced-denominator rule bounds the
required prefix lengths uniformly in terms of $\delta$, independently
of the current graph: a newly extended denominator is at most four
times the previous one, and denominators grow at least as Fibonacci
numbers in the prefix length. Once both exceed $2/\sqrt\delta$ the
total uncertainty is less than $\delta/2$; the strike must already
occur. There are finitely many words of the resulting bounded length.
Each strike from an actual recurrent path is new, since no banned word
occurs on that path. Therefore the procedure must halt.

Only the **recurrent** maximum is used to decide a Lagrange gap.
For an outer avoidance graph the all-path maximum $\theta_M\in M$
can be strictly larger: an inter-SCC path need not recur. If
$\theta_M\in(\theta_L,U)$, the preceding certificates also give a
Markov value outside $L$. The two-state fixture in this folder
exercises the distinction (1-loop, one-way 3-bridge, 2-loop):
its all-path maximum is $3+(\sqrt5-1)/2+(\sqrt2-1)>4$ whereas its
recurrent maximum is $2\sqrt2<3$. This fixture is a graph example,
**not** a classical $M\setminus L$ claim, because its absent edges are
not certified necessary bans at such a threshold.

### Abstract continuous-height corollary (oracle formulation)

Let $A$ be a finite alphabet, $X=A^{\mathbb Z}$, and let
$\varphi:X\to\mathbb R$ be continuous. Define
$\mathcal L_\varphi=\{\limsup_{j\to\infty}\varphi(\sigma^j x):x\in X\}$.
For a finite collection of forbidden centered words, assume each
forbidden cylinder (with its designated center position) has
$\inf\varphi>t$. Let $U>t$ be a common strict lower threshold
for those infima. Any $x$ with limsup below $U$
eventually avoids the forbidden words and its eventual suffix graph
path stays in some SCC. By extending that suffix backward within
the SCC, and using continuity on the compact full shift, its
limsup is bounded by the maximum of $\varphi$ over the bilateral
paths in all cyclic SCCs. If there are no such paths, there is no
limsup below $U$.

When the recurrent graph is nonempty, the maximum $\theta$ is
attained by compactness (finitely many SCCs, each compact path
space). Join longer and longer centered blocks of an extremizer
within its SCC. The resulting bilateral labeled point stays in the
SCC, its heights are all at most $\theta$, and selected heights
converge to $\theta$ by continuity. Thus
$\theta\in\mathcal L_\varphi$. If $\theta\le t<U$ we obtain
the same right-gap exclusion. If $\theta>t$, uniform continuity
gives a finite centered cylinder around the extremizer with
$\inf\varphi>t$; strike it and repeat. Under a true right gap of
size $\delta>0$, every nonhalting extremum is at least
$t+\delta$, so one uniform continuity radius works at every
nonhalting step. The strike cylinder is new because the extremizer
is a path in the current avoidance graph. There are finitely
many cylinders of that radius, giving termination (or earlier
emptiness of the recurrent graph).

This corollary requires an oracle for exact extremum comparisons
and strict cylinder lower bounds, or appropriate effective
hypotheses. Continuity alone does not provide these algorithms,
especially for equality at a gap endpoint. The **effective**
semidecision proved above uses the specific algebraic continued-
fraction extrema and rational comparisons; no unconditional
computability claim is made for arbitrary continuous heights.

## 2. Exact deterministic graph quotient and incremental strikes

The discovery graph is deterministic (at most one successor per digit).
Two vertices have equal finite right languages iff, after completing the
graph by a nonaccepting sink and declaring every actual vertex accepting,
they are equivalent states of the finite deterministic automaton.
The partition-refinement code computes this equivalence.

A quotient class has the same available digits and destination classes
at every representative. Therefore every finite path of the quotient
lifts starting from any representative of its initial class. For a
bilateral quotient path, lift longer and longer finite windows; by
compactness of the finite state space there is a coherent bilateral
lift. Conversely every original path projects. Thus the labeled
bilateral shifts are equal, so both their all-path and periodic extrema
are equal. This does not remove the requirement to consider every SCC.
The recurrent maximum in any finite graph is the supremum of periodic
maxima, as proved above. A quotient may identify SCCs, but cannot change
that value.

When adding a batch of new forbidden words, take the synchronized
product of the current graph with the new batch's suffix automaton.
Start from every old vertex paired with the empty new suffix; enumerate
reachable states and trim vertices without an infinite past or future.
The product accepts precisely the old bilateral paths avoiding the new
bans. For a surviving old path, the new suffix state at each site is
fixed by finitely many preceding labels, so that pair is reached by
starting sufficiently far back at the appropriate old state and empty
suffix. No bi-infinite product path can contain a new ban: after a
long enough preceding window the suffix transition is synchronized.
Hence the trim and the quotient preserve the intended shift.

The product can be more expensive than a full trie rebuild: at large
checkpoints the temporary product exceeded five million states before
pruning, although rebuilding all literal bans used fewer than one
million raw prefix states. Rebuild+quotient is supported as the
practical choice. Do not infer a universal speed-up or state-count
asymptotic improvement.

## 3. Bounded implementation and independent cap checker

`compressed-opt.cpp` is the discovery executable. It uses exact
finite alternating-prefix ranks; the two rank buffers are advanced
incrementally in depth. Duplicate edge arm-key pairs need only one
test. For each distinct pair, a directed $2^{60}$ integer enclosure
of the exact rational continued-fraction cylinder endpoints filters
most comparisons. Ambiguous comparisons and all accepted strikes use
arbitrary-precision GMP. For the global peak, the exact comparisons are
restricted to pairs whose rounded ceiling is at least the largest
rounded floor. Other pairs cannot attain the exact maximum. This
filter does **not** use floating-point comparisons. Prefix matrices for
one strike are computed only once. Seed lower bounds are checked by one
exact reciprocal pass in each direction per word.

The implementation is conservative: resource/depth/round limits are
unresolved; it reports a strict gap only when a rational upper
enclosure of the peak is below the target, not when an exact equality
would suffice for the unbounded theorem. A stopping report requires
separate verification.

`independent_caps.cpp` reconstructs every strike lower bound using
exact rational reciprocal recurrences (no matrices, no rank search).
It reconstructs the literal suffix graph by directly scanning every
suffix of every candidate transition, without failure links, product
or quotient. Iterative Tarjan SCC + reachability to/from cyclic states
independently select viable edges. In mode M it retains all viable
edges, even crossing different SCCs; in mode L it retains only internal
edges. For each graph state it brackets **both** the minimum and
maximum continuation values, using a directed dyadic recurrence at
scale $2^{60}$. For extrema $m_s,M_s$, the recurrences are
$m_s=\min_{s\stackrel d\to r}1/(d+M_r)$ and
$M_s=\max_{s\stackrel d\to r}1/(d+m_r)$, applied separately to both
graph directions. Starting enclosure $[1/4,4/5]$ is valid for both
extrema. The largest edge height is then bounded from *both* sides by
taking the maximum of the corresponding lower/upper sums. In
particular, even an **unsuccessful** gap test with a lower cap above
the threshold certifies that a spectral point (the exact cap) lies in
the recorded rational bracket. No root or closed-interval certificate
is produced.

### Tests already executed

* 200 random partial graphs and 500 incremental ban batches: independent
  Python direct-suffix reconstruction, simultaneous edge trim, exact
  Moore right-language refinement and reachability-based cycle edge
  selection all agree. Includes 64 empty graphs and 284 strict quotient
  reductions.
* 1,200 random digit prefixes (length 0 through 30): independent exact
  Fraction reciprocal recurrence encloses both rational endpoints within
  the C++ filtering bounds.
* Known gap tests 4.080492 and 4.08050004: all-SCC and all-path runs
  have exactly the same 61 and 89 strikes as the original C++ samples.
  Quotient states 118 and 127 instead of 204 and 350 literal viable
  states. Both the original independent exact Fraction cap checker
  and the new direct-suffix/Tarjan/dyadic checker establish the known
  gaps. These are below the conjecture range and were already known.
* Two-state non-returning-3 fixture independently demonstrates strict
  distinction between recurrent and unrestricted graph cap.
* A matched round-zero test at 31,429 bans near 4.100000007351:
  all basic, cached, filtered, seed-optimized executables produced the
  **same JSON bytes**, peaks, 346,537 quotient states, and 144 possible
  next strikes. Observed wall times (same seed, shared machine load)
  basic 29.805 s, basic with rank/pair cache 36.332 s, filtered 19.221 s,
  seed-optimized 6.607 s. This is one observed comparison, not an
  asymptotic result or controlled equal-load benchmark.

## Reproduce the compact tests

```sh
set -eo pipefail
work="$(mktemp -d)"
g++ -O3 -std=c++17 compressed-opt.cpp -lgmpxx -lgmp -o "$work/find"
g++ -O3 -std=c++17 independent_caps.cpp -lgmpxx -lgmp -o "$work/check"
g++ -O2 -std=c++17 graph_test.cpp -o "$work/graph-test"
"$work/graph-test" > "$work/graph-cases.jsonl"
python3 -BS graph_audit.py "$work/graph-cases.jsonl" | diff -u graph-audit.json -
g++ -O2 -std=c++17 grid_fixture.cpp -lgmpxx -lgmp -o "$work/grid-fixture"
"$work/grid-fixture" > "$work/grid-cases.jsonl"
python3 -BS grid_audit.py "$work/grid-cases.jsonl"
g++ -O2 -std=c++17 cap_fixture.cpp -lgmpxx -lgmp -o "$work/cap-fixture"
"$work/cap-fixture" | diff -u fixture.json -
for spectrum in M L; do
  "$work/find" 4.080492 45 24 "$work/a-$spectrum.bans" audit "$spectrum" > "$work/a-$spectrum.json"
  "$work/find" 4.08050004 45 24 "$work/b-$spectrum.bans" audit "$spectrum" > "$work/b-$spectrum.json"
  diff -u known1.bans "$work/a-$spectrum.bans"
  diff -u known2.bans "$work/b-$spectrum.bans"
  "$work/check" 4.080492 "$work/a-$spectrum.bans" "$spectrum" 18
  "$work/check" 4.08050004 "$work/b-$spectrum.bans" "$spectrum" 18
done
printf '2\n' > "$work/bad.bans"
if "$work/check" 4.080492 "$work/bad.bans" M 18; then
  echo "ERROR: unjustified ban accepted"; exit 1
fi
```

No upstream files, interval ledger or figure are changed. The experiments
near the conjecture range are resource-bounded and have separate logs and
checkpoints; no result is conflated with a theorem about the entire target.
