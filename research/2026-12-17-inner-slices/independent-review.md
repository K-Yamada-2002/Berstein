# Independent review of #96

Pinned original head: `33313253e76470fb5c21bf14b15fb0e21068ed89` (base `2be3ecaedee115cfcb80b2f45e3271f4f7b91c2e`).
Upstream remains `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.

- Replayed all three published JSON receipts byte for byte. The physical
  guard replay covered the 60 noncentral positions and 4,096 padding joins;
  the two ordinary-region implementations visited 278 and 1,274 cases.
- Recomputed the atom-50 hull exclusion without importing the original
  chart, state, matrix, or quadratic-field code. Alternating arm splits
  gave 74 lower and 35 upper leaves. Both winning endpoint enclosures
  fall strictly inside the original 31-place enclosures.
- Independently checked the 13,412 attained physical witnesses and both
  annulus lists (10,862 and 10,869). The checker rebuilds greedy
  continuations by direct suffix legality and brackets continued fractions
  with integer division at scale 10^62. It sorts and checks the union of
  guaranteed intervals, using no search order. It also recomputes the
  literal tangent derivative ratio from the complete prefix denominators,
  without using the original chart. One changed word failed digest
  verification and a truncated stream was rejected.
- Pinned upstream was clean, all 15 interval tests passed, and the figure
  matched. No interval or figure changed. The recurrence, uniqueness
  and tangent reduction were checked as mathematical arguments, not
  formalized in Lean.

Replay from the repository root (Python 3.10+, assertions enabled,
Node.js for the second guard check):

```sh
set -eo pipefail
d=research/2026-12-17-inner-slices
python3 -B "$d/inner.py" | diff -u "$d/inner.json" -
python3 -B "$d/exact.py" | diff -u "$d/exact.json" -
python3 -B "$d/export_witness.py" /tmp/inner-slices-witness.tsv | diff -u "$d/repair.json" -
python3 -B "$d/independent_gap.py"
python3 -B "$d/independent_witness.py" /tmp/inner-slices-witness.tsv
```

Scope: the open hole is for one fixed branch, not for A or for a
classical spectrum. The alternate branch only gives finite-error
proximity. Neither the tangent inclusion nor the zero-error
interval closure is established.
