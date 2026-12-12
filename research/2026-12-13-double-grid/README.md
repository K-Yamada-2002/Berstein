# Doubling both grids for the 4.2 test

**Finite exclusion, 2026-12-13.** For the bans `131,32313,31323`,
the following particular table admits no nonempty closed family.
Use 128 equal target atoms and ratio bins

$$
 [P^{k/2},P^{(k+1)/2}],\qquad P=509/500,\qquad -310\le k<310 .
$$

The child masks themselves use this finer ratio grid. Keep the
[previous rules](../2026-12-12-period12/near/sieve.md) for the
derivative enclosures, matching constant tags, common child runs
and symmetric storage. Allow arbitrary further subdivision of the
parent ratio with a separate covering chain on each piece.
The result is specific to these rules, the 26 side states and
the exact menu of 14,783 moves. It does not exclude intervals in
the spectra or in this language.

| Sweep | Surviving atoms in the stored half |
|---:|---:|
| 0 | 26,823,680 |
| 16 | 18,730,898 |
| 24 | 13,009,951 |
| 28 | 1,029,334 |
| 29 | 49,809 |
| 30 | 292 |
| 31 | 0 |

## Reproduction

Base Berstein `91bb6e5644c53fab1068479337064499b740801f`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Use Python 3.10+, `patch` and C++17 with 128-bit integers.

```sh
here=research/2026-12-13-double-grid
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Driver](verify.py) · [Changes to the sieve](half.patch) ·
[Control and every sweep](verification.json). The parent graph
stores the original pitch and half-width. The auxiliary grid of
sixteenth powers gives the exact dyadic enclosures for eighths
of the new half-sized log bins. Even new indices match the
original cuts. The original endpoint and geometry audit checks
the generated input. Generation uses memory two, depth four,
spine ten, twelve shape steps and the balanced menu at $3/2$.

## Why deletion is valid

At a selected point of each parameter box, every true uniform
cover supplies a chain. With $Q=\sqrt P$ and sample ratio $Q^{k+t}$,
a permitted move using child bins $a$ through $b$ must enclose its
derivative factors by

$$
 Q^{a-k-t}\le y_-/x_+,\qquad y_+/x_-\le Q^{b+1-k-t}.
$$

For matching nonzero constant tags use the same bin. The
[original sieve argument](../2026-12-12-period12/near/sieve.md#why-a-finite-set-of-samples-suffices-for-an-obstruction)
applies with $Q$. The integer searches retain only bins mandatory
even with outward power enclosures. Intersect their masks and
allow all consecutive runs. The union of the outer projections
must cover the inner test interval of each adopted atom. Testing
one sample per sweep and deleting failures in place thus never
removes a member of a closed family. The nine phases in eighths are
`0,8,4,2,6,1,7,3,5`. The low two bits of the zero-based sweep
select the left and right shape endpoints.

To reduce scanning time, initially add the outer projections of
already missing parent runs to the possible cover. This enlarges
the cover and can only retain extra rows. When either extreme
mandatory child mask is empty their intersection is empty. Returning
early on a covered hull can also only retain extra rows. The
accepted conclusion requires the empty stock.

The positive control takes the [fixed #66 table](../2026-12-12-adaptive-bins/README.md),
duplicates each target bit and repeats each resulting mask on both
new ratio bins. Splitting an adopted cell this way preserves its
old witnesses, with the same child runs duplicated on the refinements.
All 101,109,480 atoms survived one pass. The original full check of
that interval is separate.

## Local runs

Two preliminary runs of the unaccelerated necessary test reached
sweeps 16 and 24 at CPU caps of 90 and 260 seconds. Both were
inconclusive. Their sweep counts agree with the accelerated run
through the respective stops. The accelerated test with cap 44
sweeps finished at 31. Its replay includes the positive control.
All runs used the same 128 atoms and half-log grid above. To repeat
the preliminary test, omit the `Mask missing` loop and the early
empty-mask shortcut in [the patch](half.patch), and use caps of 42
and 40 sweeps respectively. CPU stopping points depend on the host.

**Next question.** Can the knots move with extremal child cylinders,
or can suffix-dependent shape information narrow the required
derivative ranges enough for a nonempty family? The test does not
address either change.
