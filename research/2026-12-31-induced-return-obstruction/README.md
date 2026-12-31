# Exact finite-chart obstruction for a high-dimensional induced return language

31 December 2026. The newly classified 220-block safe ordinary background (cap <4.2) admits a small induced IFS at the all-2 quotient state: all 58 first-return words of length ≤6 from that state back to itself. These are a prefix-free menu of legal words. The separately checked invariant future and reversed-past hulls, the exact first-return enumeration (not arbitrary guessed words) and separated CF cylinders give a strict one-arm pressure lower sign at s=3/5: the integer lower sum of the minimum derivative weights is 1.001777255965. Thus the induced Cantor set has Hausdorff dimension >.6 despite the obstruction below.

**Exact finite-chart result.** For that induced IFS's single state, with 32 equal ratio bins on [.05,.95], 8192 equal height cells, both relative orientations, the full recorded rational past-shape enclosure on each arm, and a move consisting of at most one of the 58 first-return words per arm (or identity, not both identities), there exists no nonempty closed uniform cell cover of the usual normalized-width type. Two independent numerical-arithmetic implementations of an *optimistic necessary* test give identical complete deletion trajectories (19 rounds to zero, exact final mask). This is stronger than merely failing a sufficient floating discovery routine. **It is not a statement about gaps of the spectrum, nonexistence of an induced-set sum interval, or failure of arbitrary cover constructions.** In particular shape-conditioned cells, a different ratio/height partition, longer/composite return words, a multistate induction, or a different proof mechanism are not excluded.

The comparison background with 222 blocks and sharp cap 4√10/3 has a 12-word induced IFS from its all-2 state (first returns of length ≤5), also exact dim>.6. The same optimistic test retains 488,092 of 524,288 initial cells at a fixed point there; this is **only** lack of obstruction at this midpoint test, not a certified interval or a closed uniform table.

## Why the finite obstruction follows

The exact one-state chart has rational invariant tail hull [a,b] and past-shape hull [r0,r1]. The normalized one-arm coordinate is `A_r(x)=((x−a)/(b−a))·(1+rb)/(1+rx)`. A row has a sign (relative orientation), a ratio bin `[q_lo,q_hi]` for right width / total width, and a set of accepted height cells `[z/Z,(z+1)/Z]`. A uniform proof must work throughout the two past-shape hulls and its ratio bin. Select the particular rational values `r=s=(r0+r1)/2`, `q=(q_lo+q_hi)/2`. The actual physical past need not attain this exact midpoint; ruling out a uniform rectangular chart requires checking a point in that abstract parameter box, not ruling out its physical subfamily.

For each allowed move (one loop word or identity on either arm), let `l0,l1` and `r0',r1'` be the exact normalized outer endpoints of the child arm cylinders, after applying the relative orientation to the right arm. Their widths are `u=l1−l0`, `v=r1'−r0'` (positive). Then the child width proportion is

```
q_child = q v / ((1-q)u + q v).
offset  = (1-q) l0 + q r0'.
width   = (1-q) u + q v.
```

An accepted child height band `[L,H]` projects to the parent band `[offset+width·L,offset+width·H]`, using `[1−H,1−L]` instead for an orientation-reversing left word; the relative child sign is parent sign xor the two word parities. This is a simple direct substitution in the width-normalized height equation. The child past-shape interval is within the original chart (checked separately for every transposed matrix). A valid step must land in the permissible ratio range and in an accepted child band. At the selected midpoint, optimistically allow **every** ratio bin that could contain the child proportion, and union their current bands (not intersection). This relaxes the usual uniform test because the donor can be picked independently for the sampled parameters. Enclose each mapped band outward on a fine integer grid. If the union of these larger bands does not contain a whole parent height cell, no valid uniform table can retain that cell. Starting from every cell, this monotone deletion is by induction necessary for every closed uniform table with the specified chart and moves. Exact vanishing proves the stated finite obstruction.

First exact implementation: `pointwise_input.py` computes rigorous 2^-48 enclosures for normalized cylinder endpoints and widths using Fraction. `necessary_anyq.cpp` computes outward lower/upper ratio bounds and all possible ratio bins, and projected interval arithmetic with signed 128-bit integers (positive quantities below the checked grid scales). It uses floor/ceiling operations for all enclosures. Second implementation: `pointwise_direct_input.py` computes **the exact child ratio itself and exact affine offset and width jointly** at the sampled parameters using Fraction; only these final coefficients are rounded outward to 2^-56; child bins are determined by exact rational inequalities. `pointwise_direct.cpp` replays from this separately generated move geometry, with an independent interval sweep and mask intersection, no intermediate 2^-48 ratio or width enclosures. It agrees at every round and the actual final mask bytes. Different intermediate arithmetic and independent projection, but both share the verified literal chart. No floating arithmetic participates in deletion (floating value used only for formatting ratio header in the primary program).

The exact first-return and pressure audit is `loop_pressure.py`, which checks every loop against the one-digit quotient edges (prefix-free and no earlier return), enumerates all first-return words to confirm completeness at the length cap, checks every exact fractional-linear hull inclusion in both directions, and computes lower derivative-weight sums by integer power comparisons. The finite quotient is produced by deterministic next-digit transition equivalence from the already verified live 5-block language. `partition_graph.py` verifies equality of transitions at every merged state. The induction graph builder `induced_graph.py` enumerates first returns, iterates rational outward invariant hulls; no stable intersection is assumed. The relevant one-arm induced pressure bound follows from prefix-free separated graph maps and the elementary lower derivative bound.(For a word matrix a,b;c,d, absolute derivative is `(c x+d)^−2`, determinant magnitude 1. At s=3/5 its minimum s-power is `(c b_hull+d)^−6/5`.)

## Reproduce

In a scratch copy of this directory; C++17, Python 3.10+. The exact expected trajectory ignores timing fields.

```sh
# Verify the literal quotient and induced chart geometry from the saved verified languages.
python3 partition_graph.py maximal-5-safe-pilot-4.2.json 30423614405698866581847823882244 3 quotient q220
cmp q220 n5-220-q.graph
python3 partition_graph.py maximal-5-425-0.json 10141204802047196157900572596228 3 quotient q222
cmp q222 n5-222-q.graph
python3 induced_graph.py maximal-5-safe-pilot-4.2.json 30423614405698866581847823882244 6 0 regenerated220
cmp regenerated220-0.graph n5-220-loop6-0.graph
python3 induced_graph.py maximal-5-425-0.json 10141204802047196157900572596228 5 0 regenerated222
cmp regenerated222-0.graph n5-222-loop5-0.graph
python3 loop_pressure.py n5-220-q.graph 0 6 n5-220-loop6-0.graph | diff -u n5-220-loop6-0-pressure.json -
python3 loop_pressure.py n5-222-q.graph 0 5 n5-222-loop5-0.graph | diff -u n5-222-loop5-0-pressure.json -
# First replay uses separate outward geometry of every normalized endpoint/width.
g++ -O3 -std=c++17 necessary_anyq.cpp -o necessary
for x in n5-220-loop6-0 n5-222-loop5-0; do
  python3 pointwise_input.py "$x.graph" > point.graph
  ./necessary point.graph 32 8192 100 "$x-point-necessary" 0 1 20 1 - point.graph > "$x-point-necessary.log"
done
# Independent direct-ratio / affine geometry replay.
g++ -O3 -std=c++17 pointwise_direct.cpp -o direct
python3 pointwise_direct_input.py n5-220-loop6-0.graph 32 1/20 > direct.input
./direct 8192 100 n5-220-loop6-direct.sparse < direct.input > n5-220-loop6-direct.log
python3 compare.py | diff -u receipt.json -
```

No large derived files or compiled binaries are required in the package; direct geometry is regenerated locally. The primary exact zero replay took about 62.19s CPU, the independent direct replay about 57.54s CPU (plus separate Fraction input generation). All original logs and final masks are hashed. This finite diagnosis does not narrow the established spectral interval and does not warrant a change to its registry.
