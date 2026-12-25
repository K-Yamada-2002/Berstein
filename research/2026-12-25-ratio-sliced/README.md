# Ratio-sliced child donors with exact coupled width bounds
2026-12-25 JST, Berstein main 688bf3a709898625e204203ef38fb0f0be33118f.
**Local strict improvements and a known positive control; no new
Berstein interval or global gap assertion.**

For an actual parent width fraction q and a positive relative
width ratio R=v_right/v_left, the child fraction is
    q' = q R / (1-q+q R).
Over a parent shape box use exact coupled Bernstein width bounds
to get R in [Rmin,Rmax]. Old donor selection first encloses q' in
a span of ratio cells, then intersects their z-mask runs and
requires a single common child z interval. The new donor permits
a separate child z run in each q' cell, as follows.

If actual q' lies in child cell [c,d], then
    q ∈ [ c/(Rmax(1-c)+c), d/(Rmin(1-d)+d) ]
by monotonicity. Intersect that rational interval with the
original parent q box. For this possibly much smaller range,
compute the exact uniform parent-z image of any allowed
z run from that specific child row, evaluating all shape/ratio
corners with the standard affine image formula. Intersect those
parent images across every potential child q' cell. Every actual
parameter belongs to one checked child cell, so every point in
the resulting parent interval is represented by a valid child
band. This admits matching child z intervals that vary with q'
and preserves the actual shape/q correlation through the inverse
q constraint. It is at least as permissive as old common-run
box selection: each old common child run is available in every
row, and evaluating on narrower parent ranges cannot reduce
its uniform image. No approximation used in the exact checker.

## Strict local controlled comparison
Frozen donor mask: 32-state geometric graph of simple nine-ban
safe background, Q=32/Z=256/q0=.12. The discovery program scanned
48 canonical nonempty rows and found gains in 12, totaling29 cells.
The exact independent auditor checks one entire gained cell in
each of the 12 rows using **only the whole parent shape/q box**
(no adaptive parent splitting). It then exhausts every move pair
and every old common child-run with exactly the same Bernstein
bounds, and proves a rational open uncovered subsegment in the
same cell. Thus gain is specifically due to ratio-sliced child
runs/inverse ratio constraint, not added moves, finer parameters
or adaptive parent subdivision. The frozen donor mask itself
is unproved, so comparison is strictly conditional local.
Raw graph, exact hull/shape and zero-cycle checks included.

## Known Hall positive control
On the same C4 16-state control as the earlier macro test, the
sliced checker reproduces the same closed mask of1,032,192
cells; exact replay verifies19,474 donors and8180 boxes.
This is a known easy C4 sum control, not any new spectral
interval. The proof and frozen mask are separate files.

Replay (Python standard library, zstd):
    zstd -dc max2369-geogap1-point.mask.zst > /tmp/ratio-sliced.mask
    python3 -B local_exact_sliced.py max2369-geogap1.graph /tmp/ratio-sliced.mask max2369-sliced-local.proof $(python3 -c 'import json;print(" ".join(json.load(open("safe-4.2369-r5.json"))["bans"]))') | cmp - max2369-sliced-local.audit.jsonl
    zstd -dc hall-sliced.mask.zst > /tmp/hall-sliced.mask
    xz -dc hall-sliced.proof.xz > /tmp/hall-sliced.proof
    python3 -B -c 'import multi_exact_sliced as m;m.verify("hall-k2-m2.graph","/tmp/hall-sliced.mask","/tmp/hall-sliced.proof",[])' | cmp - hall-sliced.exact.json
The sliced certificate format is distinct: donor records contain
a,b,cl,ch followed by zl,zh for each child q row cl...ch-1.
