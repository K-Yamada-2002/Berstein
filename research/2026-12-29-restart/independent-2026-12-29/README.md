# Independent replay, 2026-12-29

This audit concerns only the numerical finite-past replacement proof in
[the parent directory](../README.md), from the owner's pinned commit
`cc464af683090c17b986caa100a1ce412f16be89` (upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`).
The theorem is `[b,4.312] ⊂ L₃ ∩ M₃`, where
(b=101250523917/23013804362-2√10/157628797-√165/146).
The previous verified interval overlaps this band, and its connected
left endpoint rounded inward to 18 decimal places becomes
`4.311575038801258890`. This is not a claim to locate the true endpoint,
and this extension has not been formalized in Lean.

## Inputs and replay

The pre-existing Hazel rank chart was restored from the *previous
independent complete 19-layer rank replay*, and not regenerated in full
today. The archive's manifest was verified; every layer report and the
four input SHA-256 pins agreed with the public rank receipts. The
[rank provenance](provenance.sha256), [complete rank reports](rank-full.json)
and [archive member hashes](archive-manifest.sha256) document that
comparison. The inputs to the new audit were then freshly reconstructed
against the author's old 11-rule receipt and all four pins.
This includes the 2,512,758 marks and the seven histories, and
the old 5,769 cuts. See [prepared input hashes](prepared-inputs.sha256).

Full serial reproduction without any scheduling modifications is possible
using the [author's original reproduction instructions](../README.md#再現).
The additional cross replay was run independently with GNU C++17 and
undefined-behavior checking (`-fsanitize=undefined
-fno-sanitize-recover=all`); Clang was not installed in this environment.
Both supplemental checkers are the pinned builders' exact output, and
the source hashes are in the author's verification receipt.

To reproduce this audit's split-phase scheduling, use a scratch directory
containing `repo/` (checkout of the pinned owner commit), `rank/`
(the four inputs `chart,rows,bres,lowres` regenerated as described in the
old rank instructions), and copies of the scripts in this directory.
The wrapper's `prepare` checks all input hashes and generates immutable
checker inputs. For the accelerated legacy replay, generate the two
probe sources and compile as follows, then run the independent phases:

```sh
python3 -BS replay_phases.py prepare
mkdir preview-source
cp proof-inputs/main.cpp preview-source/main.cpp
python3 make_legacy_parallel.py preview-source/main.cpp preview-source/main-parallel.cpp
python3 make_serial_probe.py preview-source/main.cpp preview-source/main-probe.cpp
g++ -std=c++17 -O3 preview-source/main-parallel.cpp -o preview-source/legacy-parallel
g++ -std=c++17 -O3 preview-source/main-probe.cpp -o preview-source/legacy-serial-probe
python3 -BS replay_phases.py probe-serial
python3 -BS replay_phases.py probe-parallel
cmp probe-serial.raw.json probe-parallel.raw.json
python3 -BS replay_phases.py legacy-aux
python3 -BS replay_phases.py legacy-main
python3 -BS replay_phases.py legacy-finalize
CXX=g++ python3 -BS replay_phases.py normal
CXX=g++ python3 -BS replay_phases.py cross
cmp normal-verified.json repo/research/2026-12-29-restart/verification.json
cmp cross-verified.json repo/research/2026-12-29-restart/verification.json
```

The initial weak-duty-free legacy scan is parallelized over disjoint
contiguous index ranges. It does not change any coverage predicate;
only memoization and additive counters are local to workers. The parent
merges rejected indices in original order and carries out all later
protection phases serially. An independent
[semantic review](math-audit/LEGACY-PARALLEL-AUDIT.md) explains why.
In addition, the original serial 25,000-flag prefix and the parallel
prefix produced identical [JSON](probe-serial.json), with 400 deferred
flags and identical rejected indices and counters. The *complete* legacy
raw output must match the original hash, and the exact ordered
complement must match the original list. The deliberate nonzero exit
for the original unresolved atoms is part of that check.

## Finite checks and infinite argument

The independent guard uses a literal forbidden-word automaton rather
than the contextual guard alone. See
[the independent mathematical audit](math-audit/NONNESTED-AUDIT.md)
and the [guard/entry proof review](guard-independent/proof-review.md).
The monitor/literal equivalence, all noncentral heights, exact root entry,
and access to an all-2 padding cycle were checked separately.
The monotone integer weight and bounded positive width ratio imply
that both arms become arbitrarily long, even when a finite past is
rewritten (the cylinders need not be nested). A compactness argument
fixes the prescribed height in the limit and yields a legal pair of
infinite arms; all-2 padding yields the Lagrange value as well.
There is no inference from a merely numerical plot.

When checking the guard manifest, first restore the chart with `zstd -d chart.zst -o chart` inside the guard directory. Its uncompressed hash equals the pinned rank chart. The guard scripts expect the scratch layout `repo/`, `rank/` and
`guard-independent/` as siblings; the mathematical audit scripts
accept the repository and chart paths; `check_histories.py` takes just the chart path. Preserve their original
receipts and manifests. These checks supplement rather than replace
the full exact coverage replays.

## Receipts

Actual independently completed supplement rounds: both checkers agreed on 18,028 → 12,899 → 1,798 → 462 → 176 → 1 → 0.

The two full receipts are byte-identical to the owner's verification JSON:

- [Normal supplement](replayed-verification.json), wall 43m21.934s.
- [GNU cross/UBSAN supplement](cross-replayed-verification.json), wall 73m15.273s.
- [Original full legacy protection replay](legacy-replayed-verification.json) and [actual raw JSON](legacy-replayed-raw.json), wall 215m5.541s.
- [Independent initial-scan shard outputs](legacy-shards/SHA256SUMS) and [run binding](legacy-shards/binding.json). All 2,512,758 flags and all initial counters agree, including 8,205,319,761 pairs and 21,832 initial deferrals.
- [Complete compressed trace logs](traces/README.md), including the exact ordered unresolved flags/cuts of the intentionally incomplete legacy replay and all actual supplement deferral events.

All finite replays match, including the exact ordered list of 3,892 residual marks/cuts before the supplement, in addition to the independent infinite-argument and guard audit.
