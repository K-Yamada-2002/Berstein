# Terminal checkpoints, November 29 (not spectrum certificates)

First measured search started at 05:56:45 UTC; last between-round search
stop was at 06:54:00, a span of 57 min 15 s. Work before those runs and
exact post-run bindings continued through 06:59 UTC, about 63 minutes
elapsed from preparation. Process times overlap, are not additive, and
no inference-only or CPU time is claimed. One access recovery around
06:24 and the brief interleaved public-source check were not counted as
separate computation. The files in `controls/telemetry.json` keep each
actual command's UTC times and search-program wall observations.

| Treatment | Complete passes during this run | Terminal atom count | Last deletion count |
|---|---:|---:|---:|
| short8 on previous 28-pass snapshot | 6 | 13,375,341 | 39,996 |
| reciprocal short8 | 5 | 13,347,558 | 39,854 |
| 4.1 with folded coarse graph | 10 | 0 | 21 |
| 4.1 with folded split grid | 8 | 137,116 | 542,494 |
| single additional palindrome | 5 | 23,809,866 | 23,079 |

Every run reports `closed_family_found: false`. Rebinding short8
[4.37021402, 4.37373] after seven physical seams formed at the last
snapshot restores a 66-piece **arithmetic** join, independently exact
on those bytes. This does not resolve the loss wave. The terminal
palindrome mask still has the independently bound singleton physical
graft [4.37367679, 4.37373], and its 14 parent atoms all pass an
independent one-step check against the terminal children. This is the
best small left-seam target to resume (much smaller physical join;
deletions decreased on each recorded pass after cold start). Do not
switch from a one-step check to a membership claim. The terminal
folded/split masks lost their depth-three physical cover at the narrow
4.1 window. The safe next experiment is the scoped exact-neighbor
fallback, not further unexamined deletions with the frontier-8 search.

## Restore a checkpoint

Run the parent directory's `setup.sh` to generate exact graph files and
seeds. If `C` is this directory's `checkpoints`, concatenate files
`$C/NAME-[0-9][0-9]` in lexical order. Do not include the SHA JSON or
pins in the stream. The two fine files are full packs; use
`pack.py unpack STREAM DEST SHA256` (the SHA is the third field in the
matching pins). For other names use
`delta_checkpoint.py apply BASE STREAM DEST --expect-base BASE_SHA --expect-final FINAL_SHA`.
Read both pins from the matching JSON. Reconstructed bytes were compared
byte for byte after packaging.

- `upper-first`, `upper-fourth`, `upper-terminal`: use the generated
  `upper/seed.bin` as base.
- `palindrome-terminal`: use the generated `surgical/seed.bin`.
- `mirror-terminal`: derive the seed by running
  `python3 src/mirror_chart.py OUTPUT/upper/candidate OUTPUT/mirror MIRRORED_UPPER_PARENT SEED`
  on the restored **upper-first** parent as `MIRRORED_UPPER_PARENT`.
  Generate the relative grid for this mirrored DAT with the prior
  `ratio-grid.py`. Compile `make_mirror.py`'s output, then set
  `V1_MIRROR=1` only on the exact symmetric graph and seed.

For any candidate that later stabilizes, audit every cell independently,
then check all physical roots, exact guards, and contiguity/overlap with
the previous proof. Nothing here changes the verified registry, figure,
or upstream.

The replay of 53 distinct upper terminal parent cells passes 49 and
fails the following four: (g9, k88, t5–6), (g98, k−72, t23),
(g1321, k23, t19), and (g1494, k−2, t24). These are actionable
finite-model probes for the next pass. The 14 palindrome atoms still
pass their local replay and should be prioritized over another blind
short8 resumption. No unfinished processes remain in this run.
