# Any gap in the target has width less than 9.5×10⁻⁸

There is no open interval of length `9.5e-8` contained in
`[4.1,4.52]` that is disjoint from the classical Lagrange spectrum.
The same assertion holds for the classical Markov spectrum, as
`L ⊂ M`. This is a **bound on possible gap size**, not a proof that
these spectra contain the target. An arbitrarily thin gap is not
ruled out, nor does this change the connected interval proved inside
the target.

## Constructive proof

1. Divide `[4.1, 4.373473241262008]` into the 64 rational windows in
   `windows.tsv`, then subdivide each into 90,000 closed bins by moving
   in steps of the rounded-up rational mesh, shortening the final bin.
   Each bin has one exhibited two-sided ternary sequence consisting of
   a finite core and all 2s on either side.
2. For each core the independent `verify-net.py` encloses
   `[0; overline(2)] = sqrt(2)-1` using exact squaring, propagates
   directed dyadic bounds through the core, and computes the maximum
   over **every** digit 3. All other positions are at most `18/5`.
   The resulting interval lies strictly in the assigned bin, with no
   duplicate or missing bin. The certificate stores a finite core,
   not a rounded height or a claim that a chosen mark is maximal.
3. Every such maximum is in both spectra. It is the Perron supremum
   of the padded core. For L repeat the core periodically with
   longer and longer 2 separators. The periodic Markov maxima equal
   the periodic Lagrange values. At positions in the fixed core,
   these maxima converge by continuity of the finite-prefix
   approximations; all other positions have digit 2 and stay below
   `18/5`. L is closed, so the limit is in L.
4. For any interval avoiding L, its length in these windows is
   smaller than the sum of the widths of two adjacent bins, including
   a pair spanning a window boundary. At the far left use only the
   first bin width. From the last sampled point to the known interval
   `[g,4.52] ⊂ L∩M` use at most the final bin width plus
   `4.373473241262009 − 4.373473241262008`. The existing
   [strict rational bracket for g](../2026-12-08-r7-prefix19-exact-guard/README.md)
   supplies that inequality, and the existing connected chain
   in the [interval ledger](../../data/intervals.json) supplies
   the rest through 4.52. `join-receipts.py` verifies the finite
   window partition, checks that every bin was filled, and compares
   the resulting rational upper bound with `9.5e-8`.

## Reproduce and interpretation

```sh
bash replay.sh EMPTY_OUTPUT_DIR
```

The C++ finder (including its search caps and ordering) is not part of
the proof: its only output consumed by the checker is a list of digit
strings and bin indices. The checker uses 130-bit directed integer
arithmetic with exact rational comparisons and does not import the finder.
The separate `audit-net.cpp` replay begins from consecutive convergents
of the constant 2 tail and checks the same entire dataset with a 60-bit
dyadic enclosure and 128-bit integer comparisons.
The 64 TSV sources are reproducibly generated rather than stored in Git;
their hashes and the aggregate receipt pin the run. The reproduction uses
roughly 160–200 MB of working storage and does not fetch data or run CI.

The same approach yields a finer local statement: `10000` occupied
bins in `[4.373473231262008,4.373473241262008]`, all immediately
below the current left reach, give upper bound `1.979739e-12` on a
disjoint subinterval within that tested window. This local statement
can be reproduced independently with:

```sh
g++ -O3 -std=c++17 point-net.cpp -o net
./net 4.373473231262008 4.373473241262008 10000 16000000 28 > local.tsv
python3 -B verify-net.py local.tsv 4.373473231262008 4.373473241262008 10000
```

The width bound does not locate the left endpoint or exclude accumulation
of smaller gaps. No Lean result or new interval inclusion is asserted.
