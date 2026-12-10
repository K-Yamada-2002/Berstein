# Dec 10, 15 JST: matched continuation menus and a separate 4.1 chart

No interval extension, new classical gap, or Lean verification. The proved lower reach of the component containing 4.52 remains 4.373473241262008878706334211…; main/figure/upstream unchanged by this run. Main input was `083669d57547acfb40c0aeb1a02b257acd90ace1`; diagnostics input was `d1fdfc9773ebd626e36bc8e7edfc1f0ee8bcbc85`. The original Issue #1 search is already superseded by verified intervals.

## Change tested

Stock V1 already licenses short moves and selected denominator-balanced pairs. We compared two more rules while holding the target, bans, physical entry, ratio bins, types and starting mask fixed:

1. **Unequal-length pairs:** both arms advance at least 2 digits; combined length 6–8; lengths differ; their integer convergent denominators differ by at most a factor of 2. These moves may bypass a poor intermediate coordinate cell, without changing the continuation language or the exact verifier's mathematical condition.
2. **Unilateral longer jumps:** one arm advances 5–8 digits from existing licensed labels, the other stays. No new tails, and the existing row inequality is not relaxed.

The independent geometry audit recalculates the optional pair lists; the independent physical entry audit takes the same physical demand for a matched stock/mixed pair. The finder is not a proof verifier. For its two narrow 4.1 losses, a separate stock verifier tested the ordered removals one at a time, starting from the all-live mask:

| Case | Stock / mixed rows deleted through required row | Required atom |
|---|---:|---:|
| 4.1, 131/132/231, root 121/211, width 110 | 269 / 269 | 293826 |
| 4.1, 131/213/312/313, same root & width | 669 / 669 | 10915 |

All deletions replayed and none remained supported in those searches. This is an obstruction for those fixed finite atlases and selected demand, not a theorem about the spectrum. The previously known outer exclusion for the first chart remains the stronger reason to avoid its root (the new local grid diagnosed 31/40 test points there, 0/40 in the second chart). Width 210 did not finish; in the first chart its very small reached graph still had 9 unset rows, not a surviving closure.

Near the **left frontier** with 1212121 added, the unequal-length pair rule reduced unset rows from 308,865 to 299,031 at a matched 70,000 cells. At 4.2 (`{131,313}`, `13312/23332`), 124,339 became 121,585. The unilateral run left byte-identical loss-only masks and the same terminal statistics as stock for both charts. A small change in chosen witness counts is not extra certified coverage. The larger pair menu uses more time at the same cell budget.

## A different physical chart near 4.1

Four short languages each gave 1,000 independently bounded points from the two-sided constant-2 extension in the tested band. All four selected `12122/21221` at the exact marked maximum; the two richer languages selected the deeper `121222/212211` in every tested bin. This gives a new chart to try instead of reworking the old `121/211` chart. At the deeper mark, both guards were audited separately: 4.074019285189341… for `{131,132,231}` and 4.079215610874228… for `{131,213,312,313}`. The higher-entropy claim is not needed here.

For those two alternatives, a second run constructed a fixed-marked representative in every one of **50,000** bins each across [4.099995,4.100005]. An independent 130-bit directed check verified each bin and unique selected local maximum, and verified both outward arms avoid the selected bans. The largest possible gap subinterval in either of these *specific chart images* is thus less than 4e-10 in that band, with spacing bounds 3.987594e-10 and 3.990781e-10. It is not continuous coverage. An independent periodic check (multiply prefix/suffix matrices and square-compare) passed every bin with six separator 2s; three separator digits missed 51 bins in each net. The periodic points are direct points of L and M, but recurring copies of the exceptional mark need not obey the one-mark language. The constant-tail calculation verifies the chart-specific claim. Exact outer probes of the 12 largest witnessed spacings per language all hit the 45,000-node cap; no hole certified.

The corresponding alternate-atlas searches all capped. For the richer `alt410b`, unset went 167,766 → 165,936 at 100,000 checks. As a further geometry experiment we retained 3 instead of 2 past digits in the state, independently reconstructing geometry and entry. At the same physical target/mark this produced 46 versus 18 side states at 4.1, 86 versus 62 at the frontier. The stock and extended menus both capped at 110,000 checks. The physical target is matched, but the entry rows and quotient differ, so the larger unresolved graphs do not imply shape refinement is inherently worse.

## Replay

Use the input commits above, then `bash code/prepare.sh MAIN OLD_DRAFT /tmp/ber1210-replay`. This applies only recorded patches. `parameters.tsv` gives each call to `trial.sh CASE BANS MARK LO HI WIDTH`, with `MEMORY`, `ENTRY_DEPTH`, and `CAP` set from that row. It generates both the stock and mixed cell searches. Run `unilateral.sh frontier` and `unilateral.sh chart420` on those prepared cases. `replay.sh CASE stock|mixed` reproduces ordered loss receipts for the two width-110 charts. The packaging control reproduced the chart410a graph, entry, demands and independent mixed loss receipt byte for byte. Pass a new empty output chart directory.

In the prepared working directory:
- `node guarded-net.cjs BANS > net-BANS.txt` for each of the four languages in `receipts/net-audits.jsonl`; `python3 net-audit.py net-*.txt`.
- For each richer language run `node guarded-net-wide.cjs BANS 121222/212211 > netwide-BANS.txt` and `python3 net-audit-wide.py netwide-*.txt`; `python3 net-periodic.py netwide-*.txt` verifies periodic membership independently.
- `python3 ranked-probes.py "$PWD/short-outer-gaps.py"` and `python3 cover-screen.py "$PWD/short-outer-gaps.py"` reproduce the ranked and coarse outer tests. Witness hashes are pinned; lists are regenerated rather than checked in.

The compressed loss-only seeds for the mixed frontier, 4.2 and alt410b can be expanded with `python3 code/loss-seed.py decode ORIGINAL_SEED PACKED_JSON RECONSTRUCTED` after reproducing the exact atlas and demand hashes in `receipts/jobs.json`. Expansions were byte-checked. This is a discovery mask, not an independent proof of all its deletions, and carries no witness queue. Positive results still require full stock replay and analytic justification.

The compute setup began around 06:01 UTC; terminal checks completed by 06:11:25 UTC. There were 1,741,718 cell checks over 24 matched search jobs, excluding loss replays, geometry/guard/entry checks and point computations. Their reported wall durations summed to about 89.8 minutes across overlapping processes, not elapsed time or CPU time. The run's elapsed compute window was about 10 minutes. No added waiting or paid computation.

Next: prioritize physical charts selected by actual points rather than one coarse root selected by hull alone; adding generic balanced moves or indiscriminately retaining an extra suffix increased cost more than verified evidence. To establish real continuation, obtain closed row families or change the allowed continuation construction; the dense point charts justify neither another restatement of the gap estimate nor an inclusion announcement.
