# Bud: the fixed table closes without zero-digit moves

The fixed Bud certificate at main `5ffda197ac1b7611088627dd2c9198ff1122cc29`
still passes after rejecting, in the donor routine, every move whose total
appended length is zero. No rows, intervals, shape boxes or input languages
are changed. A donor may still consume digits and restrict the next digit
to two choices; deleting these restricted states is not claimed to work.

Both versions check 7,200 rows, 14,939 intervals and 224,217 atoms
with no failures. The positive-digit-only version visits 24,336 boxes
rather than 22,226. Thus for this particular table, the next formal
checker can demand strictly positive total appended length on every move.
To conclude that both arms grow one still needs the positive lower bound
on the normalized true width ratio. This check does not change the interval,
constitute Lean closure, or establish the same simplification for Hazel.

From this draft run against a separate checkout of the pinned main:

```sh
set -o pipefail
d=research/2026-11-27-lean-mixed39/adaptive-quarter-pilot
python3 -B -S "$d/check-bud-positive-steps.py" /path/to/pinned/main \
  | diff -u "$d/bud-positive-steps.json" -
```

Both replays use the same generated chart (hashed against the original
receipt) and the same decompressed fixed table. The script matches the
unmodified verifier's recorded closure output first. Root bindings and
noncentral bounds are separate, unchanged checks in the original proof.

The auxiliary Lean lemma `AdaptiveWidthProjection.inward_mix` proves the
corner bound for the weighted position (x + t y)/(1 + t) over any
nonnegative width-ratio interval. It is the inward projection step only:
it does not certify fixed-point tail extrema, width/shape bounds,
child-bin assignment, or donor coverage in the concrete Bud table.
