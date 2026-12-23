# Hazel with a new reversal pair: exact guard and open closure trial

2026-12-23 JST. Base main bf34db7ee7ca3d090256984c4760219d291be32a.
The new language adds `13121123` and `32112131` to the previous
11-ban Hazel language. The exact background maximum is
$(34140052-1094661\sqrt{10})/7115212$, with upward outward decimal
4.311667730243655665081344. In the fixed marked pair
`111111 / 1231`, the independent radius-52 guard bounds every
noncentral site strictly below this decimal; padding to all-2
separators also passes. See
[the independent guard check](../2026-12-23-guard-independent/README.md).
Thus only closure and physical entry remain to obtain a left extension
of roughly 0.000232 under this configuration; **they are not established**.

The new chart has 52 states, 41 ordinary states, 155 width bins,
128 height atoms, shape memory 2 plus 11,12,21,111, and the 23
two-choice restriction. Its physical root has zero-based row 26805,
bin -10 and exact hull approximately [4.310487784985625,4.313727945634084].
The new guard height is inside atom 46, while the old verified left
reach is inside atom 55. A closed table including root interval
[46,56]/128 would suffice for the extension; this is a test target
and not an accepted row.

The greedy candidate generator [choose_extensions.py](choose_extensions.py)
uses the earlier width-language search and exact maximum checker.
Its 13-ban result is index 2 of [candidates.json](candidates.json).
Other tested shorter/longer extensions lower the background but have
no verified closure. [discover.py](discover.py) constructs the exact
chart and floating discovery input.

## Exploratory comparisons

The fresh full-table discovery had sample fraction .873154 after
36 samples; two box sweeps reduced it to .868767. It was interrupted
to preserve the search state with a checkpoint-enabled finder;
neither sweep was a fixed point. Re-running the sample stage with
checkpoints permits the later sweeps to be resumed rather than
discarding all prior work.

An exact dependency extraction from the all-atom mask first failed
on local demand row 13964 after 39 rows. Independent rational analysis
in [the conditioned width research](../2026-12-23-wave-conditioned/README.md)
identifies a genuine hole of this particular row at legitimate
prefix shapes and a jointly physically matched width ratio: the legal prefixes 333332111311 and 331323231213 (the latter with the 23 restriction) lie in the failed shape and ratio cell. The independent first-digit hulls leave a gap about (.44911058,.55862712). The pair need not be reachable from the specified marked root by a shared sequence of moves. Thus
a uniform proof of atoms 70 and part of 71 of that row cannot work
at that parameter, even if more digits are considered. This is not
a spectral gap.

Restarting from a root after each exact inner-check failure was
slow because it repeated all still-valid dependencies. An
[incremental reverse-dependency method](../2026-12-23-dependency-repair/README.md)
instead keeps valid proof blocks, invalidates only dependent blocks
when atoms are removed, and bisects failed multi-atom requests.
Its positive control constructs a verified Bud subtable from the
full candidate mask. New Hazel has also been tried with the finite
invariant K=6 shape support (758 of 832 cells), and a stronger
conditional width-ratio checker. It has not yet produced a closed
table. Failed-row deletion is heuristic proof search, not a negative
theorem.

The accompanying logs and the recipe specify how to start or resume
the exact candidate work without using any interval-certificate
claim. The large working masks can be regenerated; checkpoints
retained separately are not verified evidence.
