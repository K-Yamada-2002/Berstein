# Replay controls and continuing candidates

**No new spectral interval is certified in this morning's draft.** Keep
the verified reach of the 4.52 component at the exact #46 value β,
and retain the earlier exact right endpoint.

## Deeper geometric cover with unchanged old closure

The independently checked #44 bitmap suffices for the interval of
*marked site values* [4.3735087, 4.3737756], using the nine grafts
in `logs/deeper-chain.json` (202 adopted atoms in total). This is not
an interval of maxima: other positions can exceed the marked value.
To reproduce without discovery: run the pinned exact #46 setup to
get candidate.dat, candidate.json and adopted.bin, then call
the original BigInt auditor with the chain, endpoints
43735087/10000000 and 10934439/2500000, and root 111321/121331.
Independently locating two depth-8 atlas seams and filling them at
depth 10 produced these grafts; there is no assumption of closure
in a newly changed table.

## First possible noncentral excursion, resolution and stopping states

At T=4.37367678805 the first possible noncentral site strictly above
T is distance 22 from the mark, in the original six-ban product
with outward prefixes 111321/121331. The near 30 offsets at
distance ≤15 pass direct rational tests; every farther competing
radius-15 window must match one of the two raw extremal words in
`logs/risky15-raw.json`. Neither window is compatible with either
seeded arm at distances 16–21, even if it overlaps the fixed arm.
At distance 22 there are four compatible finite placements. A
direct positive rational lower bound on a legal witness is
about 4.373676788050565 (see `logs/first-risk.json`); a separate
BigInt recurrence rechecks its sign. This is an excursion
from the possible witness family, not a claim that it occurs
at fixed exact marked height T. In fact, by fixing an arbitrarily
long central prefix then appending a sufficiently distant
extremal window, no nonempty open slab of physically attainable
marked values strictly below β can make *all* corresponding tails
safe. The relevant goal remains at least one safe pair for each
individual target.

Reproduce the guard: `python3 verify-sparse-guard.py
4.373676787270 15 111321/121331 3132312121311131212132313 --bulk-extrema`.
The added language constraint permits the almost exact rival floor
from independent finite estimates; this is not proof of successor
closure for the constrained language. Results for candidate deletion
search are explicitly provisional.

In a frozen 120-cell matched sample of wider scan losses for
escape23 on the unchanged old bitmap, splitting each normalized
atom into two leaves one subatom passing in 117 cells, neither in
3, and both in none. This is not a rescue of any whole parent
cell, but it localizes losses within the atom and motivates
searching a 64-atom family. As a contrast, splitting the derivative
ratio bin into four equal exact cuts saves only 4 of 48 placements
around the 12 original static failures. At the one remaining
22/24-escape failure, all 8 refined ratio cuts still fail.
These are one-step matched controls, not spectral gaps.

## Independent short-word chart around 4.2

Among all inclusion subsets of the seven reversal groups of the
earlier 13-word chart, the only minimal passing subset at guard
4.1989 is `{131,31323,32313}`. The two latter words are reversals.
The example uses outward 11/11 and the central exception. The
exact all-position bound for noncentral sites is
(97409−1795 sqrt(35))/20676≈4.197602862707303, with independent
radius-12 rational control ≤4.197603. This differs from banning
323 altogether. It has 26 states: a first actual wider search
round at width ±180 retained 7,056,278 atoms, and [4.199,4.201]
physically binds on that frozen candidate. The much narrower
[4.199999,4.200001] binds by one atom on several distinct,
balanced concrete grafts; these are exact arithmetic, not
recursive coverage. Preserve both the candidate and failed
scopes for the next pass.
