# Additional independent finite-mesh input audit (30 December)

The whole target mesh was already independently checked and merged
in commit 599e680f8abf8fa10cfb3f774671577fdcbf0fed; see
[existing audit](../../2026-12-28-codex-audit/mesh.md).
The computation files and receipts of owner PR #152 at
059863d02e615e295385b358ceddd7451b84454d match the accepted main
versions. No new whole-range distance bound or interval is claimed.

The new audit uses exact direct continued-fraction comparison and
integer power checks for 24,294 thresholds, 348 exceptional rival
checks, 757 cut-pair checks; all input hashes match. The separate
200-bit shell test inspects 110 windows and 2,954 active stem guards.
The one-ban model was completely rerun with GCC UBSAN (3,142,479
advances), and the 34,597,219-advance shell was completely rerun
as redundant confirmation. Duplicate fine replays were deliberately
stopped when the earlier accepted full proof was found.

From repository root:
```sh
p=research/2026-12-28-mesh
a="$p/independent-2026-12-30"
python3 -BS "$a/independent_inputs.py" "$p" | cmp - "$a/independent_inputs.json"
python3 -BS "$a/shell_independent.py" "$p" | cmp - "$a/shell_independent.json"
```
See [review](independent-review.md) and [replays](replay-summary.md)
for precise scope and times. No new numerical endpoint or gap claim.
