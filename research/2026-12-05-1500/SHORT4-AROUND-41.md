# Four short words near 4.1: weaker constraints, same bulk bound

This is a new guarded model, not an interval inclusion until a fixed successor
mask closes. Keep 131 and 313, but replace the two unconditional bans 213 and
312 by 2132 and 2312. The new language includes the old. The exact number
of legal length-22 words goes from 2,237,597,552 to 4,961,164,209. This count
measures neither physical thickness nor interval coverage.

## A short all-position argument

In the ternary language all continued-fraction tails lie in [1/4,4/5];
one application improves the lower bound to 5/19, so the next application
improves the upper bound to 19/24.
The fixed outward roots are 12122 / 2122 around a marked 3, so every other 3
is at least distance 3 from it. A local test involving at most two digits
on either side of such a rival never runs across the mark. Positions with
digits 1 or 2 are at most 18/5.

At an unmarked 3:

- Two neighboring 1s are forbidden by 131. If both neighbors are at least 2,
  the height is at most 3 + 8/9.
- If the neighbors are 1 and 2, then on the side of the 1 the next digit
  must be 1 again. A 3 would create 313; a 2 would create 2132 or 2312 depending
  on orientation. The two tails are at most [0;1,1,4/5] = 9/14 and 4/9,
  giving 515/126.
- If the neighbors are 1 and 3, the two tails are at most 19/24 and 4/13.
  This gives 1279/312 = 4.099358974… < 4.09999.

Hence the root has a uniform all-position noncentral bound immediately below
the desired band. The separate exact global periodic calculation finds the
sharper bulk height 4√26/5, just as for the old four words. The width-based
Fraction and directed-integer finite-window checks are independent controls.
For a one-sided Lagrange construction, pad by 3 after live suffix 213, by 1
after 231, and by nothing otherwise, with four 2s between successive blocks.
All 100 ordered suffix pairs were checked.

## Reproduction and scope

The two-word census starts at {131,313} and examines possible extra bans of
length 2–4 compatible with the specified finite roots. An exact above-threshold
periodic witness excludes every candidate pair absent from its factors.
This reduces the full finite list to 32 exact background rechecks; 25 models
pass the all-position threshold in this test. The highlighted pair is the
most permissive by the measured length-22 count. It is symmetric, so no extra
orientation engineering is needed for this particular model.

The binary-only alternative with one marked 3 and no other 3 has a valid
physical entry close to 4.1, but its pure binary atlas empties after complete
round pruning, with both the four- and six-digit extension menus. An independent
directed outer midpoint test also empties both 575,488-row families. That limits
the fixed ratio/shape grid and common-band proof grammar. It does not prove
a gap in the true binary Cantor sum, nor does it exclude other arithmetic
sum constructions near 4.1.
