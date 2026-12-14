# Uniform gap width below 10⁻¹¹ after three entry repairs

The earlier uniform 10⁻¹¹ **distance** bound of #84 becomes
strictly less than 5×10⁻¹² after the repairs below. The 62
closed rational shards cover from 4.1 to the left edge of the
already certified common component, 4.343892032320643313.
There are 16,626,460 projected bands in the fixed receipt.
The [exact join](shard-join.json) therefore gives a **width**
bound strictly less than 10⁻¹¹ for every gap wholly within
[4.1,4.52] of either L or M. Apply the distance bound to a
gap midpoint. This is not interval inclusion.

At the tighter precision the old input menus miss ranges in
their **own** sets of usable sums, not just in table search.

- Near 4.182835296088381, #84 identifies an exact model hole and
  supplies a new guarded entry, 1321/2232.
- Near 4.236067985435550298, about 7.94×10⁻⁹ above 2+√5, all 30
  old one-ban entry pairs miss the exact closed interval
  [t+2⁻⁴⁷,t+2⁻³⁸], with t=3+347922207413259/2⁴⁸. The outer
  exclusion uses 302 rational full-tail visits with no undecided
  leaf. The new longer guarded entry contains a spectral point
  strictly inside that window by the same checked pad, center
  and subsequence construction. See [exact receipt](golden-stall.json).
- A final stall at 4.236079590308296… remains even with the
  preceding longer golden entry. All 31 old entries miss an
  exact closed window just to the right, by 509 outer visits.
  The extra pair 1111111111311311/1111111112211212 gives a
  checked common L/M point inside that model hole; adding it
  repairs the one missing shard [4.233,4.237]. [Exact receipt](third-stall.json)

None is a gap of the classical spectrum.

The new entries and exact finite-level projector certify distance
strictly less than 10⁻¹² on [4.1828349,4.1828357] and on
[4.236067984,4.236067987], simultaneously for L and M.
The replays used 718 and 12 projected bands at this precision.
Every band uses the same checked input-level graph as #84;
the only mathematical change to the local proof is entry choice.
The local 10⁻¹² **distance** bound is stronger than the global
one, but does not extend outside the two checked windows.

```sh
d=research/2026-12-14-projection-restarts
python3 -B "$d/golden-stall.py" | diff -u "$d/golden-stall.json" -
python3 -B "$d/third-stall.py" | diff -u "$d/third-stall.json" -
python3 -B "$d/local-project.py" > /tmp/berstein-local-projection.jsonl
python3 -B "$d/shard-double.py" > /tmp/berstein-doubled.jsonl
python3 -B "$d/join-shards.py" /tmp/berstein-doubled.jsonl
```

The alternative [shard driver](shard-double.py) restarts on
exact rational boundaries, not rounded output from unrelated
runs. Resource stops or empty advances are recorded as unknown.
The larger cap and sharding change resource allocation only. Individual
shards do not imply a uniform bound unless the exact closed
windows chain to the existing connected inclusion.
