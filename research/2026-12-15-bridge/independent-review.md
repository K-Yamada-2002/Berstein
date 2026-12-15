# Independent review, 2026-12-15

Checked the pinned #87, #88 and #89 proof code on Python 3.12.16 and
Debian GCC 14.2. Upstream 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537
was clean and unchanged.

* #87: the guard, cut classification, 96 maxima, and ledger replayed.
  The previously verified #86 graph and 158,445,613-row closure were
  reused, with the exact receipt hash, mask hash and root bit checked.
  The three witnesses numbered 2–4 already leave precisely the same
  96 candidates, with no common 17-digit factor.
* #88: regenerated both tables in 220.270 s wall / 216.398 s user.
  The exact finite checker accepted 5,225,263 and 10,453,856 rows with
  zero failures. All five projected windows covered the same outward
  goals. A few lower advances use different valid bands. The
  [local receipt](../2026-12-15-wide-step/verification-gcc14.json)
  preserves the new hashes and counts. The separate ridge receipt
  reproduced byte for byte.
* #89: corner/guard receipt reproduced byte for byte. The density
  replay independently regenerated the upper table and all projections
  (135.208 s wall / 131.413 s user for the diagnostic regeneration).
  Only the table hash and split count differed from the original
  receipt. A cross-check formerly required equal split diagnostics
  from #88's receipt. The portable driver now requires the invariant
  input and zero failures on the actual entire table; it does not
  relax a projection or guard. The full local receipt is
  [density-gcc14.json](density-gcc14.json).

No new connected interval follows from #88 or #89, and no actual
spectral gap is proved by their finite distance bounds.

## Separate frontier diagnostics (not certificates)

For the 17-ban ridge with the literal entry `12211 / 11132`, dyadic
outward cylinder sums were tested independently. A uniform extra depth
9 covered [4.343461952988399153, 4.34357] from the outside using
15,377,334 contributing pairs. The depth-10 wide sweep ran out of
memory. Narrowing to a window of width 10⁻⁸ at the lower guard and
tightening each hull by the live automaton's greedy extremal tails
left no visible hole through depth 12 (1,876,378 contributing pairs).
These are outer covers, not spectral inclusion.

A literal one-digit Hall split has the same pinch in the ridge and
the proven #86 grammar. The live suffix `311131` admits exactly
digits 2 and 1. For every fractional-linear prefix shape in [0, 1],
the smaller-child bridge/gap ratio at this split is below 0.074.
This is certified by bracketing the three greedy endpoint tails by
34 digits, and bounding the bridge/gap ratio
`(b-a)(1+rc)/((c-b)(1+ra))` for `a<b<c` and shape `r`. Thus a
uniform "every literal split has both bridges longer than its gap"
test fails even as a control on the already successful language.
In the ridge the first such suffix surviving per-arm outer screening
for targets through 4.34357 arises at depth 7: `122111311131` on
the left, `111321311131` and `111322311131` on the right.
This diagnoses the universal split rule, not a gap or the failure
of a localized adaptive Hall proof.
