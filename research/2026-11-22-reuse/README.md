# Reuse of the independently audited length-four family

The unchanged fixed family from the [length-four proof](../2026-11-22-length4/README.md) gives two covered components:

- [4.50720882, 4.51050429]
- [4.51050436, 4.51125527] (using the preceding length-four proof at its right end).

The second therefore connects to the upstream-recorded [4.51104888, 4.52]. The gap between 4.51050429 and 4.51050436 is **uncovered by this proof**, not asserted disjoint from the Markov spectrum.

## Replay

Run `bash research/2026-11-22-reuse/verify.sh`, after independently checking the fixed family with `bash research/2026-11-22-length4/verify.sh`. The reuse script regenerates the identical DAT, checks SHA-256, reconstructs the identical 8,092,800-byte fixed mask and checks the new finite graft chains against it. The audited menu, language, arithmetic and 5,851,660 fixed rows are unchanged. No new kernel or fixed-point run is needed.

Both actual roots have central digit 3 and right outward prefix 1311. The new left prefix 1211 gives [4.50720882, 4.50993026]; the original left prefix 1212 gives [4.50991914, 4.51049931]. These overlap. For each terminal cylinder pair the independent rational script checks its legal outward words, state, reversed-continuant shapes and actual derivative ratio bin; it then checks the archived adopted bit and the absolute band endpoints. It concatenates only exactly certified overlaps or identical endpoint expressions. These bands map to actual continued-fraction sums by the unchanged finite-to-infinite argument. Extra bridge files certify the tiny spans [4.51049931, 4.51049945] and [4.51050479, 4.51050484]. The precise union is recorded in [verification.json](verification.json); some displayed subbands overlap or are redundant.

## Noncentral dominance

The same exact bounded-history argument as the adjacent proof applies with backwards depth 12. All far positions with center digit 3 have 12 backward digits lying in one legal outward half; terminal [0,1] encloses the remaining past. The program checks all legal near prefixes on both sides, and all eight fixed noncentral positions, with the fixed other half taken into account. Digits 1 and 2 need only the elementary bound below 4. Tail extrema use greedy alternating continued fractions, justified because every legal finite word can be extended by 2. The enclosures are exact rational bounds.

Both runs checked 480,147 legal far contexts. For 1211, 1,466,216 near contexts gave the global bound 4.507208813515 (far witness 313231312121). For 1212, 1,472,230 gave 4.507210928046 (left extension 13). Each bound lies below all associated claimed bands. The center therefore realizes the Markov value.
