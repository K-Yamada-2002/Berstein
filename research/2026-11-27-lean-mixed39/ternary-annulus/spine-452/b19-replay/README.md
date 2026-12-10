# B19 Lean replay: left extension and sharp guard

This private #40 checkpoint uses the original B19 graph with 130 side
states, 281 ratio bins, 32 bands, and 10,360,706 selected rows. The
graph, metadata, and adoption mask come from the pinned numerical
release (main 083669d57547acfb40c0aeb1a02b257acd90ace1, #57 and #58).
No interval registry, numerical-release source, or upstream changes.

## Proof boundary

* On Lean 4.32.1, the existing B19 separator and unrestricted-tail
  lemmas give the rational band. B19LeftJoin uses the actual chart at
  geometry 8489 / exponent -3, with adopted types 14 and 15.
  The atlas, ratio caches and root are accepted by running Lean on
  the pinned artifacts; removing row 76,337,486 is rejected.
* The exact variant reuses that same graph, atlas and mask, with the
  physical entry checked down to 4.37347324. It proves that the two
  exceptional eventually periodic labels sum (with the central 3) to
  the radical in #58. Far-window certificates and both periodic greedy
  decisions, the first-disagreement comparison, and the splice logic
  are checked by the kernel. The 64 pointed finite decisions are run
  in Lean, not fully reduced in the kernel. B19GuardInputs proves that
  accepting those finite inputs suffices. Omitting or truncating a
  required pointed tree is rejected, as is dropping the exceptional
  branch from the far-window check.
* The exception is directional. On the inward ray the exact periodic
  label lacks a fixed motif on the approach to the mark (23121 from
  the right, 33 from the left). Thus the first unequal digit occurs
  before crossing the mark; only that finite pre-mark window is
  judged with the single-arm ban. No assumption is made about the
  continuation across the central 3. The outward ray stays in one
  arm. The new theorem uses the constructive classical-L splice,
  not a theorem about the dimension of M minus L.
* The successor checker runs on the original mask, with C++ merely
  proposing witnesses. Its memoization equivalence is proved in Lean.
  Realization, all-position dominance, the splice and joining the
  already verified span are formal implications. Passing the finite
  checks is separate from the theorem and is not a proof term that
  reduces 10,360,706 rows in the kernel. The full-replay count and
  provenance are recorded separately once the replay finishes.

## Reproduce

1. Prepare a separate checkout of the numerical release at the pinned
   SHA above. From this checkpoint call:

       bash prepare-input.sh /path/to/numerical/checkout /fresh/data

   The archived release's local mode reconstructs the bytes; the Python
   processes here only propose semantic labels and layout. The file
   atlas.sha256 pins the atlas that the Lean parser actually accepts.
2. Use the compatible #40 proof overlay described in the adjacent
   [rational pilot](../b19-pilot/README.md) and [spine](../README.md).
   With the Lean 4.32.1 overlay in LEAN_PATH and the B19 pilot plus
   AnnulusAtlasParser built, run:

       bash verify-b19.sh DATA LEAN_BUILD
       bash verify-sharp.sh DATA LEAN_BUILD

   The exact replay independently checks the cuts of the sharper entry.
   The Node audit is a diagnostic only; its decisions are not trusted
   by Lean.
3. For the rows, use the memoized 4.32.2 executable from the
   [patched bridge recipe](../../../patched-4322/bridge-replay.md)
   and the packed-bin exporter of [replay-memo](../../../replay-memo/README.md)
   (the recorded native and exporter hashes are in repro-binary-pins.txt).

       export MEMO_NATIVE=/path/to/memoStream
       python3 replay-stream.py DATA OUT 4 1000 ./native-runner.sh /path/to/MemoStream.lean /path/to/exporter summarize.py warm
       python3 summarize.py OUT/logs DATA/adopted.bin

   Use one controller per OUT folder. Restarts reuse independently
   validated pass markers and reject duplicates or slices whose counts
   disagree with the original mask. archive-replay.py can pack and
   unpack the raw per-scope summaries for a fresh coverage audit.
4. To check a dependency mutation, export geometry [8489,8490) once,
   run Lean on that tape and pristine mask, and then call:

       python3 choose-child-erasure.py DATA TAPE/geometry_8489.bin MUTANT

   Replay the same tape unchanged against MUTANT; Lean must reject it.
   The erased child is a different geometry from the parent.

This does not formalize the remaining right attachment to alpha or prove
that the current left reach is the component endpoint.

## Completed successor replay

The archive and independent scope summary cover all 16,900 geometries
and 10,360,706 adopted rows without relying on the previous C++
transfer partition. Rehydrate the per-scope raw summaries with
archive-replay.py and check again against the pinned original mask.
The 4.32.1 clean build and exact entry check are in verify-sharp.log;
the row receipts use the already pinned 4.32.2 native Lean checker.
Refer to the axiom logs and the certificate acceptance implication
rather than interpreting the native process as a kernel reduction.

Combined with the existing #53-to-right chain, the verified span is
[g, 4.52074679392250] in M₃ intersect classical L, where

    g = 3 + (1234 - 2 sqrt(10))/1677 + (-2131 + 6 sqrt(252590))/1379
      = 4.3734732412620088787063342110683...

This catches up to the current exact numerical left reach. It does not
claim this is the component endpoint and does not change the verified
right spectral reach.

    (cd CHECKPOINT && sha256sum -c receipts-sha256.txt)
    cat CHECKPOINT/receipts-part-* > all-scopes.jsonl
    python3 CHECKPOINT/archive-replay.py unpack all-scopes.jsonl FRESH_LOGS
    python3 CHECKPOINT/summarize.py FRESH_LOGS DATA/adopted.bin

