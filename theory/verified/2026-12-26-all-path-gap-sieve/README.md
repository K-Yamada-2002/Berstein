# An all-path gap sieve for the classical Markov spectrum

This independent variant of the all-2-component sieve in PR #131
(head d20e84e6142337f763224248a650604c01435490) does not use the
interpolation, dimension, smoothing or pressure claims of that stack.
It distinguishes a genuine classical Markov gap from a gap in a chosen
component. No new interval or previously unknown spectral gap is claimed.

## Theorem

Fix rational $4<t<4.4$. An exact mathematical procedure halts if and
only if $(t,t+\delta)\cap M=\varnothing$ for some $\delta>0$.
On stopping it produces a finite ordinary forbidden-word set whose
three-digit shift is exactly $X_t=\{u:m(u)\le t\}$, and numbers
$\theta\le t<U\le4.4$ such that $\theta\in M$,
$X_s=X_t$ for $\theta\le s<U$, and $(\theta,U)\cap M=\varnothing$.
The condition detects a right-hand gap, not necessarily $t\notin M$:
$t$ may itself be a gap's left endpoint. This is not a decision
algorithm for membership or interval inclusion.

Write $m(u)=\sup_i h_i(u)$, where
$h_i=u_i+[0;u_{i-1},\ldots]+[0;u_{i+1},\ldots]$.
If $m(u)<4.4$ then every digit is at most four. A digit four would
give height strictly above $4+2/5=4.4$, so the three-digit alphabet
suffices for the claimed gap. Every infinite tail on 1,2,3 lies in
$[1/4,4/5]$, by $0<x<1$ and $1/4<1/(a+x)\le4/5$.
The all-two point has height $2+2(\sqrt2-1)<t$, so a correct strike
never eliminates the whole shift.

## Exact global maximum

Start with no bans and $U=4.4$. Build the ordinary suffix automaton:
states are empty and all proper prefixes of forbidden words; appending
a digit moves to the longest suffix in the state set, unless a forbidden
word has just been completed. Any legal bi-infinite sequence has a
state path (bounded past determines the state); conversely any
bi-infinite state path labels a legal sequence.

Delete vertices with zero current indegree or outdegree until stable.
Every remaining edge lies on a bi-infinite path, since it can be
extended indefinitely in both directions. No edge on a bi-infinite
path is removed. **Retain the entire resulting graph, including edges
between distinct strongly connected components.** The all-two
component alone can omit nonrecurrent Markov witnesses.

For each viable edge maximize the left and right outward tails
independently in the reversed and forward graphs, starting respectively
at its source and target. To maximize an infinite continued fraction,
choose alternately the least and greatest next digit, starting with
the least. At the first unequal positive-integer digit this alternating
lexicographic order gives the order on continued-fraction values.
Retain all reachable endpoints for the chosen prefix when the graph
direction is nondeterministic. Every chosen edge admits infinite
continuation by pruning. The reachable state set and parity are a
deterministic finite system, so repetition of the pair proves the
maximizing digit sequence is eventually periodic. The nonempty nested
compact sets of paths realizing its finite prefixes have a common
path. The tail is obtained from the positive fixed point of the
period Möbius matrix and the preceding prefix; it is quadratic algebraic.

For each edge add its label to the two independent maximizing tail
values. The largest such height, $\theta$, belongs to $M$:
concatenate the maximizing arms at that edge, producing a legal
sequence whose central height is $\theta$; every other height is at
most $\theta$ by the global bound. The graph is nonempty. For
$4<t<4.4$ only label 3 needs to be examined: centers 1 and 2 have
height below 4, whereas some legal sequence has Markov value in
$(4,t)$. Indeed use a single central 3, tails
$z=[0;2,2,\ldots]$ and $1-z=[0;1,1,2,2,\ldots]$.
Change one sufficiently distant 2 in the first tail to 1 at the
parity which increases its value; the resulting central height lies
in $(4,t)$ and all other centers are below 4. This sequence survives
every certified strike.

All comparisons are exact in the mathematical procedure. A finite
algorithm expresses every eventual-periodic tail as a rational
linear combination of 1 and a square root of a positive integer
discriminant. Factor and reduce discriminants, express values in a
multiquadratic field with rational coordinates, recognize equality
of coordinates, and otherwise refine isolating rational intervals
until the nonzero difference has a definite sign. Trial division
already suffices for finiteness; efficiency is not asserted.

If $\theta\le t$, halt. Otherwise select an edge attaining $\theta$.
Read outward finite prefixes of the maximizing arms, always
extending the smaller denominator (ties left). A prefix with
denominator $q$ is a Möbius map of derivative magnitude at most
$q^{-2}$ on $[0,1]$. Lower bounds for its continuations in
$[1/4,4/5]$ converge to the true tail. Eventually the sum of the
lower bounds plus the center label exceeds $t$, with a rational
certified lower bound $z>t$. Ban the resulting centered word
and optionally its reverse, which has the same lower bound.
Set $U=\min(U,z)$. The strike is new since it occurred in the
surviving graph. One may add other certified strikes simultaneously
provided at least one comes from an edge achieving the global maximum.

## Soundness and termination

Invariant: every three-digit sequence with $m<U$ survives the bans.
Initially this is trivial; it persists because a strike certifies
central height at least $z>t$, and the new $U$ is at most $z$.
In particular $X_t$ survives at every stage; other alphabets are
excluded below $4.4$ as above. On stopping every surviving sequence
has $m\le\theta\le t$, hence the surviving shift is exactly $X_t$.
For $\theta\le s<U$ the invariant implies $X_s$ is included in
this shift, and the cap gives the reverse inclusion. Thus there
is no Markov value strictly between $\theta$ and $U$.
Termination implies the stated right-hand gap, including the case
$\theta=t$.

Conversely suppose $(t,t+\delta)\cap M=\varnothing$. Every
nonhalting graph maximum belongs to $M$ and hence is at least
$t+\delta$. Balanced reading keeps the denominator ratio (and
reciprocal) at most 4. Once both denominators exceed
$2/\sqrt{\delta}$, the accumulated height uncertainty is less than
$2/(2/\sqrt{\delta})^2=\delta/2$. The strict strike therefore occurs
by then. Each length-$l$ denominator is at least the Fibonacci
number $F_{l+1}$; each arm extends only while it has the smaller
denominator. Before either exceeds the Fibonacci-guaranteeing length
the process either ends or extends the other arm having denominator
below the target. Both lengths are consequently
$O(1+\log^+(1/\delta))$, uniformly across graph stages. If
strikes are shortened while retaining their strict lower bound,
the length bound only improves. Every nonhalting round introduces
at least one distinct word from this fixed finite collection. Thus
there can be only finitely many nonhalting rounds.

## Sample and separate verification

The portable sample uses only Python integers, fractions and integer
square roots. The search script `all_paths.py` retains all viable
paths by degree pruning and uses greedy sets of endpoints with
eventual repeats. It instead adds strikes from all three-edges
whose certified lower heights exceed the target, including the
maximizing edge if a comparison is conclusive. It conservatively
returns **undecided arithmetic** on overlapping enclosures, not
exact equality recognition. Its round cap also returns unknown.
The executable is thus a conservative experiment and not the
unbounded algorithm of the theorem with exact equality comparison.

The separate `check_all_paths.py` reconstructs every forbidden-word
lower bound and reconstructs the graph, pruning edges by missing
predecessors/successors. It computes finite-radius rational
upper bounds on every viable height by a min/max interval recurrence
in the respective graphs. This verification does not import the
search code. Both of the following points are inside previously
proved gaps; no new gap is claimed.

| Target t | Updates | Bans | Viable states | Edges | Radius to certify |
|---|---:|---:|---:|---:|---:|
| 4.080492 | 11 | 61 | 204 | 453 | 11 |
| 4.08050004 | 19 | 91 | 358 | 787 | 11 |

The certified rational caps are 1222111622/299501055 and
2932644958/718697449 respectively; the minimum strike lower bounds
are 14849414/3639123 and 2111450820/517449037. In both cases the cap
is strictly below the target and the minimum strike strictly above it.
The sample files retain the full forbidden sets and exact bounds.

From this folder:

```sh
set -eo pipefail
python3 -BS all_paths.py 20 4.080492 4.08050004 | diff -u samples.jsonl -
python3 -BS check_all_paths.py samples.jsonl | diff -u independent_caps.jsonl -
```

The state-set traversal is independent of PR #131's lexicographic
rank refinement; the final certificate uses rational interval
recurrence instead of extrema. The proof of the all-path stopping
criterion is separate from the computational examples.
