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
