# 2026-12-27 afternoon structural search (unclosed)

Evidence and sources for the continuing structural-closure draft. These are
exploratory results, **not** an interval extension, nor global spectral gaps.
The verified ledger and figure are untouched. In particular the new candidate
rank-free guard is not a certificate of inclusion on its own.

Use the verified main at `dbf9314fea862b1a4e91f3987b9f0fe8dc0c4102` for
the old numerical tools and input definitions; the present draft branched
before those merged results. The relevant verified changes are #148 (density
one and pressure estimates), #149 (short-language cap and active-run
obstruction), and #150 (all 11,508 rational fibers through denominator 300).

## Results and interpretation

- `rank10/`: state-aware length-10 candidate, exact relaxed cap
  4.311744152619379..., below the current left threshold by about 5.74e-5.
  The flag generation has 416,633 ordered flags; the partial local replay
  explicitly records the checked range and refused flags. A full inverse
  pass followed by all local/rank closure obligations is required. The
  five forbidden active suffixes must not be mistaken for an ordinary
  shift of finite type without the landing conditions.
- `hexagon-method/`: clipped fixed-child-ratio projection motivated by
  Lu--Tang's construction, exact monotonicity/corner controls, no improvement
  under matched tests in our geometry. Direct paired moves similarly did not
  improve that fixed control. This does not refute their theorem.
- `r11-bridge/`: exact physical bridge near B*; frozen W80 support and
  donor rewiring; fine D2048 representation of the same root. No closed core.
- `gap-scan/`: exact periodic common witnesses enter holes in the local
  short-language constructions. Neither those holes nor the chart-specific
  fixed-candidate noncoverage is a gap in the full spectrum.
- `r11-deep-screen/`: exact support-aware outward screen of 621,946
  outstanding atoms removed 12,648 (all independently rationally replayed);
  removed blocks touching them, recovered many other obligations without
  adding new demands outside the designated set, and garbage-collected to the
  physical root. A second fixed-demand neutral pass audited 6,381 of 6,383
  captures (two refused, excluded from the graft), gaining 43,169 atoms
  with no new demand. The retained root has 363,470 missing atoms, down
  from 406,639 after root collection; core remains empty.
- `short-chart-tests/`: shorter R13 language from verified #149, physical
  root rebindings and exact local replay. R13 W160 bridge uses 9,045
  accepted local blocks, 132,713 proved atoms and 222,181 missing. At the
  same physical root W80 single 1,048 blocks / 16,665 proved / 28,637
  missing, dual 1,976 / 28,469 / 42,112. All captures independently
  replayed, all cores empty. Smaller language descriptions do not by
  themselves guarantee a cheaper closed certificate.

Exact local positive results are conditional dependencies. Negative
screens are limited to the given chart, fixed donor support, and finite
move repertoire. Do not transfer either to a theorem without the appropriate
closure, noncentral bounds, and exact infinite construction. Large binary
working state is omitted from the public draft; checksums bind the sources,
receipts and original inputs, and the restart state is retained separately.

## Additional structural screens

- `r26-return/`: the exact W80 donor support (88 blocks, 790 proved
  atoms, 855 missing) cannot supply direct returns covering those 855
  uniform atoms through depth 8, even with every permissible ratio
  bin, both swap orders, and all menus. Independent Fraction replay
  verified 855/855. Dominant pair depth 10 excluded 743/743 (32/32
  independent exact sample). Finer G2/G4 shape incidence rebindings
  reduce donor edges but do not close the core. A direct rational width
  formula avoids subtraction/cancellation at depth 12; 77/77 necessary
  screen exclusions in one row (32/32 sampled independent exact replays),
  not a global impossibility.
- `r13-auxiliary/`: transport the old auxiliary chart geometry under an
  explicit graph map, retain a ghost digit only in the geometric hull,
  and independently check real allowed moves. The original large
  candidate is not valid as-is. Exact risk scan/trim removed 715,476
  atoms, about 0.15% of 475,865,544; the root remains, but 8 actual
  root-demand atoms still intersect the removals after 103,804 exact local
  captures. The full table must be checked after any trims, not merely
  inherited. Initial exact assembly, guard controls and independent
  mutation negative control are included. No interval extension.
