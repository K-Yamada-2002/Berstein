# Exact rival-height floor of the #44 construction

The existing #44 certificate with fixed arms **111321 / 121331** reaches
`[β, 4.37373] ⊂ L₃ ∩ M₃`, where
``β = (3605320 − 13996√10)/814203 = 4.3736767880593455967…``.
This improves the inside bound 4.37367679 by about 1.94×10⁻⁹. It does
**not** identify the left endpoint of the component containing 4.52.
The registry uses the inward rational 4.373676788060. There is no new
Lean claim. Neither the six forbidden words nor the adopted family change.

## Separate the central arithmetic from the rival-height bound

The original fixed certificate is the #44 graph and adopted bitmap
at commit `77c1b1c93f2b108e6c8313b3725375c72d24fec3`. The two SHA-256
pins are unchanged, as are the geometry, ratio bin, and contiguous
atoms 17 to 30 for the fixed arms. A separate BigInt check binds
the complete rational interval [4.37367678805, 4.37373] on these same
bytes. Thus central values are already available strictly below β.
The obstruction to certifying them using a **uniform** guard is not
a hole in this band's successor table.

For other centers with digit ≤2 the elementary ternary bound is
below β. For a rival 3, build the forward automaton from the literal
last eight digits, retaining shorter initial contexts as needed.
A legal block can be extended precisely when its new final word
avoids the six bans; the maximal banned length is nine. At an unknown
rival after the fixed arm, condition on the full incoming context:
the outward tail follows the forward automaton, whereas the inward
tail follows its reversals and may enter the fixed marked block at
the start context. Both choices include every possible true tail.
An infinite reverse path that does not reach the fixed block is
allowed for bounding purposes. For a rival inside either fixed arm,
compose the specified prefixes with the extremal continuations.
Ordinary globally legal background is also checked, separately,
by branching only to outward length eight before exact extrema.

Continued-fraction digit cylinders have strict order on the invariant
interval [5/19,19/24]. Choosing the extremal feasible digit in alternating
order, using reachable sets for the reverse automaton, therefore bounds
every infinite path. A repeated state set and parity gives an eventual
period. Compute its quadratic fixed point and compare the positive roots
by integer square-root bounds, with exact equality checked by matching
the radical coefficients. The maximal bulk witnesses have outward arms
`1212(overline1323)` and `11131212(overline1323)` (or exchanged). Their
exact Perron sum is β. Arbitrarily long legal windows of this witness
can be put far from the mark using the previously checked suffix pads.
Consequently β is also the sharp supremum of rivals across the allowed
tails, not a claim about which heights the full classical spectra exclude.

The independently written radius-32 guard checker passes at
4.373676788060 as a control. The exact alphabet, 784 verified pad pairs,
and the proof of infinite descent are unchanged from #44. For any
marked height in [β, 4.37373], all positions of the actual realization
are bounded by it. In the concatenation of increasingly long marked
blocks, any local limit at bounded distance from a mark is a position of
that realization; limits moving away from the marks are legal background.
Thus the same blocks give the Lagrange limsup, including equality at β.

## Replay

Run `bash research/2026-12-01-exact-rival-floor/verify.sh`.
The default replays the fixed-family check. The optional
`--reuse-verified-closure` replays input semantics, new physical bound,
guards, and padding while relying on the previously accepted audit
of the hash-identical #44 family, not on a newly generated or partial mask.
