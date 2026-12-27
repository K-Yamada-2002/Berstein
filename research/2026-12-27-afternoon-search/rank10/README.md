# Length-10 conditional guard replay

The independently generated *entire* flag set exactly matches all 416,568
non-deletion flags plus 65 explicitly checked exceptional/deletion flags.
All rank and adopted-atom premises for those initial flags were checked.
See `independent/README.md` and `independent/full-audit.json` for counts,
integer inversion and the p4 no-landing argument.

The inverse replay is a different obligation. For each range in a partial
receipt the whole flag input is loaded, but only the selected starting flags
are tested. Failed first-pass flags are retained for recursive/local repair.
`combine_partial.py` rejects gaps and overlap between receipts; it will
write a reusable first-pass binary only if the full 416,633 flags have been
checked. `resume-chunks.sh` restarts at the contiguous checked prefix.
The serial and 4-worker controls for [12345,12473) are identical.

The old chart, adopted rows and rank result inputs are the exact replay
inputs of #138. `combined-progress.json` binds their hashes and the
flag list and executable. This is only work toward a stronger rank guard;
a partial receipt is not an accepted certificate. All later inverse/local
and rank closure obligations remain necessary even after the first pass.
