# Branch-clock with the entire nine-ban X language

24 December 2026 JST, main `5aaf16351a3c661e103a6278c2b1597583d5cc92`.
The earlier [9-ban X background](../2026-12-23-short/README.md) is
already proved to have maximum $(609-31\sqrt{26})/110<4.09999$
and Hausdorff dimension of its tails $>0.649110741755$.
The prior finite-return clock graphs retained selected finite
18/40/80/225 first-return alphabets, with corresponding proven
dimension bounds $>.5,.53,.56,.58$. The present clock preserves
the *whole* live future language from the all-2 root, rather than
selecting a finite alphabet of complete returns. It does not
change the background language or assert a new dimension bound.
**No new spectral interval, endpoint, gap or (H).**

## Construction and independent checks

Start from the forbidden-prefix suffix automaton and remember
the last three digits. Generate all raw states reachable from
the all-2 root. Trim states with no infinite successor path;
the generator also checks that every remaining state can
return to the root. Invariant real-tail and raw-past hulls are
computed as rational intervals by 48 rounds of outward rational
rounding. The output itself is subsequently checked for strict
invariance.

First quotient states with equal legal future languages, then
split their classes according to a greedy bound .04 on the joined
past-shape width, with the all-2 root separate. Refine classes
until labelled successors agree, so this is a deterministic
language congruence. Keep branching states and contract each
finite forced chain into a digit-word edge (no infinite forced
cycle). Compress the resulting ordinary graph to 16 branch
states. Add 12 and 23 two-choice restrictions at the
three-successor nodes into separate partial states with the
same raw-past hull; each partial state must consume a digit on
its next move. Add legal compositions of up to two ordinary
block steps with a 9-digit limit on the composition (mandatory
single blocks retained), allowing a final partial restriction.
There are **40** states in the resulting chart, including the
partial states, and **1,033** move edges. The largest ordinary
past-shape hull width is exactly
$46415397/1562500000=0.02970585408$.
(The graph uses fixed rational outward hulls; this is a width of
the invariant boxes, not a dimension or actual range claim.)

The independent [raw audit](trie_audit.py) checks all 1,033
prefix matrices and exact interval/shape inclusions, enumerates
43 reachable graph/raw-context pairs and 1,115 raw path
checks directly from the 9 explicit forbidden words, checks
zero-digit acyclicity and the all-2 strict realizable root.
The independent [language equality audit](full_clock_language_audit.py)
does not import the generator or trust its quotient labels:
it builds the live raw suffix graph anew, with exactly 20 live
raw contexts, and checks the shortest positive ordinary block
for each allowed first digit against the forced raw chain to
the next branch in every reachable ordinary graph/raw-context
pair. Every ordinary state is reached, 17 reachable ordinary
pairs and 47 exact shortest-block transitions match. Therefore
every infinite live raw future from the all-2 root can be
represented by the graph, in addition to all its paths being
legal. The raw-language dimension and background value already
proved for X are retained without a finite-return truncation.

For reference, the new full-language chart therefore retains
a proven $>.6491$ tail dimension with essentially the same max
ordinary shape-box width as the previously verified finite
40-return clock (about .02970585). The chart state counts are
not a controlled performance comparison or a guarantee of
closed projective coverage. Exact stable-band closure is still
required.

## Replay

`bash replay.sh` independently regenerates the graph with
`python3 full_clock.py x-bans.json x-full-m3-.04.graph --memory 3 --cap .04 --depth 2`
and checks byte identity of graph and generation JSON, raw-language
audit and complete live-future equivalence. The earlier X cap and
dimension proof is linked above; this graph construction does
not recompute either quantity.

The floating candidate generator `physicalhub.cpp` is a heuristic
only. At grid 24×192, $q_{min}=.04$, $|z|_{max}=.99$, with 40
point-sampling rounds it retained 11,750,477 of 14,745,600
rectangular cells (not a rigorous elimination or interval theorem).
The new inverse/ordinary hybrid search is separately tested on
this candidate; whole-mask closure not yet established.
