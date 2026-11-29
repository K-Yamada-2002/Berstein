# Restartable discovery masks, not proofs

Within this directory concatenate the numeric text parts of a single
name in order, e.g. `cat coarse-[0-9][0-9] > /tmp/raw.b64`. In each
case compare the raw SHA-256 against `manifest.json`, which also gives
segment lengths and hashes. Do not concatenate the manifest itself.

Use `pack.py unpack STREAM OUT EXPECTED_SHA` from the November 28
source directory for ordinary masks. For `pal20` and `pallate`
restore precisely the previous 15 JST **palindrome-terminal** as
specified in its terminal report. Decode the new paths with
`delta_checkpoint.py apply BASE STREAM OUT --expect-base BASE_SHA --expect-final FINAL_SHA`.
The manifest contains both SHA pins. Do not apply the later delta to
the earlier evening result; both deltas use the same 15 JST base.

`replay-charts.sh` regenerates the input for coarse, ratio2, band2,
relax and mixed. For the two palindrome masks use the archived
November 29 15 JST surgical chart (`setup.sh`). The normalized
ratio and band width comparisons are conditional on the stated
initial masks and on each recorded step's proof-search program.
None of the masks here passed the full closed-family gate.
