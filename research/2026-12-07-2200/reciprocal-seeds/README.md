# Reciprocal-ratio seed experiment

Swapping the two arms replaces the exact ratio ρ by 1/ρ and preserves
the normalized band parameter: the two weighted contributions trade
places and the sum is rescaled by the same positive scalar as its
chart width. The true ratio cuts are (51/50)^k. The partner of a bin
k is −k−1; the unmatched highest bin remains unchanged. The exact
dyadic input encloses all true cuts, and every one of this atlas's
35,069 labeled moves has its swapped counterpart.

We can therefore enlarge an **untrusted proposal** by taking its union
with the reciprocal arrangement. An independent closure check still
has to pass on every retained row. Treating the symmetry as a proof
transfer instead would require stating it for true ratio cuts and
handling the outward dyadic input enclosures explicitly; that is not
used in the released proofs.

On the same 58 sampled geometries of a B9 compressed atlas, start
with the 34,341 selected source atoms. The exact one-step test rejects
106. The reciprocal seed expands to 61,895 atoms, rescues 80 of those
106, and has 27,528 new atoms that pass this step. No closure is implied.
A bounded follow-up from the same reciprocal seed checked 20,000
cells and 215,869 atoms, with 36 failures, 61 reroutings and 327,204
reachable atoms still unresolved. It did not eliminate the required
entry.

For prospective proof scheduling, the B19 quotient's direct workload
would fall from 1,985,075 to 1,707,309 rows if the exact transfer
argument were implemented and validated. The census keeps unpaired
chart rows and counts a saving only when the mirror has an existing
portable proof or the two mirrored rows otherwise both require direct
checks. These are counts, not a claim of a faster completed verification.

To generate an expanded seed from a chart-format candidate and a
frozen input mask:

    python3 reciprocal-seed.py candidate.dat original.bin expanded.bin

To reproduce a census, give triples of graph, original selected mask,
and affected-mask path (or - if no partition exists):

    python3 reciprocal-grid-screen.py candidate.dat original.bin affected.bin
