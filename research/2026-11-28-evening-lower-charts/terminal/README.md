# End-of-run checkpoints (not certificates)

The verified spectrum registry and the figure were not changed. Refer to
`run-telemetry.json` for actual elapsed measurements and round counts;
simultaneous process times are not additive. Preparation began at 12:51
UTC; the first measured proof-search computation began at 12:54:24
UTC. A short access / recovery gap around 13:01–13:04 is called out.
The later source and checkpoint packaging is separate from the numerical
runs. All dates are November 28 UTC (Japan offset UTC+09:00).

Restore the earlier 22-pass short8 snapshot by concatenating the
`restart-late/top22-??` text parts, then run `src/pack.py unpack` with
the raw SHA in `restart-late/top22.pins`. That 22-pass snapshot is
independently root-bound and is the base for the smaller terminal
deletion delta if present. Reconstruct the final chart with the base
and terminal SHA pins, never with a guessed resumption point:
`python src/delta_checkpoint.py apply RAW-22 DELTA FINAL --expect-base SHA22 --expect-final SHAFINAL`.
Use ordinary resumption only, since the warm graph remains unproved.

For the 4.1 and 131-only trials, concatenate `terminal/near41-??`
and `terminal/only131-??` respectively and unpack with the matching
`.pins`. These are the clean between-round stops after the loss waves
accelerated. Their earlier checkpoints are still in `restart-late/`
for comparing exactly which rows were lost.

The near-4.1 ordinary run stops after six passes with 996,388 rows.
The orthogonal rebase trial takes three extra passes, ending with
1,696,683. The narrow focal range [4.09999,4.10001] is independently
physically bound and guarded even on the terminal ordinary mask.
For intermediate normal and rebase end checks the selected g193/bin16
atom runs fail independent next-step overlap checks, so neither is a
proof. The larger R2 chain was progressively broken by deletion;
this is an obstruction for these masks only.
A 154-component physical decomposition on the terminal ordinary mask
still has the guard-checked subchain [4.09688,4.10008] containing 4.1
(6 pieces, exact independent graft audit). This too says nothing
about fixed-family closure.

The last full short8 search pass ended at about 14:19:50 UTC. The
search window from the first measured computation was 85 min 26 s,
not counting early preparation or the later artifact packaging.
The upper run hit its explicit 28-pass limit (after one older pass);
the count was 13,510,709, with 12,264 deletions in the last pass.
The program explicitly returned `closed_family_found: false`.
The terminal delta deletes exactly 65,732 rows from the archived
top22 base. Concatenate the `terminal/top-final-??` parts in order;
`terminal/top-final.json` gives both raw SHA-256 values. The exact
round trip was byte-compared against the live terminal bitmap.

The 28-pass terminal short8 bitmap still carries a guarded 53-piece
physical chain [4.37021402,4.37373] after the two focused re-bindings.
A fresh independent BigInt comparison verifies the joins on precisely
the terminal bytes. The failed fixed-family gate above overrides this
as far as any claim about L or M is concerned.
