# Localized exclusions in projective coordinates

28 December 2026 UTC, base `e239700d2ec1c969a2eeb56bb4d05e23f3f6b215`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged. This is
a bounded numerical trial following the [rectangular blocks](../2026-12-28-rectangles/README.md).
We use the same four-state input `one1` and seed `ro`, which is a sample mask.
No spectral inclusion or proof of an obstruction resulted.

## Procedure

At a failed centroid $(q,g,z)$ pursue child hulls up to total
depth 12 by splitting the physically wider side. If none survives,
use the two independently sloping faces from the nearest lower
and upper projected endpoints encountered. Otherwise estimate
the extreme slopes $Y-X$ from the surviving hull centers, rounding
to multiples of $1/64$. Above a spread of .015 use the intersection
of two strips with these slopes. Otherwise take a single strip from
the narrowest hull. For slope $r$ take $X,Y$ so that $Y-X=r$
and $z=(1-q)X+qY+gXY$. Make the two faces by shifting both
$X,Y$ by the same amount. Shift out by $.125/D$ plus half the
corresponding maximal violation on the current vertices, with
the added term capped at $.5/D$. With two independent faces use
only $.125/D$.

`facets` preclips a row by its existing exclusions. At a prospective
child it chooses a side excluding the centroid from each hole and
includes the side constraints in the splitting cost. `child`
instead pulls back the intersections of child holes with the
otherwise successful part and asks for new moves there. It counts
the pulled-back fragments with coefficient 1.28 when choosing a
move. It tests parent holes lazily. All comparisons here are
in double precision. Both procedures may give up at the work,
vertex or fragment caps.

## Local commands

`build.py` inserts `edges.hpp` and `facets.hpp` into the previous
`sweep.cpp`. `child.py` also uses `child.hpp`. The latter generator
initially stopped at its substitution check due to an escaped
newline pattern. Corrected builds with GCC 14.2 C++17 took
1.55 + .36 and 1.88 + .30 CPU seconds (limit 25).

```sh
b=work/facets
python3 -BS "$b/build.py"
python3 -BS "$b/child.py"
for x in facets child; do
  "$CXX" -std=c++17 -O3 "$b/$x.cpp" -o "$b/$x"
done
(ulimit -t "$cap"
 time TRIAL=0 FIRST=2 CHUNK=2 WORK=4400 HIGH=12 LIGHT=1 BY="$stride" EAGER="$eager" \
    "$b/$x" work/hinge/one1.in 40 1.83 640 9 "$rounds" "$floor" "$b/$name" \
    work/rectangles/ro > "$b/$name.log")
```

|Name|Executable|Stride, eager|Rounds, floor|CPU / limit|Result|
|---|---|---|---|---|---|
|f0|facets|5 1|7 .75|.62 / 29|on round 4 no changes to the 256 sampled rows, 3,214 cuts stored|
|f1|facets|1 1|14 .79|72.10 / 72|exit 152, 11, 142, 318, 432 rows unknown|
|ch1|child|5 0|6 .75|.64 / 22|on round 4 no changes to the 256 sampled rows, 3,182 cuts stored|
|ch2|child|1 0|9 .75|76.05 / 76|exit 152, 0, 55, 214, 388, 515 rows unknown|

The two sampled tests each retained about .996973 at the reporting
points. Their child menus still used untested rows. In `ch2`,
of 24,738 first-round cuts only 917 had no surviving hull at the
test depth. In round 5 the numbers were 31,195 and 0. This suggests
testing whether these latter holes can be avoided by deeper moves
without cutting across neighboring points. Neither reporting
fractions nor the numerical cuts certify a recurrent region.
