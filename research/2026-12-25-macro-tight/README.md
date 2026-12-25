# Tight child-height requests in real-width adaptive boxes

2026-12-25 JST, pinned main 688bf3a709898625e204203ef38fb0f0be33118f.
Companion to the exact F5 local adaptive-vs-wide comparison.
**Same eight conditional local proofs, not a closed table/new interval.**

Within a donor's already guaranteed parent interval, suppose greedy union
actually uses only a subinterval [x,y]. For fixed parent parameters the
map from child normalized height t to parent height is an increasing
affine map (with a possible canonical reflection of t). For fixed t,
the map is monotone separately in each past shape and affine in q.
Therefore inverse extrema for t(x),t(y) over the whole parameter box
are attained among the same eight corners: if t is below every corner's
inverse, every parent map sends it below x, and similarly above y.
Enclose these corner inverses in the smallest candidate child z-cell
run, retaining the original q-bin span. Recompute the forward inward
interval to ensure the actual used parent segment still fits. This is
a relative-width-chart analogue of earlier bilinear tight donors;
here no z-dependent child q projection is needed.

On the same frozen graph/mask/8 target cells as the original local
adaptive proof, the new proof has exactly the same selected moves,
same adaptive boxes and child q spans. Every requested child z-cell
range is a subset of the corresponding old range, checked by
compare_tight.py. The independently exhaustive comparison still passes
all eight adaptive targets and still rejects the specific unsplit
rule in exactly the old rational open gaps. Distinct child cells per
tested row summed 771 -> 610 (about 20.9% reduction); total cell
obligations with multiplicities 1,069 -> 765. These are actual exact
comparison counts over the 8 stored conditional local receipts, not
a general speedup or global proof of closure.

Replay requires sibling 2026-12-25-macro-local files (copy both into
an empty folder if necessary):
    xz -dc ../2026-12-25-macro-local/full-local-frozen.mask.xz > /tmp/f5-width-local.mask
    PYTHONPATH=../2026-12-25-macro-local python3 -B ../2026-12-25-macro-local/local_exact.py ../2026-12-25-macro-local/full-m3.graph /tmp/f5-width-local.mask full-local-tight.proof | cmp - full-local-tight.audit.jsonl
    PYTHONPATH=../2026-12-25-macro-local python3 -B compare_tight.py ../2026-12-25-macro-local/full-m3.graph /tmp/f5-width-local.mask ../2026-12-25-macro-local/full-local.proof full-local-tight.proof | cmp - full-local-tight.counts.json
The selected proof is stored, so recomputation of floating search is not
needed. The exploratory source is provided only for provenance.
