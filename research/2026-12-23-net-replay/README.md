# Fresh independent replay of December 22 and 23 nets

2026-12-23 JST. Verified the original #107 head
4f26219a002c6dff30acc382099c13e900a95e11 against the reconstructed
source tree and the #108 head 6a274a9b7063721e5b7325e2959d196704ac8204.
The complete #107 mathematical replay now passes in a fresh cloud
checkout.

- Finite guarded net fine replay: 15:04:48–15:28:51; exit 0,
  10 chain entries and all 78 complementary repairs and strict
  interior-gap witnesses.
- Extension: 15:28:51–15:33:37; exit 0, 16 entries and 28 fills.
- Kf extension: 15:33:37–15:41:04; exit 0, 13 entries and 234 repairs.
- CP30: 15:41:04–15:43:25; exit 0, both meshes.
- CP31/CP34: 61.338s wall; exact independent complements disjoint,
  CP34 1,036 complement windows.
- Narrow dependency extraction: 24m2.362s wall, 12m25.637s user CPU,
  28.958s sys CPU; 83,745,537 atoms, hash confirmed, prior fixed
  integer-verifier output reproduced with no diff. Bud control
  also reproduced. This certifies only the extracted closed table,
  not the noncentral guard below the known interval.
- Integrated checkout with current main: 64 tests pass, upstream
  3d149dc34f94e67fee0bd2a9a51642a9ba8fd537 clean; both figure
  regeneration checks pass. No interval registry or figure change.

For #108, the fourteen net entries' independent guards, complete
leaf checker, and exact complement replays passed at generation.
The separate 3,339 strict witness and exact event-sweep audit
also passed, and 3 representative entries (6,365,008 leaves) were
independently replayed again. See the fixed sources and receipts in
../2026-12-23-multi-root-net.

Absolute working paths in the captured logs have been redacted;
arithmetic results, timings and counts are unchanged. Reproduction
commands are those in the original directories' README files.

Consequently every point of [4.1,4.52] has distance at most 1e-8
from L3 intersection M3. This is a proximity theorem, not a
spectral interval or a proof of Berstein's conjecture.
