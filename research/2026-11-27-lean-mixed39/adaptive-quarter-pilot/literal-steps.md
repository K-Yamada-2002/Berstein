# Literal one-sided and two-hop transport, and a finite Perron guard

Base of this replay: private #40 `f80cc468ae47a214e15da429dbae42dcdffab4d4`.
Numerical source (read only): `2f55605b49905f87ae8c56c715b756746de44a31`.
The packed table and regenerable graph retain their previous SHA-256
receipts; `replay-literal-rows.sh` checks them before indexing bytes.

## Concrete local transport

The new two rows use actual finite histories, not only shape variables
and admissibility flags. The kernel checks their forbidden-word history,
context, parity, remembered suffix, and their verified greedy periodic
anchors. It bounds actual height knots and the squared ratios of
continuant denominators, not a round-off approximation of the shapes.

| Row | Literal outward prefixes | Actual move(s) | Child bins |
|---|---|---|---|
| g9, −155, atom 21 | 111111111111 / 11111312131 | 2 / empty | −35, −34 |
| g175, −43, atom 2 | 11111223312 / 1111131121213 | 132 / 112, then 13 / 1 as the other donor from the same parent | (24,25), (75,76) |

A `LiteralSuccessor` retains the target in a child atom band, legality,
the chart labels and certified extrema, its true ratio enclosure, and
every requested bit in both possible child bins. For the second row the
donors overlap and neither alone covers the parent. The first misses the
parent's upper endpoint, the second misses its lower endpoint. The
kernel proves both strict endpoint inequalities, not merely a sample
that falls on each side. The first move's greedy-spine admission is
also checked. The donors are alternatives for the same parent, not two
successive levels of an infinite descent. The g9 hop is proper even
though one side does not move.

The printed theorem is for the displayed **literal** input prefixes.
It does not quantify over all incoming continuant shapes or every ratio
allowed by C++ for those row indices. The directed extraction binds
eight byte offsets to the hash-pinned file outside Lean. Inside Lean
the index rule (including swaps for positive bins), little-endian
interpretation and all requested bits are checked. Clearing just bit
37 in one g9 child bin is rejected even while admission in the other
bin and the parent survives; a wrong spine prefix is separately
rejected. Exact interval order for the real g175 input uses finely
bracketed continued fractions; the original numerical verifier does
not become a kernel assumption.

## Corrected window semantics and a concrete rejection test

The new `finitePerronCheck_sound` uses only an observed finite window
and the universal enclosure [1/4,4/5] for each ternary residual tail.
No boundary condition says the unobserved digits must avoid a ban.
At the R7 noncentral 3 at offset −18, Lean checks a literal ultimately
periodic tail exceeds the old directed upper; the old upper is
rejected and a correct radius-20 Perron bound for that concrete point
passes. This tests the formerly problematic crossing of the marked
center, not a refutation of the repaired #49 argument.

`markedValue_mem_markov_of_windows` uses the unchanged upstream
Markov definition and dominance lemma. If a checked window exists at
every noncentral site with a cap below the mark, the mark is in M.
It does not prove the window collection is exhaustive, or produce
such a bi-infinite sequence for every target.

## Replay and remaining boundary

```sh
p=research/2026-11-27-lean-mixed39/adaptive-quarter-pilot
bash "$p/replay-literal-rows.sh" /path/to/Berstein/numeric-checkout
bash "$p/verify-lean.sh" /path/to/verify-freiman-constant /path/to/lake-cache /path/to/lean
```

`verify-lean.sh` uses Lean 4.32.1
`f054605aea4b840552cca2e725580bffd1e1b704` and Mathlib
`520045ab14e26149ee970e2e617ca04b09bde5d6`. New theorem axiom
prints are checked for the ordinary `propext`, `Classical.choice`,
`Quot.sound` only (some use a subset). The arithmetic/graph replay
uses Python, a C++17 compiler, and exact source/input pins.

The missing connection is still a closed certificate supporting
repeated compatible literal transitions for every target, then
exhaustive noncentral windows, central exceptions, and the Lagrange
padding argument. Neither the local height bands listed here nor
an extension of the previously established interval is proved to
belong to the spectra by this draft.

### Why the next certificate should not just expand these first rows

The optional `--closure` argument to `replay-literal-rows.sh` runs an
exact C++ diagnostic. It visits each selected required
(geometry, negative canonical bin, atom) once. It carries all necessary
child bins (including the reciprocal swap), and the entire used atom
span. A comparison trims each span only after rechecking both
neighbor inequalities and the child mask. This greedy traversal is not
minimal, and every visited edge is checked by the original exact row
arithmetic, not by Lean. At the 2,048-cell cap the ordinary root had
13,517 distinct required cells without trimming and 11,050 with it;
the two-donor root had 14,683 and 14,161. None closed at this cap.
These numbers count discovered cells including the root and checked
ones, not merely the pending queue. A successor strategy deliberately
optimized for a compact recurrent subsystem is a better candidate for
the next small full proof than porting the entire greedy envelope.
