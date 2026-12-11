# Reproduce without the search checkpoints

Run `bash src/replay-small-controls.sh NEW_OUTPUT` for the rational and
directed arithmetic checks. Compare the generated hashes with
`receipts/small-replay.sha256`. The point summaries and
finite receipts do not require the repository's binary certificates.

## Atlas and searches

1. Use the previous [15 JST source](../2026-12-11-1500/README.md), placing
   its executable scripts and sources at the search working root. Copy
   the pinned released source directories into `replay/research/`
   as listed in its pins. Compile the earlier scope, stock and transfer
   binaries from those pinned sources. Prepare the B18 fixed input into
   `base18/` as before. Copy this run's `src/` under `new/`, and
   copy `resume22.sh` and `resume-bit-menu.sh` to the working root.
2. For the resumed edge charts, reconstruct `candidate.dat`,
   `candidate.json`, `projected.bin`, and `start.demand` and
   check the pinned inputs against the checkpoint manifests. The
   137 exit is not a verified disposition; only checkpoints saved
   before the process was killed are usable. For the original
   finder use `bash resume22.sh LABEL TOTAL_CHECKS INPUT_CHECKPOINT
   THREADS`. Optional memory control: run `patch -o
   scope-bit-menu.cpp scope.cpp new/scope-bit-menu.patch`, compile it
   with `g++ -O3 -std=c++20 -pthread`, and run
   `bash resume-bit-menu.sh` with the same input arguments. The saved
   bytes are still the old checkpoint schema. None is a proof checker.
3. For the matched quotient settings, run the original exact
   quotient builder and check-union-quotient.mjs. Given its
   `charts/q-or` output, run
   `python3 new/fold-seed.py charts/short-mid charts/q-or charts/q-and
   and` and likewise for `majority`; use the same two demanded
   bits. `bash new/q-run.sh and 420000 2` (and `majority`) runs
   the matched settings. Both early loss lists should replay by
   `python3 new/replay-early-loss.py charts/q-and ./stock-reclose`.
   For a closed quotient table, lift and verify each row in the
   full geometry via `new/verify-found.sh`.
4. For the one-word 131 and binary placement experiments, generate
   the corrected entry finder using `python3 new/fix-entry-loop.py
   entry-split.py new/entry-safe.py`, then run e.g.
   `bash new/local42.sh 131-mid 131 11/11 51/50 64 4.218 4.22 4.225
   4.23 4.235` or `bash new/local42.sh binary-fine 3 11/11 65/64
   82 4.1975 4.2 4.21 4.22`. A physical failure is not a proof
   of non-membership. For alternative entrances with the same
   already-checked guard, `bash new/run-new131-entries.sh 4.22`.
   For fixed binary collars, run `python3 new/make-collar-tools.py
   new entry-split.py
   replay/research/2026-12-03-w13-closed/src/audit-split-physical.mjs`,
   copy the phase-checked collar JSON lines into `local-receipts/`,
   and run `bash new/physical-one-rival.sh`. The full-stock binary
   pruning uses the exact same mask as both parents and children
   at each round. The absence of a closed mask in that atlas says
   nothing about other atlases or about spectra.
5. The new predecessor-sensitive narrow chart generates the 25-digit
   blocker via `bash new/try-rare-predecessor.sh rare-predecessor
   4.373473185 1323121212131113121212121 210000`. The stock closure
   and chosen-physical-root check still gate any future claim.
