# Splice experiments, 2026-12-13

Base Berstein `4f39a450794141de61783616ee16e940d7f791bb`
([draft #75](https://github.com/K-Yamada-2002/Berstein/pull/75)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.

From the root with assertions, Python 3.10+ and C++17 with
signed 128-bit integers, run

```sh
here=research/2026-12-13-splice
python3 -B "$here/run.py" | diff -u "$here/verification.json" -
```

The [proof](README.md) uses only the earlier entry and guard
checks. It needs neither the large fixed masks nor a projection
table. The check passed over both closed ranges with 4,100,718
advances. For the [small golden centers](nonregular.md) see the
[separate replay](../2026-12-13-unequal-tangent/experiments.md).

For discovery, vary `COMMON` in Python and `common` in C++
together. In the first version, stop after the first advancing
entry and omit the remainder check. At scale $2^{54}$ an initial
trial with 12 shared arm digits reached both ends. The denominator
cap needed for that scale stopped the longer trials. At scale
$2^{48}$ the results were as follows.

| Common arm digits | Five bans | One ban |
|---:|---:|---:|
| 15 | 13,445 | 8,071 |
| 17 | 61,202 | 37,351 |
| 19 | 302,578 | 184,707 |
| 21 | 1,524,804 | 934,961 |
| 22, final code | 2,078,027 | 2,022,691 |

Initial resource limits on the arena and the number of advances
interrupted longer trials, including 23 arm digits. Keeping the
stems while clearing the cache at 220,000 nodes allowed the
21-digit run. At 22 digits, branches reaching a denominator of
$2^{28}$ are skipped. Keep searching other roots until a step
exceeds $2^{48}/50000000$ or the list ends. The final run used
fewer than 300 visits per root per step, with a limit of 2,400,
at most ten additional digits and 3,200,000 advances per range.

Experiments asking for a fixed margin of 28,148, 282, 3 or 1
units at scale $2^{48}$ on both comparisons stalled, successively
near 4.100003816, 4.101406064, 4.124831491 and 4.283086179.
All are **UNKNOWN** at those margins. The final version checks
the smaller positive margin directly from the integer remainders.
The initial 12-digit test was exploratory. Only the final 22-digit
calculation is used for the theorem.

**Next question.** Can the two mixed witnesses be chosen anew
after each extension, preserving the strict comparison on a
whole derivative-ratio bin? A closed recurrence that grows the
length of the common block without bound would give the third
condition in the criterion. The present proof verifies one
finite length.
