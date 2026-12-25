# Hazel complete fixed-table replay — 24 December 2026

**Result:** the entire ordinary Hazel certificate for
$[4.311899782451,4.52]\subset L\cap M$ has now been checked.
The kernel theorem [hazel_span_of_parsed_cached_partition](../HazelAcceptanceSound.lean#L117)
combines successful parsing, pure cached row acceptance, exact row
partition, and the entrance span. The concrete replay supplies these
premises via execution of the verified Lean checker rather than kernel
reduction of every row. It does not certify the additional simultaneous
period-rank endpoint improvement.

All 181 batches passed the tight-zero path, with no fallback, rejection,
missing or duplicate row. Counts: 1,478,232 rows; 6,668,272 boxes;
49,770,391 useful donors; 4,073,252 leaves; 2,595,020 splits. Native
wall time: 1,927.407 seconds with five workers. The complete accepted ID
list was then checked against the same parsed table by both the Lean
interpreter and the native executable; native execution also verified the
combined span of 810 entrances. Proper-subset and duplicate partitions
were rejected. See [guard and geometry controls](../hazel-zero-controls/)
for all 33,210 noncentral guard cases, 810 entry bindings and negative
controls.

## Fixed inputs and trust boundary

- Checker source: `cb8f9449b9e6511d302bb102d05e32daf1af252c`.
- Numerical checkout: `3dc70f67542719cef9f9ceff07a284e932ac3c45`.
- Upstream: `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
- Lean 4.32.1: `f054605aea4b840552cca2e725580bffd1e1b704`.
- Mathlib: `520045ab14e26149ee970e2e617ca04b09bde5d6`.
- Exact input, source, executable and output hashes: [audit summary](audit-summary.json),
  [checker build](checker-build.sha256), [receipt index](receipt-index.json).
  The independently rebuilt 62 core sources and 58 oleans match byte for byte.
  Additional proof-only files do not change the executed checker.

The emitter is untrusted. The native executable uses the same Lean
definitions as the interpreter. Kernel proof soundness is separate from
the operational trust in the input reader, compiler, runtime and actual
acceptance logs. The compressed receipts contain the actual IDs, counts,
trace hashes and per-batch execution logs; the traces themselves can be
regenerated, not reconstructed from hashes. Run
`python3 audit-receipt-package.py` to independently audit the packaged
receipts and exact ID partition. Full reproduction requires re-emission
and re-execution of the checks.

## Reproduce

Follow [the pinned build and controls](../hazel-port-2026-12-24.md#reproduction),
using the exact checker source above and a fresh output directory.
Set LEAN_PATH as in the build script.

    bash replay-hazel.sh /pinned/numeric /pinned/mathlib /lean/bin/lean /pinned/upstream /fresh/build build
    python3 build-hazel-native.py /fresh/build /pinned/mathlib /lean/bin /fresh/native 5
    bash replay-hazel-zero-controls.sh /fresh/build /pinned/numeric /lean/bin/lean /fresh/controls /fresh/native/hazel-native
    python3 plan-hazel-batches.py /fresh/build/hazel-rows /fresh/build/hazel-chart /fresh/plan 8192
    python3 replay-hazel-bulk.py /fresh/build /fresh/plan /fresh/run --lean /lean/bin/lean --native-exe /fresh/native/hazel-native --emitter /fresh/controls/bernstein-tight-zero --original /fresh/controls/original-zero --workers 5 --seconds 3600
    python3 audit-hazel-bulk.py /fresh/build /fresh/plan /fresh/run /fresh/audit --native /fresh/native/hazel-native --emitter /fresh/controls/bernstein-tight-zero --original /fresh/controls/original-zero --lean /lean/bin/lean
    cd /fresh/build
    /fresh/native/hazel-native hazel-rows hazel-chart - /fresh/audit/accepted.ids 16 partition-only hazel-guard-manifest.txt

The older ranked endpoint has a separate [completed replay and soundness theorem](../rank-2026-12-25/README.md) as of 25 December.
