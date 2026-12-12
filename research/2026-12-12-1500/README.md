# 12 December, 15 JST: repair ratio-band holes and compare short grammars

The replay and search receipts below are separate from the frozen proof
artifact. Do not use a positive physical entry, a graph cycle, or an open
finder scope as an interval theorem.

## Why the predecessor chart needed a different seed

- The 25-digit predecessor chart repeats the exact saved 365,000-check
  state. The first failure matches the unchanged independent checker on
  the full projected mask: (geometry 8543, ratio bin −58, atom type 6).
  The same checker accepts it under the full Boolean mask. It also
  accepts using only four dependencies obtained by a one-step finder
  run. Both types 7 and 8 in ratio bin −82 at geometry 8555 were absent
  from the projected bitmap; their neighbors in the same type survived.
  Adding only these two enables the parent, but the type-8 child still
  fails independently on that altered seed.
- Fill only one- and two-bin holes bounded by adopted rows of the
  **same** type. This adds 345,370 discovery rows to the old projection.
  All previously checked dependencies at the zero-loss checkpoint are
  retained. The independent checker accepts both the initial parent
  and the problematic type-8 child on this expanded seed. The finder
  then deletes unsupported rows and ends with a closed root-reachable
  family. Recovery from the completed checkpoint is separate from
  mathematical verification; neither the filled rows nor the stored
  finder witness lists are treated as certificates.
- The one-digit-shorter predecessor `132312121213111312121212` has a
  separately audited cap just under 4.373473150619 and an exact
  physical entrance from that rational. Projecting directly from B18
  or via the 25-digit grammar gives identical raw bytes. Of 6,846,308
  projected rows, 129,492 have a changed support signature. Stock
  replay rejected 11,045 of those, in 4,131 cells. Removing them
  preserves the physical entrance but causes more changed support
  signatures. The independent second subtraction pass was interrupted
  by shared memory pressure; no round-2 closure is asserted. The
  unpruned scoped chart reached 300,000 checks with no losses and
  330,692 unset reachable rows. Those facts are compatible because
  the scope has not inspected all rows.

## A fixed small window near 4.2

Use [4.202495,4.202505] throughout. An exact overlap graph check
filters out some locally plausible peaks before building an atlas.
For the looser universal-continuant screen and its proof see earlier
notes; here use the invariant terminal enclosure [5/19,4/5].
Shortest selected cycles are only sanity checks; all phases were
evaluated by integer continuants and none equals its target.

Two older reversible short grammars give different failure styles:
unrefined `13/23` has an exact central attachment but fails the
noncentral guard; among the 18 one-digit refinements seven pass the
guard. Five of the seven are independently out of physical range in
that window, and `133/232` attains it in each grammar. This is not
successor closure. In the `{131,323}` matched coarse/fine comparison
the new ratio grid does not remove the first geometrical obstruction.

The 723-grammar search tested short reversible word orbits, then
rechecked the best relaxing grammars with exact fractions and a
separate directed guard. `{131,2313,3132}` admits every word of
`{131,313}` plus genuinely new ones (e.g. repeating 133), with the
same exact bulk maximum 4.1760563174820819… and 1.298 times as many
legal length-48 words. Correspondingly `{131,1323,3231}` relaxes
`{131,323}` (e.g. repeating 32), with the same exact bulk maximum
4.1975812422830305… and 2.518 times as many length-48 words. The
winning tails are identical after aligning the initial digits and
period phases. This is a language-size statistic, not dimension.

Both new grammars give three independent physical/guarded entrances
to the window. The first failed row in each fails again under the
unchanged independent checker using all children and a balance-2
menu instead of 3/2. The diagnostic fixed-ratio samples led to two
exact obstructions: there are actual legal deeper prefix pairs in
those two rows whose parent bands contain a subinterval missed by
every allowed continuation. The subintervals are near 4.20278987014
and 4.20233047739 within the specified prefix pair only, **not**
classical gaps or gaps in the working 4.2025 window. They explain why
asking for more successor moves cannot make those particular uniform
rows valid. A successful certificate could route around them.

## Reproduce

Use the December 11 pinned search working tree and verify its hashes.
Rebuild the predecessor caps and charts with the same `prepare-chart.sh`
command. The shorter case is `rare-shorter-predecessor 4.373473150619
132312121213111312121212`. The exploration scripts here are to be
placed alongside those December 11 sources and the pinned
`replay/research` tree, not run with the paper's working directory.

For the ratio augmentation use `python3 ratio-hole-seed.py
charts/rare-predecessor` with original `resume22-in.zst` set to the
verified 365,000-check checkpoint. The independent early probe uses
`probe-one.py` with the indicated parent and child masks; it is not
a full verification. The generated state must be checked again after
compression or extraction, using the exact input manifest.

For independent coverage geometry diagnostics start with
`test-fresh42.sh F2313 131,2313,3132 11/11 113/111 133/232` and
`test-fresh42.sh F1323 131,1323,3231 11/11 113/111 133/232`. Use
`python3 exact-short42-bulk.py BANS` for the all-position bulk cap,
`node return-prefilter.js` for the finite graph controls, and
`python3 physical-normalized-hole.py` for the two explicitly
conditional obstructions. These are not substitutions for the
marked guard or an independently closed bitmap.
