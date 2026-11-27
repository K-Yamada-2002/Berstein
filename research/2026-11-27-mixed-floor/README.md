# A three-root extension to 4.3775

This certificate gives the closed interval **[4.3775, 4.44537] in both the ternary Lagrange and Markov spectra**. The right endpoint is exactly the previously certified left endpoint in the seven-digit construction. It is not claimed that 4.3775 is the left endpoint of the component, nor that the whole Berstein interval is covered. This is an independently replayable integer/rational certificate, not a Lean formalization.

## Why three roots are used

Work with the reflection-invariant forbidden words 1313, 3131, and 21312 in the two tails. Read the marked outward prefix on the left and on the right away from the central 3. Use 12/12, 11/132, and 11/133. The two asymmetric prefixes supply attachments that are not obtainable from the symmetric prefix. In particular, the independent exact outer diagnostic in `mixed-finite.mjs` excludes [4.3952,4.3959] from the symmetric-root submodel, but the binary-tail product after 111232/133112 gives actual guarded heights strictly inside that window. This is a distinction between models, not a gap of the spectrum.

The smaller local arithmetic windows are grafted only after legal concrete prefixes. Forty-nine guarded dyadic root bands on the same adopted mask have exact rational overlaps from 4.3775 to 4.44537. The two-sided history has 26 one-sided states, 676 ordered geometries, and 4,644,327 adopted rows. After normalization we use both the elementary band unions within a successor ratio bin and continuant-balanced paired extensions from the established atomic-floor construction. The verifier only uses the adopted Boolean mask; it does not trust the discovery kernel, its endpoint ordering, or its scheduling.

## From local heights to the spectra

For an outward pair `a/b` above, start with the finite marked word `reverse(a) 3 b` and let each arm continue in the indicated avoidance language. The raw rational guard shows that every position other than the mark has height at most 1751/400. It works with a universal enclosure [1/4,4/5] for ternary fractional tails, without a 313 restriction. Positions more than the raw exclusion radius from the mark are bounded by the forbidden-word background, and the remaining positions with digit 3 are checked explicitly; digits 1 and 2 are lower. Each deeper legal graft inherits the guard. Consequently a covered marked height in the stated range is the actual maximum and is in the Markov spectrum.

At a cut in either legal arm use the prefix-suffix automaton to reach the terminal state of a long all-2 word. In this language it is enough to add a 1 just when the outward cut ends in 2131, followed by a run of at least five 2s between the two outward pads, reflecting the second pad. The independent automaton test checks all paths and pairwise bridges; the complete suffix diagnostic also checks 14,161 pairs. A bare all-2 splice is not valid for a cut ending in 2131 because that would create 21312. Concatenate centered blocks of lengths tending to infinity with those guarded separators to make a single infinite ternary word. Fix a sufficiently large comparison radius. Eventually every window not meeting a mark is in the background language, and every window meeting a mark agrees with the corresponding window in the original marked sequence (use centered blocks at least twice the comparison radius on each side). Uniform continued-fraction convergence therefore bounds the limsup above by the marked height; the infinitely many marked windows give the opposite bound. This realizes the value in the ternary Lagrange spectrum.

## Replay

With the repository's pinned upstream checkout in place, run:

```sh
bash research/2026-11-27-mixed-floor/verify.sh
```

The replay regenerates and pins the graph, checks every offered transition and concrete shape/ratio attachment, checks all root bands and exact physical overlaps, repeats the independent rational guards and splice tests, and audits every one of the 676 geometries with the fixed mask. It does not rerun discovery. See `verification.json` for hashes and independent slice reports.
