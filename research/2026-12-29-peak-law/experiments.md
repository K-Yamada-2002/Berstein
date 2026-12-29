# Finite identities and scope

2026-12-29 UTC. Base `ef343cf6c8cdfdc154b2e86b285d792cfd75e532`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The argument builds on the [period estimates](../2026-12-28-periods/README.md),
[the site comparison](../2026-12-28-ceiling/README.md) and
[the proposed fiber theorem](../2026-12-29-fiber-mass/README.md).
It does not assume a probabilistic model of randomly chosen
digits in place of the actual sublevel. In particular, the
condition that the largest height occurs at site zero is
retained in the original measure throughout.

```sh
d=research/2026-12-29-peak-law
(ulimit -t 7;time python3 -BS "$d/check.py" | cmp - "$d/check.json")
```

[check.py](check.py) enumerates the 6,561 ternary words of
length 8 for each window radius 1 and 2, using all 9 split
locations. For heights evaluated with terminal 0 it counts
values in $[4.08,4.32)$ and $[4.32,4.5)$. Compare counting
on the entire word and using just the partial counts and
the last $2l$ digits from the read segment. The two
59,049-case checks agree. The maximum observed numbers
of distinct records are 41 and 267.

Separately take a word of length 5, a terminal fraction
$2/7$ or $3/5$, and an opposite fraction $7/19$ or
$5/7$. For central 3 and cut height in $(4,4.39)$ check
the signed identities for all five sites and both choices
of orientation. All 4,400 tests passed, 652 in the band
$1\le |F|\le 11/10$. These finite words need not have
a maximum at zero. The rational tests are algebraic.

[Output](check.json) SHA-256
`284fad787108c8b996b6dd3605a710c1866b7281cfdeff904f71a40e657d85df`.
Generation .18+.02/7 and replay .18+.01/7 in user plus system
CPU seconds. No finite check of convergence to a limiting
distribution or of positivity at a particular height is
claimed. The behavior of the process at a prescribed height
where the limiting length measure has zero mass, in particular
4.1, remains open for this method.
