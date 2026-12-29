# Exact order profiles for the four gaps

29 December 2026 UTC. Source `b61b519c83364796d9561f184007d7bcaaa939de`.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local Python 3, times in user + system seconds / CPU limit.
The work reuses the earlier endpoints, with source digests in
[phase.py](phase.py). No data update or new inclusion in the
conjectured interval.

## Discovery

* Examined the rotations and the twelve matrices of
  `313121313111`, and the existing height bounds. A wildcard
  import omitted `matrix` (.03+.02/4), corrected by using
  `from largest import matrix` (.02+.01/4). The trace is 5330,
  the least upper right entry is 1179. All seven nonperiodic
  witnesses have their two tails in the same cyclic class.
* Used `python3 -BS work/phase/early.py` and a variant by
  `sed 's/4\.521039/4.521732/g'` (.06+.01/5 and .06+.01/5).
  At each phase take periodic forward and reversed fractions
  $z,r$ by five repeats on $.3$. For $|m|\le2200$ and integer
  $n$ with $0<d=n+rm\le1$, subtract the intervals with centers
  $(-1)^{j+1}(m/d-z/(1+rz))$ and radii $1/(td^2)$ from
  $[-250,250]$. In each case only one remaining interval met
  the positive half. Sorting the successive values of $g_k$
  and their changes of scale suggested the three marks
  (phases 0 through 12, .01+.01/5). The proof uses overlapping
  holes and the convergent criterion. The sampled ranges
  themselves would give no bound outside the sample.
* With `PYTHONPATH=research/2026-12-28-largest`, used
  `python3 -BS work/phase/candidates.py` to call `survivors`
  on each half through radius 36 with the endpoint brackets
  from the earlier proof. At the 12-second limit the first
  six halves had 1, 7, 1, 1, 1, 4 surviving words, agreeing
  with the witness through at least 34 digits, with the rest
  unknown (11.97+.04). A diagnostic on all convergents with
  $k\le|\mathrm{head}|+18$ in the desired direction cost
  .03+.01/4. The first periodic endpoint uses two fractions of
  denominator 71 at the end of the initial seven digits
  (.02+.01/3).
* A cached variant of `survivors` stopped as soon as all survivors
  matched through the required cuts, bounding the necessary
  denominator by the maximum continuant after two more 4s at
  the preceding round. With `d=research/2026-12-29-phase` and
  `b=work/phase` it used `python3 -BS "$d/start.py"`
  (.11+.02/9) before replacement by the more efficient tree.
  In rank and then left/right order its stopping radii were
  7, 11, 13, 10, 11, 21, 13, 13 and its sufficient orders were
  1148, 1565871, 631431, 15687, 51743, 178338967, 631431, 3481889.
  Comparing earlier near edges to those orders took .04+.02/4.
* A mediant traversal at the two initial denominators,
  `PYTHONPATH="$d" python3 -BS "$b/chase.py"` (.03+.02/7),
  succeeded in every case, retaining just two rectangle
  orientations. Testing earlier near edges scaled by the new
  starting denominator squared (per arm) took .03+.02/4.
  The smallest estimate was above .067. [start.py](start.py)
  checked the finite traversal (.03+.02/4). The first run of
  [chain.py](chain.py) stopped at a comparison (.34+.02/7).
  It used the lower left entry instead of the upper right for
  the new denominator. With the corrected matrix multiplication
  it passed (.47+.01/7).
* The two phases with upper right entry 71 for `31312121` are
  0 and 2 (.03+.01/4). The equalities at the closer cuts of
  lengths 5 and 1 yield the same squared endpoint with
  denominators 15 and 1 (.04+.02/4). A scan of the integer
  form for $|p|\le8q$, $q\le15$ gave exactly two primitive
  equalities (.03+.02/4). The updated chain generation took
  .49+.01/7. Thus 71 was sufficient but far from necessary.
* A first exact traversal by `tree.sweep(i,Q)` at the four
  maximum initial denominators took .06+.02/6. Counting the
  initial full interval, the four step counts were 6, 9, 16, 9.
  The table generator with the additional overlaps took
  .38+.06/6 and evaluation at 200000 took .04+.01/4.
  Inspecting the six growth constants per side using the two
  successive marks at each phase took .03+.02/4. The first
  version of the exact comparison lacked reversed comparison
  for an integer on the left (.04+.02/4). Added it and took
  the two returned coefficients of `order.algebraic`. The
  exact generation took .05+.01/4.

## Final replay

```sh
set -eo pipefail
d=research/2026-12-29-phase
(ulimit -t 7; time python3 -BS "$d/chain.py" | diff - "$d/chain.json")
(ulimit -t 7; time python3 -BS "$d/profile.py" | diff - "$d/profile.json")
(ulimit -t 4; time python3 -BS "$d/limits.py" | diff - "$d/limits.json")
(ulimit -t 55; time python3 -BS "$d/direct.py")
```

All completed. The three generations replayed byte for byte
(.82+.02, .42+.03, .07+.01). The extra traversals in
[profile.py](profile.py) went through $5330^2$ times the
last starting order of each pair, confirming the formula
at all intervening orders. Their node counts, numbers of
stored branch ranges, and numbers of steps after the first
change are in `extra`.

[direct.py](direct.py) checks the form itself at each initial
order, also at 200000 if larger. The rational coordinate $z$
comes from the positive root $p/q-\epsilon h_\epsilon(q,t)/q^2$
in (3) minus $t/2$. At each denominator the two nearest
integers on both sides of both roots suffice by monotonicity
outside and concavity of the absolute product between the roots.
There is at most one unit of floor error since all tested
denominators are smaller than $10^{30}$. Check two extra
integers to allow for this. An initial direct check required
exactly two active equalities even at a periodic witness
(.74+.02/16). At order 200000 for 1L there are nine.
Allowing further equalities on this side gave 14 tests through
200000 (7.32+.02/16). Adding the larger 3R case gave 15 tests,
5,410,068 denominators, no violations (30.68+.08/55).
At each nonperiodic endpoint test only the two expected
equalities were active.

The next question for the target is which features of these
convergent chains are forced at **any** left endpoint, where
the period can be unknown and the two arms can be in different
quadratic fields. A bound on errors for fixed examples cannot
exclude additional gaps.
