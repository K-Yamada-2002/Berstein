# R7: a 20-digit outward restriction

The covered interval in both ternary spectra is [4.373473940903,
4.37347684]. It overlaps the preceding connected interval through 4.52.
This is an exact rational inclusion bound, not the true component
endpoint or a Lean result.

Relative to [the preceding 21-digit proof](../2026-12-07-r7-prefix21/),
shorten the outward word `131212121311131212121` to its 20-digit
prefix `13121212131113121212`. The scope is stricter. Keep the same
`11133/12132` entry, state-coordinate data, ratio grid and move labels.
The projection maps 134 new states to 136 previous states, and loses
128 of the projected moves. It supplies only the seed; certified
closure uses the frozen mask after removals.

The independent numeric and analytic checks use the identical method:
reconstruct the input from the previous proof and literal deletion
delta, check the precise entry and both all-position bounds, and
replay the periodic separators under the changed language. The
finite transfer comparison requires equality of the entire child
vertex inventory when reusing an old row. For all changed inventories,
the unmodified independent stock verifier checks the new parent
against the full new child mask. The exact split and receipts are in
`verification.json`; inherited rows are not reported as direct
reruns.

Use `bash research/2026-12-07-r7-prefix20/verify.sh` to reconstruct the
old and new inputs and repeat the complete verification. Use
`FULL_REPLAY=1` with the same command to check all selected rows
directly without transferring the unchanged covers.
