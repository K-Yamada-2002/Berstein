# Two exact model stalls and local restarts

The whole-range 10⁻¹¹ distance bound is already on main (#84).
At the next precision the fixed input menu misses actual ranges
in its **own** sets of usable sums, not just in its table search.

- Near 4.182835296088381, #84 identifies an exact model hole and
  supplies a new guarded entry, 1321/2232.
- Near 4.236067985435550298, about 7.94×10⁻⁹ above 2+√5, all 30
  old one-ban entry pairs miss the exact closed interval
  [t+2⁻⁴⁷,t+2⁻³⁸], with t=3+347922207413259/2⁴⁸. The outer
  exclusion uses 302 rational full-tail visits with no undecided
  leaf. The new longer guarded entry contains a spectral point
  strictly inside that window by the same checked pad, center
  and subsequence construction. See [exact receipt](golden-stall.json).
  Neither model hole is a gap of the classical spectrum.

The new entries and exact finite-level projector certify distance
strictly less than 10⁻¹² on [4.1828349,4.1828357] and on
[4.236067984,4.236067987], simultaneously for L and M.
The replays used 718 and 12 projected bands at this precision.
Every band uses the same checked input-level graph as #84;
the only mathematical change to the local proof is entry choice.
The high-precision windows do not by themselves improve
the bound over the whole conjectured interval, and are not
interval inclusions.

```sh
d=research/2026-12-14-projection-restarts
python3 -B "$d/golden-stall.py" | diff -u "$d/golden-stall.json" -
python3 -B "$d/local-project.py" > /tmp/berstein-local-projection.jsonl
```

The alternative [shard driver](shard-double.py) restarts on
exact rational boundaries, not rounded output from unrelated
runs. Resource stops or empty advances are recorded as unknown.
Its larger cap changes resource allocation only. Individual
shards do not imply a uniform bound unless the exact closed
windows chain to the existing connected inclusion.
