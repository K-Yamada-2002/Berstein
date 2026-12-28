# Cut discovery and independent traversal

28 December 2026 UTC. Base `0b173fbd5e2230812c1979d9b09335004c1eab74`.
Strict table first committed at `ad6ea257f4299a2ea3336c61b452e50c2903ddca`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Use Python 3.12.2, standard library. The initial exploratory programs
are local to `work/boundary-fibers` (`w`). The motivation was the
growth of [exclusion trees](../2026-12-28-chamber-pullback/README.md).

## Scratch searches

Use the current [finite test](finite.md) with the following changes.
The geometric cuts used exact integers. Scratch costs used
floating point powers of the lower endpoints from `work/hinge/mid1.in`
on the $2^{-40}$ grid, rounded up to units of $10^{-12}$.
The last angle strip was only visited up to the last integer angle cut
in these pilots. None of these exploratory outputs is used as a proof.

```sh
# k=0,2,6
python3 -BS "$w/events.py" "$k"
# script, exponent, expansions, nodes per first fork and stride as below
python3 -BS "$w/$script.py" "$exponent" "$expansions" "$nodes" 0 200 "$stride"
```

`events` took each pair of distinct digits and required $k$ additional
one-digit steps, alternating the two branches. Counts of
$(i,j,e,d_1,d_2)$ and clipped pieces were 339/3,837, 336/6,213,
336/14,298. CPU 3.15, 4.84, 11.79 s (limits 22, 26, 42).
The following runs used all nonempty child subsets and expanded
the largest weight first. Root numbers are $20i+2j+e$.
Selection `S` means stride 17. Use stride 1 for `all`.
Explicit root lists ignored the stride. `P` = 6,10,16,22,30,83,170,
`Q` = 16,22,30,170, `R` = 16,22,30,
`T` = 6,10,16,22,30,38,83,110,170.
Unresolved counts include all resource failures. CPU times are in
seconds and rounded.

|Log|Script|Exponent|Expansions, nodes|Roots|Forks|Unresolved|CPU / limit|
|:--|:--|--:|:--|:--|--:|--:|--:|
|d0|depth|.35|19,900|S|198|1|.55/23|
|d1|depth|.32|35,2600|all|3899|0|12.90/34|
|d2|depth|.225|70,4500|S|198|0|2.52/23|
|d3|depth|.20|80,6200|all|3899|30|124.45/179|
|d4|depth2|.20|76,3000|S|198|3|4.28/23|
|d5|depth3|.20|80,3100|S|198|12|12.18/23|
|d6|depth4|.20|80,6100|S|198|0|4.25/23|
|d7|depth6|.20|110,43000|P|201|3|33.53/82|
|d8|depth7|.20|90,4200|Q|135|4|8.47/25|
|d9|depth8|.20|110,24000|R|76|3|15.97/47|
|d10|depth|.22|105,45000|all|3899|10|160.04/211|
|d11|depth9|.20|90,15000|22|24|1|3.54/13|
|d12|depth10|.22|120,12500|22|24|1|2.90/14|
|d13|depth11|.20|80,6500|T|253|2|8.03/43|
|d14|depth13|.20|90,22000|T|253|1|13.52/43|
|d15|depth16|.20|95,13000|all|through 166|at least 18|181.16/181|
|d16|depth17|.22|91,50000|all|3899|4|133.86/191|
|d17|depth18|.20|92,10900|all|3899|12|145.49/174|

The `d15` log ended during root 166 at the CPU limit.
`plan.py` used approximate normalized chart spans instead of raw
denominators in `depth2` and tried retaining a parent at a new fork
in `depth3`. `pref.py` subtracted additional table entrances at the
root through total length 2 for `d6` or 4 for `d8` (an initial
newline escape error in script generation was corrected). `d7`
simply increased the limits on selected roots. `loose.py` generated
`groups` and `depth8` to merge angle strips having identical masks
after discarding bands missing the whole polytope.
`profd.py` and `depth10` traced the high-cost trees near the
exchange symmetry $Q/(P+Q)=1/2$ for two copies of state 1.

`potential.py` used a product of per-state factors 1.14 on 1,5,9
and 1 elsewhere. `bilateral.py` used a joint factor at $e=0$,
1.24 for both in 1,5,9 and 1.05 for both in 0,8.
`extend.py` used 1.30 and 1.25 instead and extended the potential
backwards on singleton transitions with upward steps of .0001
until stable. `d16` tried 1.18 and 1.02 without extension, leaving
four unresolved cases with state 7. `d17` used 1.23 and 1.05 with
7 added to the first set. The final exact calculation uses the
`d16` factors and adds 7.

## Exact replays

Run the [five commands](README.md#replay). The renewed strict
table tests passed (7.64 CPU s with 32 s limit and 64.05 s with
180 s limit). The primary cut test completed in 82.56 CPU s under
210 s with the [saved result](result.json). Its separate assertion
limits were 104 expansions and 85,000 cases per first fork.
The height test returned `6 sqrt(1495)/53 8 2`.

[The audit](audit.py) shares the exact one-step price calculations
and table data. It uses affine half-spaces, recomputation of
intersections of three planes, child transformations via evaluations
at four points and binary angle splitting, using the other
[geometric implementation](../2026-12-28-projective/planes.py).
The subset recursion takes omit/left order/right order separately
for each digit. The nine numerical statistics match exactly.
CPU 183.29 s under 610 s, internal limits below 110 and 100,000.
This is a second traversal of the cut, not an independent proof of
all its inputs. The next question is whether one can bound disjoint
near-contacts strictly below the arm dimension in a shift keeping
all positions below 4.1.
