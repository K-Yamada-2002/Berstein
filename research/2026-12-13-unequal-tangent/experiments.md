# Replay and discovery, 2026-12-13

Base Berstein `4f39a450794141de61783616ee16e940d7f791bb`
([draft #75](https://github.com/K-Yamada-2002/Berstein/pull/75)).
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Use Python 3.10+ with assertions. The projector also needs
a little-endian host, `patch` and C++17 with signed 128-bit
integers. Run from the repository root.

```sh
set -e
here=research/2026-12-13-unequal-tangent
python3 scripts/check_upstream.py
for name in audit small nested; do
  python3 -B "$here/$name.py" | diff -u "$here/$name.json" -
done
python3 -B "$here/project.py" | diff -u "$here/projections.json" -
```

All four calculations passed. [Main argument](README.md) ·
[Independent placements](projection.md) · [Arbitrary depth](nested.md) ·
[Smaller centers](../2026-12-13-splice/nonregular.md#the-smaller-members-of-the-golden-family).
The two distance theorems also use the indicated localization
bounds from the projections. The projections alone supply no
interval inclusion. No Lean verification is claimed.

## How the center was found

The exploratory scan used floating point only to select points
for exact analysis. Start with $[4.1,4.346]$ and empty arms.
For 46 steps split the wider ternary cylinder into three, keeping
unordered arm pairs. Intersect the possible central height with
the lower constraints from every visible 3 using $[5/19,19/24]$
on unseen tails. Sort the endpoints and keep only parts of
the previous range covered by at most six pairs. Cap the list
at 70,000. Remove trailing ones from the remaining arms, extend
by infinite ones, and collect the resulting heights in the
surviving ranges with tolerance $10^{-15}$. Among pairs with
both lengths at most 12 the unusual case was
`111112112 / 1111233`. Other examples included the golden center
and `111112 / 11112`. A similar screen used $[0.025,0.172]$
in the earlier golden coordinates. No numerical exclusion from
these scans is used.

The exact tree for $R$ uses a fresh search from empty arms and
the bracket of radius $10^{-9}$. It retains both orientations.
For $Q_n$ the first scan used a cap of 3,000 nodes or arm length
above $n+16$ at tolerance $10^{-15}$. For $0\le n<3$ it was
inconclusive. For $n=4$ the central constraint alone also hit
a cap. Including rival threes closes that case. The final tests
for $3\le n\le15$ check all pruning inequalities directly.

## Other projection tests

Before fixing the two target windows, use $[0.00275,0.019]$
throughout. Try the 64 ordered pairs from
`11,12,13,21,22,23,32,33` in that order. The first pair alone
advanced throughout the successful tests. A negative exponent
in this log means the symmetric interval from that absolute
exponent onwards.

| Precision denominator | Exponents | Outcome |
|---:|---|---|
| $10^{10}$ | 0, 1, 2, 5, 11, −29 | completed |
| $10^{11}$ | 0, 1, −33 | completed |
| $10^{12}$ | 0, 1, −33 | completed |
| $2\cdot10^{12}$ | 0, 1, −33 | 700,000 band cap, UNKNOWN |

Only the two ranges and 66 projections in the committed driver
are used for the uniform bound. For the nested estimates the first
calculation used all exponents at least 20 with each outer exponent
at least three times the next. Subtracting the first exact reference
value and propagating a coefficient of 0.38 gave the improved
conditions in [nested.md](nested.md). Each depth is finite.

**Next question.** Does the weighted sum $C_R$ contain the entire
test interval? One rigorously excluded subinterval would suffice
for a counterexample. Another direction is to treat the two
arms separately in the [splice criterion](../2026-12-13-splice/README.md)
and try to close the recurrence in the length of the shared word.
