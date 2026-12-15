# Search and replay, 2026-12-15

Source Berstein `11059ae4bdcf97a397c9c4dfb558e353557ab26d` (#88).
Origin main at fetch was `9371d9efe35e464c959dea708b610be62da0c6a7`.
Upstream remains pinned at `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.

## Exact closure remains unknown

The experimental search code and its capped runs remain in [the original draft #89](https://github.com/K-Yamada-2002/Berstein/pull/89). They are not part of this integration and did not prove a closed family.

The radius-30 ordinary and near-position guard at 4.343461952988399153
passes in exact rational arithmetic. The original 60-bit directed
grid could not decide the ordinary comparison. Changing only that
grid to 96 bits in a temporary copy passed independently, as recorded
by [corner.py](corner.py). The two-survivor test from the period-12
language was also too restrictive at radii 10, 11, 12, 14 and 16.
The [#88 sharp check](../2026-12-15-wide-step/ridge.py) groups survivors
by the first nine digits and remains applicable.

## Finite precision and endpoint gaps

The [main replay](README.md#replay) uses the #88 upper graph settings,
memory 2, depth 4, spine 10, grid 64, width 155, pitch 509/500,
shape steps 12, continuant balance 3/2, two ratio pieces, 56 levels.
The five-ban table SHA-256 is
`67ce6edcf94887df6fb9b47d099984186d8fbf7053388d29375354d440a424f7`.
The saved table can also be rechecked with

```sh
d=research/2026-12-15-bridge
python3 -B "$d/density.py" --table work/widestep/finite | diff -u "$d/density.json" -
```

The graph, levels and fixed verification were regenerated locally.
The final extra two shards and the widened exception window were
checked on the same table by hash. All six original projections and
the exception projection are in [density.json](density.json).

The search first used only `12211/11132` on [4.34344, 4.34393].
Trying to extend that projection toward the hull endpoints stalled
near 4.34309740970608 from below and 4.34469797157057 from above
in trials at distance 10⁻¹⁵. These frontiers are search diagnostics.
The separate first-difference proof found actual gaps of the chosen
sum set nearby. The exceptional entry alone stalled near
4.34309787715 when asked to continue to 4.343098. Returning to the
ordinary entry at 4.34309783 avoids that dependency.

**Next question.** Can a closed successor family use five-ban states
by default and allow the [checked repeated exceptions](README.md#repeated-exceptions)
at selected positions? The infinite argument now applies to this
specific rule. The unresolved tasks are to obtain closure and to
cover the physical entry. No repeated-exception hypothesis enters the
two distance bounds.
