# Geometric union-of-return-block states and cost-based feedback clocks
2026-12-25 JST, Berstein main 688bf3a709898625e204203ef38fb0f0be33118f.
**Exact legal-move graph infrastructure, not a closed interval table.**

## Geometric groups
A complete feedback clock has ordinary hubs and finitely many
first-return words at each hub. Their CF hull images are pairwise
disjoint in the current background (exactly checked). A contiguous
group of return words defines another legitimate future subset,
with tail hull from the lowest image endpoint to highest endpoint
and unchanged past-shape box. Add this state as a zero-digit
restriction from the hub (or a strictly larger group), retaining
all positive old moves corresponding to the selected first-return
words. Also permit composing an existing positive word with a
terminal group restriction in one move. This gives extra choices
in balancing the two actual cylinder widths; unlike appending
one long return word, the group can retain several branches.
No zero cycles are possible since consecutive zero restrictions
strictly reduce the finite set of return words. Existing old
states/moves are preserved. Every new positive edge projects to
an old edge, and every new zero edge is a contained restriction.
Thus the entire root future language is unchanged.

Choose a binary grouping hierarchy by splitting at the largest
rational gap between consecutive first-return images. The two
children are used as restriction states whenever they contain at
least two leaves (singletons already have direct positive moves).
These cuts are heuristic; exact verification is independent of
cut choice. For the 20-state,485-edge nine-ban background at
cap4.2369:
- top split only: 32 states,1144 edges.
- top two split levels:42 states,1877 edges.

Independent graph audit reconstructs each first-return image
ordering, checks all group hulls and exact selected word subsets,
verifies all old outgoing selected edges remain, checks every
new edge's projection and strict zero restriction, and verifies
raw forbidden paths and rational hull/shape invariance via the
separate graph checker.

## Cost-aware feedback selection
The first-return clock with fewest hubs need not be the cheapest
for pairwise covering: merging many hubs can produce a huge
return alphabet. The generator instead scores mandatory edge count
times (1 + total states/100), allowing insertion/deletion of
ordinary hubs when the complement remains acyclic. This is not
a minimality claim. Independent existing feedback audit proves
the selected clock still gives **all** first return paths.

- 4.2369: 7 hubs/20 states/485 edges/max return length11
  →13 hubs/28 states/306 edges/max length5.
- 4.2498 larger 27-ban background:7 hubs/19 states/1721 edges/
  max return length15→16 hubs/33 states/482 edges/max length9.
  First geometric group level on the latter yields54 states/1103
  edges; complete graph/hull audit passes.

Replay:
    for k in 1 2; do
      python3 -B geometric_audit.py max2369-fvs0.graph max2369-geogap$k.graph max2369-geogap$k.graph.json safe-4.2369-r5.json | cmp - max2369-geogap$k.audit.json
    done
    python3 -B full_clock_language_audit.py safe-4.2498-r5.json max2498-r5.graph | cmp - max2498-r5.audit.json
    python3 -B feedback_audit.py max2369-r5.graph max2369-fvscost.graph max2369-fvscost.graph.json safe-4.2369-r5.json | cmp - max2369-fvscost.audit.json
    for v in fvs0 fvscost; do
      python3 -B feedback_audit.py max2498-r5.graph max2498-$v.graph max2498-$v.graph.json safe-4.2498-r5.json | cmp - max2498-$v.audit.json
    done
    python3 -B geometric_audit.py max2498-fvscost.graph max2498-cost-geo1.graph max2498-cost-geo1.graph.json safe-4.2498-r5.json | cmp - max2498-cost-geo1.audit.json
