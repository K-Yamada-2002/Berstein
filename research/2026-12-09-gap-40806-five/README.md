# Five maximal gaps of both classical spectra near 4.0805–4.0806

Each open interval in this table is a connected component of
`R \ M` **and** of `R \ L`. The printed decimals are rounded for
display; **the endpoints are exact** via the arms in the second table.
All five gaps lie below 4.1. None changes the intervals established
inside Berstein's proposed range.

| Gap | Left endpoint (approx.) | Right endpoint (approx.) | Width (approx.) |
|---|---:|---:|---:|
| g491 | 4.080491870935330833 | 4.080492608209746672 | 7.373×10⁻⁷ |
| g501 | 4.080501026073483116 | 4.080501200512492723 | 1.744×10⁻⁷ |
| g538 | 4.080538041498893219 | 4.080538078220704658 | 3.672×10⁻⁸ |
| g623a | 4.080623060420231030 | 4.080623129482949796 | 6.906×10⁻⁸ |
| g623b | 4.080623164497901317 | 4.080623254493726870 | 9.000×10⁻⁸ |

For either endpoint, take `3 + [0; p, overline(q)] + [0; r, overline(s)]`.
Each pair `p(q) / r(s)` gives its two arms read **outward** from the marked 3.

| Gap | Exact left arms | Exact right arms |
|---|---|---|
| g491 | `12113(323111) / 2132132112(3313)` | `1211331(3313) / 2132121(3313)` |
| g501 | `12113311(3313) / 2132133(113231)` | `121133(113231) / 213213(323111)` |
| g538 | `1233111121(3313) / 2111133111(3313)` | `12331111212(1333) / 211113(311132)` |
| g623a | `1233121212(1333) / 211113321321(111323)` | `123312121(3313) / 211113321(3313)` |
| g623b | `12331212(1333) / 211113321321(111323)` | `12331212312(231113) / 211113(3331)` |

These are distinct from the [Erazo–Matheus–Moreira gap containing 4.080495](https://arxiv.org/abs/2611.27731), the [gap just above 4.080500](../2026-11-30-gap-4080500/README.md), and the [project's earlier gaps near 4.0805308 and 4.0806297](../2026-11-23-below-4p1-gaps/README.md). In particular the first new gap lies **left** of the 4.080495 gap; the last two are genuinely distinct because their four ordered endpoints are in both spectra. This is a project result, not a claim about priority in the literature.

## Proof

1. **All digits and all marked maxima.** For `m < 22/5`, digits are at most 4, so each continued-fraction tail is at least 1/5. A 4 would already force a value at least `22/5`; hence the alphabet is ternary. Ternary tails lie in `[5/19,19/24]` by strengthening `[1/4,4/5]` with the reciprocal maps. A digit 1 or 2 cannot have height above `18/5`. By translating to a sequence of heights tending to the supremum and using compactness and continuity, every Markov value in the query is realized at a central 3, with no larger rival anywhere.
2. **Rational cores.** Extend **every** retained centered window by one digit on each side. For each descendant, intersect the exact outward enclosure of its marked height with the query interval. Discard empty intersections, and discard a descendant if some other visible 3 has rigorous lower height greater than the upper end of the intersection. This preserves every possible realization. The complete lists are empty at depths **25, 25, 27, 26, 26**, for the closed rational cores between the collars stored in the certificate.
3. **Collars up to the actual endpoints.** At radius 24 retain all candidate prefixes. Each stored necessary ban has a marked lower height strictly above the collar ceiling, even with any ternary exterior. Thus every allowed realization avoids it. In that finite avoidance automaton, trim states without infinite continuations. The disjoint ordered one-digit cylinder hulls give the greedy alternating digit order for the smallest and largest continuation. The eventually periodic greedy continuation on each arm bounds that arm, whether or not the two extremal arms can coexist. On the left use their upper comparison, on the right the lower comparison. All surviving pairs lie on the proper side of the claimed endpoint: non-ties compare by disjoint exact enclosures, and the two reflected ties compare as identical infinite arm words. This bridges every point between the rational core and the two exact endpoints.
4. **Membership, hence maximality.** Each displayed arm pair has its strict maximum at the mark. Every noncentral site is checked by a finite-radius window, with all further sites represented by periodic phases. Safe phases for cutting each arm and continuing with 2s are also checked. Form one-sided continued fractions by concatenating longer and longer copies of the finite centered blocks, with longer and longer 2 separators, respecting those phases. The Perron heights at the marks tend to the endpoint; for any fixed sufficiently large radius, every window away from the marks is bounded by the checked noncentral, periodic, seam, or all-2 cases, with the remaining central approximation error tending to zero. Thus the endpoint is also a Lagrange value. This argument applies separately on both sides of every gap.

## Reproduce

Run from this directory:

```sh
sha256sum -c pins.sha256
python3 -B verify-new.py certificate.json
node audit-new.mjs certificate.json
```

Python uses outward decimal integer bounds for the exhaustive radius
trees and exact Fraction arithmetic for tails and guards. Independent
Node replay uses a 270-bit dyadic reciprocal implementation, its own
radius trees, suffix automaton, extremal continuations, and seam checks.
Both consume only the exact endpoint data and necessary forbidden-word
witnesses; they do not trust the C++ discovery search, stored counts, or
word-generation heuristics. A deliberately altered arm and a deliberately
unjustified extra ban were each rejected by the independent replay.
The spectral inputs are the Perron characterization and `L ⊂ M`, not a
Lean development. A positive count in an outer search is not membership.

The discovery pass changed from a handful of point probes to a directed
outward **mesh of whole windows**. `rival-mesh.cpp` splits the side with
the wider CF hull, discards rivals as in step 2, and deposits terminal
hulls in closed bins via a difference array. Pending work at a resource
limit is conservatively deposited, never interpreted as absent. A bin
with zero hulls is excluded; a bin with a positive count is unclassified.
The exact endpoint audits do not depend on this method. The finder used
the pre-run main `7c26e89fd3c04bce371b80e284f29a314ab532bb`, and the
original [November 30 collar proof and scripts](../2026-11-30-gap-4080500/README.md).
Neither the interval registry nor the pinned upstream was changed.
