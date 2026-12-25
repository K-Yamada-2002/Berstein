# Short Hazel bans and low background caps

2026-12-25 JST. Independently checked conditional height bounds and
entry geometry, not new intervals. Follow-up to the exact quadratic
guard in [PR #136](../2026-12-25-unranked-four-guard/README.md). Unlike
the four state-aware path exclusions, these are ordinary digit-word bans,
with no rank bookkeeping even in the alphabet.

Add to Hazel's original eleven bans:

| extra bans | exact noncentral cap for entry 111111 / 1231 | approximate |
|---|---|---:|
| 3211 | $6313/1118 - 2\sqrt{10}/13 - 5\sqrt{213}/86$ | 4.31166768666799747949… |
| 21123, 31123 | same | 4.31166768666799747949… |
| 3211, 21123, 31123 | $(2201+65\sqrt{213})/731$ | 4.30867820623285577678… |

These are the exact maxima of the appropriate finite directed ordinary
tail graphs with the fixed central entry, not assertions that the
background values are spectral endpoints. In the original 34-state
ordinary chart the first language just removes digit 1 from state 20
(the only predecessor edge of state 20 is 17 --1--> 20), and the second
just removes digit 3 from state 15. State-aware synchronization reveals
the new bans as the corresponding ordinary forbidden suffixes. The
checker regenerates each digit-language chart and verifies the **full
transition equivalence** on all 34 reachable pairs of old and new
ordinary states starting at the actual root words. It does not assume
a projection merely because a new state has the same representative.

The exact extrema follow from all viable 3-edges, alternating
lexicographic extremal outward/inward paths, and rational continuant
enclosures. The first two caps have tails with prefixes 12112 and 1123,
respectively periods 213112 and 1323; the third uses prefix 1122,
period 131122, and prefix 12112, period 213112 (or the reversed pair).
The checker identifies all possible maximizers by exact rational
enclosure, verifies their equality in the field
Q(sqrt(10),sqrt(213)), and bounds the fixed entry's additional 3
separately. There is a legal word of length at most four from every
ordinary state to the all-2 loop. This supplies arbitrarily late
padding cuts for any actually realized arms: the old orientation and
80-digit agreement construction is available without a monitored-run
rank argument.

## Concrete target bands for a future closed table

In the regenerated 42-state charts (ordinary 34 + next-digit
restrictions), using the original 419 width bins and 208 height atoms,
the following are exact *conditional* bands. They require the full
closed-cover verification; the checker presently verifies only root
shape, bin, guaranteed band and noncentral height.

| added bans | root arms | row / atom run | conditional band (rounded inward) |
|---|---|---|---|
| 3211 | 111111 / 1231 | 60729 / [76,84] | [4.311671689837947, 4.311796311401348] |
| 21123,31123 | 111111 / 1231 | 26371 / [76,84] | same |
| all three | 111111 / 1231 | 24695 / [0,84] | [4.310487784985626, 4.311796311401348] |
| all three | 112221 / 1211112 | 119833 / [51,52] | [4.308880827041766, 4.308882393436713] |
| all three | 112122 / 1212111 | 494419 / [103,104] | [4.309462022534642, 4.309463681954672] |
| all three | 11212 / 12121 | 214919 / [84,85] | [4.309680353638190, 4.309690919746998] |

The three latter roots contain only digits 1 and 2, so the inner
fixed root block has no other 3. Their direct 34-state graph guards
are independently computed, rather than transferred from the old
entry. The first two lower roots have width ratio in bin -1, a useful
alternative to repeatedly extending from the same root. All bands lie
below the proposed #127 endpoint, and their lower endpoints exceed
the relevant verified cap plus the splice error 2*2^-79. Thus
**entry geometry and the noncentral cap are not the obstacle for these
specific short-ban tests**. The closed table is the remaining major
obligation. Until it is verified, none of these bands is included in
the interval ledger. Do not infer a gap from a failed discovery.

## Reproduction

    python3 -BS research/2026-12-25-short-hazel-guards/check.py | diff -u research/2026-12-25-short-hazel-guards/check.json -

Python 3.10+, standard library and existing checked-in chart generator.
No rank file or proof table is required, and no float computation enters
the verified height or geometry result.
