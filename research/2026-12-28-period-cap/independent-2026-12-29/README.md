# Independent review: ten-rule contextual cover

Source: owner PR #152 pinned at e239700d2ec1c969a2eeb56bb4d05e23f3f6b215.
The ten-rule certificate directly proves the span to 4.312; it overlaps
the independently verified R13 span, so no intermediate interval
extension is required. The included shorter, ninth, fork and marked
directories are source dependencies, not independent verification of
every additional theorem in those directories. In particular, the
marked-center closure below the noncentral cap does not imply
classical spectral interval inclusion there.

## Noncentral bound and padding

The independent guard tracks the set of all matching proper prefixes
of 29 literal rooted forbidden words, rather than a longest suffix
or the proof's history state. It constructs a graph with 176 states,
436 edges and 139 noncentral digit-3 candidates, including the
reversed paths through the actual fixed central stems. It exhausts
each live path's extremal continued fraction by alternating digit
order with subset-state transitions; rational outward enclosures
separate every other candidate from the unique exact maximum.
The maximizing pair is evaluated with integer Möbius matrices
and exact arithmetic in Q(sqrt(10)). Every reachable state can be
padded to an infinite all-2 continuation within two digits. The
independent graph is compared to both the full history rule machine
and the shorter state-referenced rule machine: each finite rooted
language product has 178 pairs and 442 legal transitions.
The fixed other digit-3 stem is below 4.134125; digits 1 and 2 cannot
exceed 4. The resulting exact cap is

  E10 = 143262936208814566537/33227501695236687813
        - (27172576672276/166137508476183439065) sqrt(10).

The inward decimal 4.311576607154473969 is strictly above E10.
The independent six- and eight-rule guards also pass, exhibiting
both tied maxima before the two additional contextual exclusions.
A further two long periodic-tail restrictions reduce the bound
by only about 5.82e-15. Dropping either new contextual exclusion
or either of the two final restrictions causes the exact cap test
to reject. These are guard tests, not an independent reimplementation
of the closed-cover checker.

## Replay scope

The full checker uses the already independently verified 19-layer
rank archive. Its four required hashes agree exactly with the pins
in verification.json. The initial mark generator and separate
reverse-coordinate audit are rerun; the 97-condition forward
history comparison and the fractional-cut arithmetic are replayed.
The extra rule cores are longer than a hand; a newly activated
core inside a hand cannot be completed within it. The weak rank
condition and selective landing checks promote every active
obligation simultaneously. The proof's generic-root and compactness
argument then gives an actual infinite pair for every value in the
closed band. The independent noncentral guard and padding argument
give both L and M, including the inward rounded lower bound.

The 965-entry auxiliary marked-height receipt was also freshly
replayed byte-for-byte; this does not turn the lower part into
spectral interior.

From the repository root:

```sh
d=research/2026-12-28-period-cap
a="$d/independent-2026-12-29"
python3 -BS "$a/guard_independent.py" . | diff -u "$a/guard_independent.json" -
python3 -BS "$a/guard_six.py" . | diff -u "$a/guard-six.json" -
python3 -BS "$a/guard_eight.py" . | diff -u "$a/guard-eight.json" -
python3 -BS "$d/period.py" --cached-ranks "$CACHE" | diff -u "$d/verification.json" -
python3 -BS "$d/period.py" --cross --cached-ranks "$CACHE" | diff -u "$d/verification.json" -
python3 -BS "$d/entries.py" --cached-ranks "$CACHE" | diff -u "$d/entrances.json" -
```

Not Lean formalized. The bound is not the true left endpoint.

## Fresh verification results

Ordinary full replay completed with exit status 0 in 67m14.068s
elapsed (67m6.872s user, 6.506s system), and the resulting receipt
was byte-identical to the source (SHA-256
3c6e5fcde8185d700af26ed0e9c88bc0d1965da3cbc10b045cf44c2acba82d0c).
All 923,910 marks/deletions and 4,486 conditional arrivals were checked;
843,018,781 boxes, and remaining regions
9875 → 6541 → 6010 → 4876 → 1450 → 962 → 0.
The independent marked-entrance replay took 40.052s elapsed and
returned SHA-256
225b5d9ec45027c3c788bf96935085673756fbe22643aa0073a687196f8411a6.

The full cross-arithmetic replay also returned exit status 0 and the
identical JSON digest, with the same pending-region sequence.
Timing: real 74m4.560s; user 73m56.440s; sys 0m6.565s.
Both full runs share the closed-cover implementation but the cross
mode independently checks the fractional-cut and interpolation arithmetic.
