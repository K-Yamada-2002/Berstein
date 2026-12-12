# Experiments and replay limits, 2026-12-13

Berstein base `845f38ba6f85520a898ef4a2fc9ac82207e848bc`
([draft #73](https://github.com/K-Yamada-2002/Berstein/pull/73)).
The upstream submodule remains at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All computations were bounded local runs. The [replay commands](README.md#reproduction)
regenerate the graphs and tables, verify the fixed entry menus and
check every accepted advance. They require no discovery files.

## Positive error

The [driver](verify.py) generates the same V1 graphs as in the
preceding work, with memory two, depth four, spine ten, 12 shape
iterations, 64 input atoms, pitch 509/500, half-width 155 and
balanced moves at 3/2. In a temporary copy of the moving-bands
finder only the hard-coded state count changes. Use two parts
per log bin, at most 175 proposals per geometry for discovery
and the unchanged fixed checker. In a temporary directory
the principal commands are

```sh
./find graph.dat cuts 60 levels
./check graph.dat cuts levels
./cover graph.dat levels 100000000000 "$low" "$high" "$last" <menu
```

Here `low` and `high` are the outward-rounded window endpoints
after subtracting 3 and multiplying by $2^{48}$. The driver constructs
`menu` from [entries.json](entries.json), checking every matrix,
suffix, parity, noncentral comparison and separator. The last level
is the first empty one, 49 for five bans and 52 for one. The actual
tables are in [the report](verification.json) by SHA-256. The
proposal search uses floating scores, so different hosts may propose
different witnesses. Exact inequalities alone accept an advance.

* Starting with the three-ban table of #73, a pass at absolute
  tolerance $10^{-11}$ covered 4.19761 to 4.2164 using `11/11`.
  With `11/12` also available the search stalled near 4.22702807.
  With only `131` banned the corresponding pass reached 4.22702851.
  A stop in this procedure is inconclusive.
* At a blocked frontier try pairs of stems with first digits
  consistent with the target, starting at two digits on either side.
  Use $F_w(J)$ to discard hull misses. Extend the wider arm by
  each digit in breadth-first order, discarding candidates whose
  direct dominance test is impossible even for the best remaining
  tails. Supply up to eight new admissible pairs, in reverse order
  of discovery, for last-in-first-out trials. Discard unused entries.
  The replay needs only the listed groups in their listed order.
* A depth-first attempt at total length 48 was interrupted.
  An earlier cap of 23 digits missed 4.235994007…, and a 28-digit
  run at tolerance $10^{-10}$ missed 4.23606128…. The final proposal
  pass used at most 55 total digits, 40,000 generated pairs as a
  stopping threshold and prefix denominators at most four million.
  The one-ban pass with the initial two entries tried 180 entries
  including supplements. Thirty were used. The search also revealed
  repeated strings of ones on both sides of $2+\sqrt5$.
* In the five-ban graph, 4.1 to 4.11 at $10^{-10}$ took 61,006
  advances. At $10^{-11}$ the windows 4.1 to 4.15 and 4.15 to
  4.19761 hit the old cap of 1.8 million bands. The three shorter
  windows in the report each finished below 3.2 million. The last
  reaches 4.217, so the three-ban graph is unnecessary for the
  final absolute bound. The replay permits 12,000 node visits per
  root trial, 58 steps of extension, denominators at most four
  million before another digit and a pool threshold of 1.3 million.
* In the initial projector the actual rational shape had to be
  strictly between the printed endpoints. These enclose a rational
  interval outwards. The final code requires a full dyadic unit
  inward on each side for the absolute projection, and more than
  a full unit for the scaled projection. Both replays were repeated
  with this stronger check. Only the latter versions support the
  claims. In a negative control, `check_entry("111312/112211","one")`
  rejected position −4 with margin $-8669/57876$. The adopted
  `1113113/112211` gives $1823/90948$ there.

## The moving exception and the 4.2 test

The displacement on the difficult repeated entries, divided by
successive powers of $(3-\sqrt5)/2$, suggested the range
$[0.10121,0.10127]$. The rational [classification](departures.py)
does not use this floating proposal for comparisons.
Enumerating the short starts gave the three pairs of examples.
Testing just the first template in [the scaled projector](scaled.py)
succeeded at $10^{-11}$, $10^{-12}$ and $10^{-13}$. A pilot at
$10^{-14}$ reached the 80,000-band cap and remains unresolved.
The first multi-box pilot also had an extra zero between input
groups, which the reader rejected. The final driver supplies one
entry and no extra delimiter in each box.

```sh
./scaled graph.dat levels 10000000000000 534444982529823 534461871028427 52 <boxes
./pointwise graph.dat cuts8 58 0 <matrices
./pointwise graph.dat cuts8 58 1 <matrices
```

These commands use separate graphs. The [scaled patch](scaled.patch)
applies to `cover.cpp` for the one-ban graph. The [pointwise patch](pointwise.patch)
applies to the original necessary sieve for the three-ban graph.
[The latter driver](pointwise.py) checks opposite shapes and
supplies the extension matrices and opposite-state indices. The
direct and reflected runs both completed with empty masks. This
is a finite exclusion for the [specified rules](pointwise.md).
As a portability check the bit reversal uses six unsigned swaps
and tests all 64 basis vectors. Its sweep logs matched the pilot
using the compiler's intrinsic. Neither computation verifies the
nonexistence of a spectral interval.

## Arithmetic and scope

The C++ programs use the V1 outward dyadic arithmetic with
$U=2^{48}$. A new denominator is at most 16 million, below $2^{24}$.
In the scaled projector $\beta,\gamma$ are positive and their sum
is below 3. Each effective bottom coefficient before dividing by
$U$ is below $3\cdot2^{24}U$. The extra products with a tail or
a shape stay below $6\cdot2^{24}U^2<2^{123}$. Rounded denominators
in units of 1/1024 are checked below $2^{36}$. Their squares times
the relevant ratio cuts below $16U$ fit signed 128 bits. Two
weighted endpoint sums are bounded by $4\cdot1024U$. The squared
error radicand uses at most 60 binary shifts from $U^2$. In the
pointwise test the extension coefficients are checked at most
30,000, so their multiples by $U$ fit signed 64 bits. All divisions
use outward rounding for enclosures.

**Next question.** Can one replace each exceptional entry by
a small family that returns to itself with a positive-width band
and zero tolerance? At $2+\sqrt5$ any proposed zero-error system
must accommodate the [forced positions](departures.md) at unbounded
depth. At $21/5$ the [one-band criterion](../2026-12-12-period12/near/returns.md#one-band-would-suffice)
still needs a uniform interval on a reachable box.
