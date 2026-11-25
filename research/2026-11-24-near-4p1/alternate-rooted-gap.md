# Exact gap for one centered 4.1 collar, not for the spectrum

Use the outward fixed roots
`A′=1212312123122` and `B′=2123313312121` with center digit 3,
or their simultaneous reflection. Consider only classical Markov
values attained at the center of such a word. The maximal gap of
that rooted set containing 4.1 has endpoints

- `a = 4.099999999972259839263465…`
- `b = 4.100000000000116542009235…`.

The exact endpoints are (3+[0;u,\bar p]+[0;v,\bar r]), with
the outward preperiods and periods in `alternate-gap.json`. They
are attained by ternary Markov witnesses and both lie in (L_3)
by explicit all-2 capping. The open interval ((a,b)) only excludes
these **fixed centered collars**. In particular, 4.1 itself has
other centered ternary witnesses; this is not a spectrum gap.
The other 4.1 roots and noncentered representatives are not ruled out.

## Counterexample-guided exact pruning

For a true centered height within (10^{-9}) of 4.1, digits at
least 5 are impossible. If a 4 occurred with all digits ≤4 then
the two tails at that 4 are both (>1/5). Hence all digits lie
in ({1,2,3}) and their tails are in (J=[.2637,.7914]).
The 39 existing necessary bans, and all 12 new ones, exclude
a specified 3 with rational lower height (>4.100000001).
The new bans were not assumed in advance: the tentative best
lower endpoint under the old rules repeatedly contained a
forced off-center height above the cutoff. Learn that finite
offending window and its reverse, then recompute. Six such
steps leave true endpoints on both sides; the upper candidate
does not move. This avoids treating the chosen W17 bans as
necessary for the full spectrum.

For the final 51 words, each length is at most 12 and the 13+1+13
fixed core is legal. A forbidden word cannot straddle the two
variable arms, so the allowed continuations of the fixed arms
are independently described by suffix automata. For any
finite prefix pair, compare its exact greedy legal extrema (with
separate alternating choices of maximum and minimum digit).
Use rational interval enclosures for these eventually periodic
values. Split the wider arm whenever the sum enclosure straddles
4.1. The complete partition visits ten prefix pairs on these data.
Among those below 4.1 the largest possible value is the displayed
left endpoint, and similarly the smallest possible value above
4.1 is the right endpoint. The verifier checks that the periodic
data agree digit-for-digit with the leaf extrema and that all
other branches lie strictly farther away. Both endpoints lie in
the window where all 51 bans are necessary. Thus exclusion holds
for the actual open interval with exact endpoints, not only a
rounded-in rational subinterval.

## Endpoint membership and independent checks

With outward periodic extensions, all noncentral radius-seven
windows can be tested in a finite word reaching beyond a whole
period on both sides, including the core and transitions. Their
upper heights are below 4.0999; hence the center attains the
Markov value. After the recorded periodic phase on each arm,
fourteen 2s supply a safe cap, also checked in every affected
radius-seven window. Use these caps in longer and longer copies
and join with all-2 separators to realize the Lagrange value
directly. The proof uses no closedness assumption about (L_3).

    python3 -B learn-rooted-gap.py necessary-complete.json
    python3 -B cap-alt-endpoints.py                  # optional path rediscovery
    node verify-alternate-gap.mjs necessary-complete.json

The Node verifier independently checks all necessary-word lower
bounds, the extremal partition, the periodic cap, and both
endpoint enclosures. The Python program searches for necessary
vetoes; the verifier does not accept a veto just because an
intermediate extremizer was discarded. No figure update.
