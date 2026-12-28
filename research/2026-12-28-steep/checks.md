# Parameters and verification

All work here was local and bounded on 28 December 2026 UTC,
from `14463e2d61da4e478dee9f3e724f7e512ad4f987`.
No submodule changes. CPython 3.12.2, one process per check.
The integer checks use only the standard library. Run at the
repository root with assertions enabled.

```sh
set -e
d=research/2026-12-28-steep
out=$(mktemp -d)
(ulimit -t 25; python3 -BS "$d/check.py" > "$out/first")
cmp "$out/first" "$d/verification.json"
(ulimit -t 48; python3 -BS "$d/independent.py" > "$out/second")
cmp "$out/second" "$d/inspection.json"
(ulimit -t 13; python3 -BS "$d/controls.py")
```

* [targets.txt](targets.txt) gives $q,s_*,D_*$, the first
  replay's history threshold, then both outward entrances
  or two dashes for an upper paired test. Decimal entries
  are exact rationals. Both scripts verify the set of reduced
  rationals independently and check the sign relative to 1.
* [check.py](check.py) builds the bans, paths, histories and
  directed integer vectors for [verification.json](verification.json).
  Radius 4 throughout. The paired state budget is 45,000 before
  trimming, followed by 150,000 with histories and at most
  701 vector tests. The largest enriched single and paired
  graphs had 294 and 2,572 vertices. For the paired lower
  tests all retained single states can reach a loop on 2
  within six steps.
* [independent.py](independent.py) reads proposed parameters,
  bans and entrances. It does not use any computed graph,
  vector, guard value or slack. It recomputes
  [inspection.json](inspection.json) using exhaustive lower
  windows, another word machine and side rule, a bilinear
  residual, and a one-sided denominator product. Limits
  60,000 base paired states, 95,000 with histories, 512
  vector tests. Maxima with histories 442 and 2,542.
  At $9/2$ there are live paired paths with **both** central
  digits 3 and 4 in the necessary outer approximation.
* Both replays completed and reproduced their files byte
  for byte. The final replays used 3.80 and 2.35 user CPU
  seconds respectively. [controls.py](controls.py) took
  0.60 user seconds. It first verifies the two original rows,
  then checks rejection of a spurious necessary ban,
  insufficient bans for safety, a short entrance, and
  two exaggerated pressure claims (single upper $1/2$,
  paired lower $9/10$ at $37/9$). An iteration failure
  in a pressure test would only mean the test did not
  certify that claim.

## Exploratory runs

The disposable search drivers were in `work/steep`.
These are development commands and settings for avoiding
duplicate searches. Only the independent integer replays
above enter the proof. For the NumPy 2.5.1 screening runs
each of `OPENBLAS_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`
and `OMP_NUM_THREADS` was 1. Degree-four local approximations
and floating pressure searches supplied candidate bounds.

```sh
cd work/steep
points="9/2 13/3 17/4 21/5 22/5 25/6 29/7 30/7 31/7 33/8 35/8 37/9 38/9 40/9 41/10 43/10"
# In a shell with field splitting, e.g. sh
python3 -B initial.py 4 $points
python3 -B enter.py 4 $points
python3 -B initial.py 6 33/8 17/4 9/2 40/9 35/8 31/7 29/7
python3 -B upper.py 4 33/8 17/4 9/2
```

All four completed within CPU caps of 34, 34, 40 and 38 seconds
(0.57, 0.52, 0.67 and 0.13 user seconds respectively).
The integer pilot `python3 -BS test.py` used 45.49 user
seconds under a 65 second cap. At $33/8$ the all-state
lower test with $(.6553,.3099,32)$ failed to keep a positive
vector. At $41/10$ and $43/10$ the trials
$(.649,.248,18)$ and $(.681,.319,18)$ had no complete
certificate in the iteration budget. The follow-up
`python3 -BS faster.py` under 32 seconds still failed at
$33/8$ with $(19/29,.31,32)$ on the unrestricted lower
graph. `python3 -BS fix33.py` with history 20 retained
only vertices admitting an exit, passing radii 4, 5 and 6
(0.36 user seconds, cap 20). The revised pilot with current
targets passed throughout (3.69 user seconds, cap 39).
These incompletions concern particular vector tests only.
