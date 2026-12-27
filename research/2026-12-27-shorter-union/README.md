# A 26-word enlargement of the length-eleven Hazel union

2026-12-27 JST. **Exact background cap and physical entries, conditional
on a closed table. No new interval is claimed.**

Start with the four languages A, B and their reversals used in the
[44-ban length-eleven envelope](../2026-12-26-hazel-union-r11/README.md).
Take the length-ten envelope of their actual live words. It has 24
minimal bans and its background maximum is still at least 4.31189978.
Of the 15 reversal groups of length-eleven bans in the larger R11 list,
the single pair
`32112131123, 32113121123`
is sufficient to reduce the cap to the same dyadically rounded value
as the full 44-ban envelope. The other 14 individual groups fail to
reduce the background maximum below 4.3118: the independent lower
witnesses give actual legal periodic words with a central height above
4.3118, not just an insufficient upper estimate.

The R26 language strictly contains R11. A legal periodic example
`111111111121123132112222222222` includes the previously forbidden
word `21123132112`. A distinct literal de Bruijn replay has 49,118
viable states, 143,228 edges and 47,519 digit-3 edges, giving exactly the
same checked rational upper bound
$$1303121611172689818277341/302231454903657293676544
<4.311667731.$$
All states have a path to and from the all-2 hub. The width chart
shrinks from 81 to 67 states (51 ordinary and 16 next-digit menus).
The independent physical-root audit checks 49,303 literal/chart pairs,
all 67 chart states, and 64 actual guarded atoms.

In particular row 25374, atom 24, with literal arms
`112212 / 12111211` gives the conditional band

[4.3118014717929575536570213540295,
 4.3118033220207562515908394267516],

which straddles the currently proved lower reach B*.
The preceding atom 23 lies immediately below. These are **geometric
and height bindings only**, not closed recursive covers.

## Replay

From this directory, standard-library Python only:

    sh replay.sh

The independent checks construct live literal-word languages, compute
dyadic cap enclosures and actual legal periodic lower witnesses, and
recompute the physical bindings and all-2 guards. The compact search
selects the pair of longer words; the independent audit does not trust
its cap or its ranking. Coverage search is recorded separately.

## Further enlargement

The [R13 follow-up](r13/README.md) removes another thirteen redundant
bans, leaving the original eleven Hazel bans plus just the two length-11
words above, and shrinks the width chart to 49 states. The independent
literal cap is again unchanged. Both results are conditional backgrounds;
neither establishes a closed certificate.
