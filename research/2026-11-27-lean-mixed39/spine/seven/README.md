# Seven-palindrome band above the mixed floor

`chart_sound` is the Lean kernel theorem conditional on an accepted
certificate for `[4.44537, 4.46467619] ⊆ M₃ ∩ L`; L uses the classical
definition. `mixed_and_seven_sound` joins it to #39/#42 under both
certificate acceptance assumptions. This does not certify the whole
successor table or the interval through 4.52.

The bans are 313 and 1213121. All 44 physical entrances use eight shared
directional guard profiles with radius 10. A radius-8 attempt did not
certify the tight entrance with the same profiles and cap. The
suffix-sensitive legality proof and the equal-arm derivative branch
re-use the earlier growing-splice and physical-chart infrastructure.
The generated source here is the source that was actually checked;
the proposal scripts are not trusted.

First build the [mixed overlay](../r39/README.md). Then run
`verify-seven-lean.sh BUILD_DIR [DATA_DIR]` with the named dependencies
set; the optional data directory is hash-checked before running the
actual entry checker. The source data are from
`research/2026-11-27-seven-floor` at main
`fec2b8188cc7519ef13bb2f0608110b20151586f`.
The atlas is prepared by the same assemble-labels, shape-tags and
emit-sem-data steps as the earlier overlays. Use the frozen adopted
mask without recomputing the fixed point.

The actual Lean checker accepted all 26 ratio caches, the 326-label
atlas, all 44 physical entrances, and the 7,087 adopted rows of
geometry 110 as a pilot. Word, tag and root mutations were rejected.
See `actual-entry.log` and `root-geometry.export`. The rest of the
4,670,534-row successor table is **not replayed here**.
