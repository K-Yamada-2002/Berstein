# November 30 numerical slot: two guarded roots and short languages

Discovery record. No new interval or true gap claimed. Proposed targets:
- Outward 111332/121321 on [4.37338, 4.373543].
- Outward 111321/121331 on [4.373540, 4.3736768].

The six- and four-spelling presentations define the same tail language; each of 311131213 and 312131113 contains 31113. Distinct suffix tracking yields 42 and 30 states (1764 and 900 ordered geometries), with strict shape narrowing for 24 of the 42 refined states and identical tail extrema. Exact input, guard and pad replays pass. When rechecking the six-spelling presentation, the independent semantics audit drops the illegal proper prefixes containing shorter bans. It does not drop legal continuations. Both concrete root ranges fit the preliminary masks, not an independently closed family.

### A width limitation rather than a missing raw value

For the four-spelling D5 control on the fixed initial inner bitmap, g382/k−61/t4 fails exact one-step after dropping g472/k69/t15, which also fails exact one-step. Depth 4→5 alone, halving ratio bins, and the matched 4×4 shape partitions do not rescue the required parts. Midpoint atom refinement accepts each lower half, not the upper half; 4.373540 itself lands above the midpoint of t4. Keeping exactly the old inner mask but offering new ratio bins, both exact rows recover. Keeping those outside rows zero still fails. Symmetric width 148 is the first passing width in this control, and right-only extension to +148 is also sufficient for both. This is one-step coverage conditional on new child support, not outer-row closure.

The 255328×259392 mixed chart at 4.1 is a separate test. At width 140 it exhausts the tested global family; a two-graft root bind with zero immediate failures still loses g81/k−11/t16 deeper. The exact failure on its repaired child bitmap disappears in the width-190 control with active new outer bins, but not with those bins zero. Do not interpret this as an interval or a spectrum gap.

### Reconstruction

Use later inventory and telemetry for finalized masks. Shared generator, balanced moves and independent closure audit: #44, commit 77c1b1c93f2b108e6c8313b3725375c72d24fec3 under `research/2026-11-29-evening-palindrome`. Older binder and trace checker: `research/2026-11-28-evening-lower-charts/src`. Mixed builder, exact demand memoization and ratio/atom control templates: `research/2026-11-29-evening-adaptive/src` at 30fc63d6c22eb7f86d8e5f67aea0e622eb9b3918. Fixed upstream is 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537, read-only. All tests use local arithmetic, no paid compute. Main, existing diagram and theorem registry unchanged.
