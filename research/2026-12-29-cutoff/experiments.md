# Finite cutoff work log

29 December 2026 UTC. Base `61ce2fe527af901b98ab42e375b3ee9eb2d1b012`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
All commands from the repository root on one local machine.
The conclusions about rates, exact local images, and dimensions
are mathematical arguments for review. This work adds no
interval of either spectrum to the registry.

## Continuation after a repeated period

One exploratory comparison during the proof of [the fixed graph
bound](fixed.md) checked the previously used separator tails.
The following replay includes all four cap choices for each past.

```sh
(ulimit -t 5;time python3 -BS - <<'PY'
import runpy
v=runpy.run_path("research/2026-12-28-crossings/cuts.py")
for w,d in zip(("113231","231113","3313","2313"),"2121"):
    p=(5*w)[-20:]
    print(w,d,[v['excluded'](p+d,v['F'](t)) for t in ("4.10","4.1255","4.127328","4.31136")])
    print([round(float(v['cap'](p,*r)),9) for r in
        (("","231113","2"),("","113231","1132"),("2132","113231","1132"),("","3313","3"))])
PY
)
```

Completed, 0.03 user and 0.01 system seconds, also on replay.
For the first three rows the last test alone returned false.
The fourth row returned true throughout. The four approximate
upper bounds in each row in the replay were

```text
4.079215611 4.079215611 4.125180185 4.074019285
4.079215611 4.079215611 4.084731682 4.074019285
4.081029325 4.079215611 4.083857637 4.074019285
4.081126246 4.079215611 4.083810992 4.074065930
```

These are diagnostics with particular pasts. A false exclusion
test does not certify an admissible continuation. The proof
uses the earlier uniform graph lemma. A separator between the
endpoint and the finite approximation could coincide with the
endpoint. Delaying the departure by an even multiple of the
period and separating the two departures gives strictness
even in that case. This controls components disconnected
from the endpoint too.

## Farey rectangles

```sh
set -eo pipefail
a=research/2026-12-28-largest
arc=research/2026-12-29-cutoff
arw=work/cutoff
mkdir -p "$arw"
(ulimit -t 7; time python3 -BS "$arc/check.py" > "$arw/check.json")
cmp "$arw/check.json" "$arc/check.json"
(ulimit -t 8; time python3 -BS "$a/order.py" --dump | cmp - "$a/order.json")
(ulimit -t 8; time python3 -BS "$arc/check.py" | diff - "$arc/check.json")
```

Completed. Generation used 3.91 user and 0.02 system seconds.
Both earlier endpoint order and new table replayed exactly
(0.35 plus 0.01 and 3.94 plus 0.02 seconds respectively).
SHA-256 of [the new table](check.json) is
`561178cb55e87f5834e506f697edd39f465e847e2c96d6b91564037ee2111ed0`.

* At orders 1, 2, 3, 5, 8, 13, 21 and 34 we used
  $t=4+j/97$, $1\le j\le53$, $x=i/97$, $0\le i<97$.
  The roots are $x,x-t$. The direct integer product test
  and the two rational-hole tests agreed on 41,128 cases,
  with 3,425 acceptances. The nearest integers on each side of
  each root suffice since the absolute product between consecutive
  roots is concave there, and is monotone on either exterior ray.
* At the same heights, for central digits 3 and 4 and each
  unordered pair of nonempty trimmed Farey intervals, we checked
  the sum inequalities. Of 506,890 tests, 1,167 passed. Each
  of the 790 distinct successful order, digit and rectangle
  choices gave a consecutive run on the grid. The radical
  enclosures at scale $10^{-51}$ decided all comparisons.
  The entire-interval assertion including arbitrary extra clamps
  is proved in [the Farey argument](farey.md).

## Remaining question

Can one exclude the one-arm behavior on the target interval,
or give a uniform lower estimate for the length of accepted
sets near every possible accumulation point that contradicts
[(17)](counts.md)? The constants in the fixed-gap upper bounds
do not provide that uniformity. In particular the earlier
order-200000 experiment is still a bounded test.
