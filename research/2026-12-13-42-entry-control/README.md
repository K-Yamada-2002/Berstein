# Exact entry location for the five-digit grid at 4.2

For the three bans 131, 32313, 31323, the equation of central value
21/5+e after the two outward words 11 / 11 is the bilinear matrix
J-5e (1,2)^T(1,2), with J=[[4,3],[3,-4]]. The initial grid label pair
(2,2) and bin 0 has p=1/2 but a=-34632/2329463 at e=0, outside
the cap 189/32768. The cap fails throughout [-0.001,0.001].
This is a failure of this chart, not of the underlying equation.

Append the matched return 2111 / 1112 and transform the new equation
in the integer maps of the grid. In the larger-side-first convention
the entire interval e in
[-260607364/550540646256315, 1786918764/688189769825855] is then
in label pair (0,2), sign +1, weight bin 0, target atom 253.
The closed-polytope inequalities are affine after clearing the
positive common denominator. The exact replay checks both ends
and the center. It does not check any later successor or prove that
this cell belongs to a closed family.

```sh
python3 -B research/2026-12-13-42-entry-control/check-entry.py
```
