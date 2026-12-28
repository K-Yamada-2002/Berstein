# Exact verification and experiments

28 December 2026 UTC. Discovery started at
`b71f96352cbd7d58022f2f87efef59a9f05680fd`, proof and verification
based on `aa4ecfb29bb6154f6c8b38a5a4ac1d3b3dccfdd2`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local Python 3.12.2, standard library, assertions required.

## Exact runs

The previous [chart](../2026-12-28-double/pair.py) now takes
optional factor data, affine numerator and state budget, and
retains the graph before source trimming. The [product comparison](../2026-12-28-double/check.py)
takes an optional state budget. Defaults unchanged. A budget
overrun stops the proof. The earlier output with defaults was
reproduced byte for byte.

```sh
set -eo pipefail
v=work/double-430
d=research/2026-12-28-double-430
p=research/2026-12-28-double
mkdir -p "$v"
(ulimit -t 12; time python3 -BS "$p/check.py" > "$v/old.json")
cmp "$p/replay.json" "$v/old.json"
(ulimit -t 24; time python3 -BS "$d/gap.py" > "$v/gap.json")
(ulimit -t 30; time python3 -BS "$d/arms.py" > "$v/arms.json")
cmp "$d/gap.json" "$v/gap.json"
cmp "$d/arms.json" "$v/arms.json"
(ulimit -t 15; time python3 -X dev -BS "$p/check.py" > "$v/old2.json")
(ulimit -t 31; time PYTHONHASHSEED=57 python3 -X dev -BS "$d/gap.py" > "$v/check-gap.json")
(ulimit -t 21; time PYTHONHASHSEED=137 python3 -X dev -BS "$d/arms.py" > "$v/check-arms.json")
cmp "$p/replay.json" "$v/old2.json"
cmp "$d/gap.json" "$v/check-gap.json"
cmp "$d/arms.json" "$v/check-arms.json"
shasum -a 256 "$d/arms.json" "$d/gap.json" "$p/replay.json"
```

All exit zero. CPU seconds for the first three runs were
2.01 + 0.02, 8.31 + 0.05 and 3.36 + 0.06. The first was
before parameterizing the product budget. With both changes
present the three development-mode runs took 2.53 + 0.03,
10.29 + 0.06 and 3.99 + 0.04. The checks use the same
implementations in both runs.

* [Arms](arms.json) `4d85a9908dfeb0ffbc68e013c21984077344f4336f86b3b3ec2642a10b7889d8`
* [Gap](gap.json) `666f40823561792f4f235bbf1bdb6e3b1ebde7979bc156ef4a56eb5c8082f02b`
* [Previous result](../2026-12-28-double/replay.json) `5c1d3f559217b6bc6e3c0e1741bf876e4cd418725c08412d079df27fd63560db`

## Discovery notes

All names below are transient prototypes under `work/double-430`.
They used an explicit derived copy of the previous paired chart
with an 80,000 vertex budget, numerator 13, and its list replaced
for $4.3$ by the 137 necessary factors. The $4.1$ mixed test
used numerator 11 and the original list. Invocation form was
`python3 -BS "$v/$name.py" $args`, including standard input
versions of short probes. Numerical sorting was used only in
discovery.

| Probe | Arguments | CPU cap, seconds | Result |
|---|---|---:|---|
| Graph counts | $4.3$, affine and all roots | 15 | 4,794 vertices on bi-infinite paths for both |
| `probe` | $4.3$, then $4.30002$ | 15 each | same candidate lower endpoint |
| `targets` | $4.30012,4.3003,4.3007$ | 24 | 28,104,175 unresolved portions |
| `targets` | $4.3000523,4.300053$ | 15 | 4 and 8 portions |
| `combo` | final 57 bans | 22 | lifted the greedy tails, both loops and product |
| `seed` | $4.3$ | 12 | entrance after 25 steps |
| `match` | 57 bans | 10 | four offsets and matrices |
| `guard` | $4.3,4.1$ separately | 14,12 | mixed competitor candidates |
| `cutoff` | $4.1,4.3$ separately | 12,20 | 80,000 budget interrupted the first, loose hulls in the second |
| `compact` | $4.1,4.3$ | 12,15 | determinized greedy spans |
| `near` | $4.1,4.3$ | 9,12 | identified the failed raw left endpoint at $4.3$ |
| `peak`, `diff` | $4.3$ | 18,12 | two additional factors suffice, tiny strict difference |
| `exits` | both final periods | 4 | phase zero allows both exits |

The two exact scripts replace these trials. The first checks
the classifications of paths, matrix identities, endpoints and
recovery of the old language. The second checks all needed
noncentral upper bounds, exact extreme pairs, the two gaps for
each restricted problem and the exits. The two pressure estimates
and the [local dimension identity](dimension.md) require the
analytical arguments, including the cited external theorem.
No Lean proof is claimed here. The determinant-100 result
does not decide membership for ordinary levels in either gap.
