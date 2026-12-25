# History-conditioned feedback clocks and coupled width bounds
2026-12-25 JST, Berstein main 688bf3a709898625e204203ef38fb0f0be33118f.
These are **exact graph/width improvements**, not an interval certificate.

## Retain recent past in a finite return graph
From the 20-state feedback-clock graph of the simple nine-ban background
CP26 + 11111311111, lift states to pairs (old state, last K digits).
Every labelled edge is duplicated with the uniquely determined suffix
update (the zero restriction leaves suffix unchanged). Start at the
all-2 root with suffix 2^K. This does not delete any word: projection
and reverse lifting of every old outgoing edge are exact. Intersect
each old shape interval with an outer enclosure determined by its
known suffix, then tighten by incoming Möbius maps; preserve root
entry shape. Verify every edge with rational arithmetic.

- K=2: 20→23 states,485→526 edges. Mean shape width across lifted
  copies .01691986→.01181864, max .03160452→.03018769.
- K=3: 20→50 states,485→1111 edges. Mean .01916656→.00375385,
  max .03160452→.01407949.
- Means compare the same lifted state copies against their original
  intervals, not unweighted old-state means.
- Complete future-language preservation follows by the exact edge
  projection/lifting; independently raw-audit all reachable contexts,
  legal moves, CF matrices, shape/hull invariance, and acyclic zero moves.

## Coupled relative cylinder-width bounds
For parent tail interval [a,b], child image [l,h], and past-shape
parameter r, the relative physical width is
  v(r) = ((h-l)/(b-a)) ((1+a r)(1+b r))/((1+l r)(1+h r)).
The existing estimate multiplies bounds for two separate factors,
losing the cancellation from the common r. For r in [s,t], express
both products in the degree-two Bernstein basis under
r=(1-u)s+u t, 0<=u<=1. Their coefficient triples are, e.g.,
  N0=(1+a s)(1+b s)
  N1=((1+a s)(1+b t)+(1+a t)(1+b s))/2
  N2=(1+a t)(1+b t)
and D similarly using l,h. All D_i>0. The quotient is a convex
combination of N_i/D_i with weights D_i B_i(u) normalized by
sum_j D_j B_j(u). Therefore min_i N_i/D_i and max_i are exact
rational bounds. Intersect them with old bounds, never weaker.
This requires no derivative root, numerical optimization, or new
geometric assumption. The supplied checker variant uses this exact
formula for child-q span obligations; discovery code uses float.

Independent exact Fraction audit of all moves and seven parent shape
subboxes (whole, halves, quarters) gives:
- max2369 feedback: 3297/3395 nonconstant old bounds strictly tighten;
  552 by >2x, 7 by >10x. Aggregate *diagnostic* relative-bound-width
  ratio .776410.
- max249 full clock: 34321/34629 tighten; 8697 by >2x, 1183 by >10x.
  Aggregate diagnostic ratio .681719.
All comparisons/counts are rational; the reported aggregate ratio
and minimum width ratio are descriptive floating conversions, not
used in any theorem. Positive coefficient proof gives continuous
validity on full boxes; nine rational sample points per tested box
are only implementation controls.

Replay:
    for h in 2 3; do python3 -B history_audit.py max2369-fvs0.graph max2369-fvs0-h$h.graph max2369-fvs0-h$h.graph.json safe-4.2369-r5.json | cmp - max2369-fvs0-h$h.audit.json; done
    python3 -B width_bernstein_audit.py max2369-fvs0.graph safe-4.2369-r5.json max249-r5.graph safe-4.249-r5.json | cmp - width-bernstein.audit.jsonl

No new interval or endpoint is asserted.
