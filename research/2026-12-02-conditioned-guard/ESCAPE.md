# Moving through a risky suffix without using it as a landing state

The extra palindrome is W25 = `3132312121311131212132313`.
The independent rational guard can be tightened to
`4.373676787270` by using strict lexicographic digit-cylinder
order for far tails, rather than crude depth-15 hulls everywhere.
The two sides have already passed direct rational tests for every
rival at distance up to 15. The W25 automaton explicitly connects
all 49 live suffix states to a length-25 separator and checks all
2,401 ordered pairs. Full semantic and closure checks are separate.

Retaining the old normalization does not require its anchors to
be realized in the restricted language. They are coordinate
origins and widths. The infinite sequence comes from successively
chosen legal extensions, with actual suffix membership maintained
and both cylinder diameters tending to zero.

One conservative strategy allows a move from an old state only if
it avoids W25 on all compatible extra histories. This initially
loses 12 of 270 cells in a risk-stratified matched sample. A
small 78-side monitor adds singleton suffix copies but keeps
conservative fallback states; of 60 placements of those 12
families, 30 pass and 30 fail. The bad placements are concentrated
where a suffix matches late positions of W25. This gives a new
operation: exclude long pending matches from successor landing
states, but allow paths to *traverse* them and exit inside a
single already-checked multi-digit move.

The no-landings set at lengths 23 and 24, with four new length-11
escape strings and 364 additional continuant-balanced paired
moves, loses zero cells on that same 270-cell sample. The lengths
22/24 control loses one. Neither represents full closure.
Independent checks validate 22,182 transitions, 35,433 pairs
and the nominal coordinate semantics for 23/24; a separate
DFA checker validates all 21,980 allowed edges in the restricted
graph. The unchanged-side delta test justifies reusing old
one-step witnesses for 10,703,204 adopted rows, but the 13,050,968
affected rows require checking. The larger affected scan finds
failures outside the 270-row sample. The inherited mask therefore
cannot be used as a certificate.

A further variant pairs all 38 escape lifts, including 34 moves
whose one-sided strings were already in the old atlas. Restricting
new pairs to only *new* one-sided strings misses this degree of
freedom. It has 43,165 total pairs and independently verified
geometry. It should be compared on observed full-scan failures,
not on the original 270-row success. Subdividing a normalized
atom and subdividing physical derivative-ratio bins are distinct
controls; neither can be passed off as reducing the rival bound.

Inputs anchoring the report are pinned original #44/46 DAT and
bitmap, the immutable archived guard data, and the explicitly staged
escape source. For the new atlas: generate escape suffix list,
run the nominal generator at `--memory 2 --depth 4 --spine 10
--width 140 --pitch 51/50 --shape-steps 10 --grid 32`, then apply
the same `bands-atomic.py` and `add-balanced.py … 3/2` from #44,
the no-landings monitor and the independent transition/coordinate
checks. Use exact closure results only if all reachable proof
rows close. The current registry stays unchanged.
