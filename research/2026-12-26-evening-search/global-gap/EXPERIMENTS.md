# 22 JST recurrent and all-path gap experiments, 2026-12-26

Baseline main `248cac3abf3c38da8c025a7d2d8cf5f4bccd92ae`. Started
22:05:56 JST. No new global spectral gap or interval is asserted. These
are necessary-ban searches and exact maximum-point certificates, not
interval certificates. The bulk searches were deliberately interrupted
at 22:20:22 to avoid competing for the shared machine's memory; every
completed strike batch was atomically written. The large literal cap
replays run afterward, one at a time.

## Selected targets and comparisons

* 4.100000007351: a non-round threshold near the important 4.1
  neighborhood, not an assumption that it is a gap.
* 4.162731982117: a fresh threshold in the unresolved lower range.
* 4.2708151702061505: strictly inside the previously certified fixed
  112/123 entrance's local hole, just above its exact left endpoint
  $a=(2606644-1804\sqrt{10})/609003$. This is a structurally selected
  global L probe, **not** use of the local hole as a global exclusion.

The first two M searches used the initial compressed product
implementation (the M behavior of `compressed-basic.cpp`; the original
pre-SCC log did not print the extra `full_states` field). The batch
product reached its explicit 5M raw-state cap. The frozen checkpoint
sets `final410.bans` and `final416.bans` had 45,577 / 44,704 necessary
strikes. Their independent recurrent cap checks (radius 32) already
certify genuine L values lying respectively between 1.60172399e-12
and 1.60172660e-12 above the first target, and between 3.01025261e-11
and 3.01025288e-11 above the second. Thus these tests did not prove a gap.

The two stronger L-only continuations rebuild the literal trie each
batch, minimize deterministic states, and restrict peak computation to
all recurrent SCC edges (`compressed-filter.cpp`, no efficient seed
pass in this prior build). The 4.2708151702061505 probe begins from no
bans, uses the optimized exact seed checker and recurrent filter
(`compressed-opt.cpp`).

| target | final atomic strike set | last completed examined quotient vertices | last examined round |
|---|---:|---:|---:|
| 4.100000007351 | 130,545 | 1,687,438 | 11 after 45,577 seed strikes |
| 4.162731982117 | 141,944 | 1,785,680 | 12 after 44,704 seed strikes |
| 4.2708151702061505 | 60,534 | 636,323 | 68 from no seed |

Every last examined peak bracket was strictly above its target. The
last batch was saved even if graph reconstruction of the next round
was interrupted; the fresh independent cap check reconstructs the
entire final saved literal graph rather than trusting those discovery
counts. All observed quotient graphs in these runs had the same
recurrent-state count as the full viable count, but this fact alone is
not enough to infer equality of edge sets or caps. Earlier profile
snapshots (31,429 / 35,964 bans) explicitly checked equality of edge
counts as well.

## New point near the edge of the local entrance hole

The complete final independent L cap check at 4.2708151702061505
accepted every one of 60,534 strikes and rebuilt 1,059,098 raw
literal-prefix states, 977,216 recurrent viable states, 2,231,360
internal edges. The radius-36 cap bracket is

$$
\frac{153872332880805943}{36028797018963968}
\leq \theta_L \leq
\frac{4923914652185790179}{1152921504606846976}.
$$

The exact maximum $\theta_L$ belongs to $L$ by the all-SCC
joining theorem; hence also to $M$. Integer square-root bounds verify
that it is strictly between the already certified local left endpoint
$a$ and right endpoint $b_9$ in the 24 December local-entrance
record, at distance **less than 2.3e-10** to $a$ on its right (actual
bracket about 2.2028207e-10). This is **a global spectrum point
inside a local entrance-model hole very close to its left edge**,
not exclusion of any global spectrum point or an interval. No
adjacent global gap beginning at that precise endpoint can extend
past this new point; smaller gaps remain possible. The exact bound
and comparison code are in `local-hole-near-endpoint.json` and
`local-hole-audit.py`.

## Reproduce completed exact cap audits

The literal graph/cap logic is entirely in `independent_caps.cpp`.
It does not import discovery code. From this folder, which contains
the atomic strike checkpoints:

```sh
g++ -O3 -std=c++17 independent_caps.cpp -lgmpxx -lgmp -o capcheck
./capcheck 4.100000007351 final410.bans L 32
./capcheck 4.162731982117 final416.bans L 32
./capcheck 4.2708151702061505 probe427L.bans L 36
python3 -BS local-hole-audit.py final427-L.json
./capcheck 4.100000007351 next410L.bans L 40
./capcheck 4.162731982117 next416L.bans L 40
```

These commands can require substantial working memory for millions of
literal-prefix states; run sequentially, with sufficient available
memory. The discovery restart commands are, for example:

```sh
g++ -O3 -std=c++17 compressed-opt.cpp -lgmpxx -lgmp -o find
cp next410L.bans another410L.bans
./find 4.100000007351 30 30 another410L.bans rebuild L
```

A continuation that reaches its graph or depth limit only remains
unresolved. Do not edit the existing exact checkpoint in place
when testing a different approximation method.

## Compact periodic witness independent of the avoidance graph

After the large cap audits, close a finite extremizing centered path
inside its SCC by a shortest return path. The extracted 79-digit
period for the 427 target has its true periodic maximum
4.27081517042643245661960354560226819634893… in L∩M, strictly inside
the local hole and less than 2.3e-10 above its left endpoint.
Two independent exact verifiers check all cyclic positions:
radius-50 rational exterior enclosures and quadratic periodic
Möbius fixed points. Thus the new local-hole proximity point is a
tiny standalone certificate requiring neither the necessary-ban
graph nor any of the 60,534 strike records. See
`period427.json`, `period427-audit.json`,
`period427-matrix.json`, `periodic-audit.py`,
and `periodic-matrix-audit.py`.

## Final independent audits and compact point extraction

The sequential final literal cap audits all completed by 22:27:59 JST,
validating every final strike word and all recurrent edge bounds:

| target | radius | final bans | raw prefix states | recurrent viable states | internal edges | exact cap offset above target (bracket, approximate) |
|---|---:|---:|---:|---:|---:|---|
| 4.100000007351 | 40 | 130,545 | 3,154,325 | 2,885,338 | 6,577,118 | 9.18328218e-14 to 9.18354239e-14 |
| 4.162731982117 | 40 | 141,944 | 3,094,628 | 2,856,910 | 6,519,686 | 1.79533019e-12 to 1.79533280e-12 |
| 4.2708151702061505 | 36 | 60,534 | 1,059,098 | 977,216 | 2,231,360 | 2.20282022e-10 to 2.20282025e-10 |

All three results are **strictly above** their thresholds. They
certify genuine Lagrange points in the displayed exact cap brackets;
there is no new gap. The exact rational receipts (not these rounded
decimals) are `final410-L.json`, `final416-L.json` and
`final427-L.json`. The corresponding measured sequential audit times
were 199.724 s, 152.151 s and 84.637 s, respectively.

The further targeted periodic extraction (no additional strike or
state search) yields periods of lengths 78, 79 and 79. Both independent
all-position checks accept each period; their exact quadratic
brackets lie inside their exact radius-50 brackets. The periodic
points near 4.100000007351 and 4.162731982117 are within,
respectively, $9.184\times10^{-14}$ and $1.796\times10^{-12}$
to the right of those thresholds. All three point proofs are now
compact and standalone in `periodic-publish/`. These periodic
maxima are distinct from (slightly below) the exact recurrent graph
maxima, not assertions of equality with them. Extraction and
independent verification completed around 22:29:37 JST.
