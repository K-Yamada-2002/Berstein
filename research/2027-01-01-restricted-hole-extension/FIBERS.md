# Two improved strict fibers inside the prior restricted-model hole

1 January 2027 JST. The previously identified open interval
(4.100400001,4.100548029) is a hole only in the earlier finite
eleven-family cross-product model, **not** a gap in L or M.
We target its rational levels 775/189 and 857/209.

Both already occur in the independently verified denominator≤220
certificate of 14 December (prior raw rows are in
`controls/prior-rows.txt`, from the original uncompressed
file with SHA256
41c30349a49a9335d9e60b69784059ddaf921f04d5431494b61bf641b368d26a).
The earlier theorem supplied a strict Cantor fiber dimension
lower bound 1/50, with six initial copies of the first return
prepended to restrict each left-arm cylinder to width <0.001.
We do **not** claim new membership of these points.

The two new, much larger guarded constructions independently prove

    dim_H K_t > 1/8,
    t+(K_t−K_t) ⊂ S ⊂ L₃∩M₃,

at both rational levels. They have the following literal data:

| level | outward stems (left, right) | loops | lengths each arm | weight sum over 10^8 |
|---|---|---:|---:|---:|
|775/189|12121, 2122|4353|≤64|100003233|
|857/209|21231, 12123|951|16–50|100038927|

Both use the same five ordinary bans
131,2132,2312,2313,3132. The exact stem-transformed residual
matrix and every paired return identity are verified separately
by direct bilinear digit recurrences and independent matrix products.
The literal left-loop intervals in J=[5/19,19/24] are disjoint,
also independently certified by the prefix-free test. For
each loop i, its derivative lower bound
(m_i=576/(19c_i+24d_i)^2) and the literal positive rational
weight z_i satisfy (z_i^8<m_i), with sum z_i>1.
The same strict mass-distribution argument as in the companion
grid package gives dim_H K_t>1/8.

## Ordinary height guard and padding at every cut

Both stems start with two binary digits, so any noncentral 3
has its full radius-two window inside an ordinary arm.
The exact maximal ordinary height bound (G=139957/34155)
is checked by the 60 legal windows in each independent audit.
The complete mixed entrance rectangles, allowing independent
exterior tails anywhere in J, are strictly between G and
4.52173. Their exact lower margins above G are recorded in
both audit receipts; approximately 0.002482858 and0.002587315
respectively.

For each cut after either stem or a complete return, the
literal checker tests every distinct length-three terminal
interface, while the matrix checker verifies the actual
common suffix-automaton state. Their padding witnesses are:

- 775/189: left suffix 121 (state 21), right suffixes
  122 or222 (state 2); immediate all-2 padding for every cut.
- 857/209: left suffix 231 (state 231) requires pad digit **1**
  before the infinite all-2 tail; right suffix 123
  (state 23) admits immediate all-2 padding.

The pad and the first four 2s are checked exactly; every ban
contains a 3 and has length at most four, so continuing the
2-tail remains legal. All pairwise stem/loop and loop/loop
interfaces are certified, ensuring arbitrary independent
loop concatenations are legal. The exact matched loops preserve
the rational equation and both continued-fraction denominators
grow without bound, giving exact t for any matched infinite
choices. Independent choices give t+K_t−K_t and remain genuine
strict global maxima by the mixed entrance rectangle guard.
Every cut padded by the stated legal word and all 2s gives a
strict finite defect; the standard support closure/repetition
argument places the limits in S and L. This covers **all** choices,
not just periodic return repetitions.

## Physical scale improvement

The direct and independent matrix diameter checks compare the
extreme complete left loop image intervals after the stem.
They each contain a real member of K_t, from repeating the selected
loop forever. For 775/189 the exact lower diameter is

    diam K ≥ 4525366540545791150378922600327/16227125677813682265020995480778648
           ≈ 0.00027887665569343786,

and for 857/209,

    diam K ≥ 10434696455517475403281/148876209933608984887938262
           ≈ 0.00007008975080821043.

Thus diam(K−K) is at least twice those numbers.
The earlier published K used six initial copies of its first
return, giving entire left-stem cylinder widths bounded above
by approximately 3.69178e−65 and3.82565e−72 respectively.
The prior control files reconstruct those exact stems directly
from the prior literal rows; the exact diameter receipts bound
their full left-stem widths. This is a substantial improvement to
the explicit constructed physical scale, not just a change of
a dimension lower bound.

These numbers are **diameters of compact subsets**; they are
not widths of proven intervals. The finite families may have
large holes between their supported points.

## Replay

    for p in 775 857; do
      python3 -BS audit_hole.py certs/$p.json.gz | diff -u audits/$p-digit.json -
      python3 -BS audit_hole_matrix.py certs/$p.json.gz | diff -u audits/$p-matrix.json -
      python3 -BS diameter.py certs/$p.json.gz | diff -u audits/$p-diameter.json -
      python3 -BS diameter_matrix.py certs/$p.json.gz | diff -u audits/$p-diameter.json -
      python3 -BS diameter_matrix.py controls/$p-prior.json | diff -u controls/$p-prior-diameter.json -
    done

Optional discovery sources/logs are in `discovery/`.
The exact residual-state BFS identifies SCCs, then restricts
each large SCC to an ordered out-and-back-distance core
of ≤30,000 states; the literal loops are obtained by
first-return A* on the compressed graph. The discovery
search does not claim exhaustion/minimality and is not
needed for the proof. No interval registry changes.
