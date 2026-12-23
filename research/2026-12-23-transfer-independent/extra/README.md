# Additional cyclic8-slim replay

On 2026-12-23, after completing the main audit and fixing its original
SHA256SUMS, the still-running auxiliary test finished and matched the
original stored output. Starting from 3,760 frozen keys, the four
exact optimistic deletion sweeps leave 674, 162, 40, and 0.
The original program exits 2 to indicate rejection of the root;
the independent replay wrapper's comparison exits 0.

This is a negative result for the fixed finite configuration, not
a proof of no interval in the spectrum or of the failure of (H).
The log is kept separately to preserve the main audit manifest.

After the original joint recursive replay creates the work inputs,
the commands (within that work directory) are:

```sh
export WIDE_RATIOS=1
printf '724 725\n' | local/dom inputs/short13/chart inputs/short13/rows 32 8 1500000 100 dead.atoms.deleted 1
mv recursive-dom-success.tsv receipts/dom8-724.tsv
printf '724 725\n' | local/frozendom inputs/short13/chart inputs/short13/rows 32 8 dead.atoms.deleted 1 receipts/dom8-724.tsv
printf '724 725\n' | local/cyclic inputs/short13/chart inputs/short13/rows 32 10 dead.atoms.deleted 1 receipts/dom8-724.tsv 120
```
