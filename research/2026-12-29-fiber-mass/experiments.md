# Scope and finite checks

2026-12-29 UTC. Base `baad68996522cb89855b933bcc5919283b611f3f`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The analytic argument uses the open and periodic convergence
results and the order cutoff in this branch. There is no
finite test of a derivative, the size of an exceptional set,
or a limiting measure here.

```sh
m=research/2026-12-29-fiber-mass
p=research/2026-12-29-survivors
(ulimit -t 15;time python3 -BS "$m/check.py" | cmp - "$m/check.json")
python3 -BS - "$p" "$m" <<'PY'
import sys, json, pathlib
sys.path.insert(0,sys.argv[1])
from sample import sample,F
a=json.loads((pathlib.Path(sys.argv[2])/'check.json').read_bytes())
for d in a['cases']:
    t,N=F(d['t']),d['N']
    if t>=F('4.31'):continue
    q=sample(t,N)
    u,v=d['length']; G=a['grid']
    assert u*q['grid']<=G*q['upper'] and v*q['grid']>=G*q['lower']
PY
```

[check.py](check.py) uses the open intervals at every reduced
rational of denominator at most $N$ on $[0,1]$. Rounding at
scale $10^{-36}$ gives two versions, inner and outer, for
the complement, up to points of length zero. Intersect
each with its reflection in the target line. Check the
stops at denominator $H=4,8,16$ (scales $H^{-2}$) on both
ends of each surviving interval and both arms. Agreement
means the whole interior has that pair of prefixes, since
each cylinder is an interval. Check the local coordinate
formula and the denominator implication in (10) on the
endpoints. Compare the total lengths and the individual
cylinder contributions. For $t=4.1,4.3$ also compare total
lengths with [the independent Farey recursion](../2026-12-29-survivors/sample.py).

The [output](check.json) records total length bounds in grid
units. Each row of `cylinders` gives $H$, the number of pairs
of positive finite length, and lower and upper bounds in units
$10^{-12}$ for the sum of squares of the normalized lengths
at **this finite order**. No assertion of an infinite second
moment estimate is needed for (8). For instance at $4.311$
the three counts were $4,12,26$ at both orders 320 and 480,
at $4.1$ they were $4,6,10$. Coincident counts do not prove
survival to all orders.

The first run stopped on an overly tight bound of one grid
unit for the width of the squared sum enclosure (.13+.02/15
CPU seconds). With two equal positive entries the exact
probabilities are $1/2,1/2$, and rounding from both sides
at this grid point gives width two. Allowed two units,
retaining directed rounding. Completed 1.70+.03/15.
SHA-256 `87dd0600ab04983a4c2b228d81ed2a9486c72ca5d38bcc687b2934b9ad698900`.
All four independent comparisons passed (.02+.01/8).

The next analytic question is how the first close returns
to the maximum are distributed under the fiber probability.
The pointwise estimates here concern heights outside a small
exceptional set and do not supply a uniform positivity test
on an interval.
