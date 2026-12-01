# A dimension-one construction strictly below the certified β

This is not a connected interval. It is an explicit family below
the #46 exact guard β=(3605320−13996√10)/814203.

Use central word 31113 and two equally oriented outward arms
1212(overline 1323) at the two outer 3s. If their continued-fraction
values are x and y, the two heights are 3+x+f(y) and 3+f(x)+y with
f=F_1113=(2t+7)/(3t+11), hence 0<f′<1; the left height is the larger
exactly when x>y. The symmetric case gives β in Q(√10).

Fix both arms to 1212(1323)^m22, then choose arbitrary independent binary
tails with the first free digit 1 on the left and 2 on the right.
Both arm values are strictly below their symmetric value (the first
changed digit is the next 2 instead of 1 in an odd position), and
the chosen first free digits imply x>y because the common prefix is
even. Both heights approach β uniformly from below as m increases.

The independent radius-eight guard search in `beta_local.py` finds
only two possible 17-symbol rival windows above 4.37367678805 in
the six-ban bulk language. The finite wildcard scan verifies that
these appear only at the two central 3s and that no banned word appears.
It suffices to scan m=5: adding full periods beyond the length of the
windows only repeats periodic interiors, with the interface windows
unchanged. Extra controls m=6..10 pass. The quotient and exact fixed
point also replay in that script. For all large m, the left mark is
higher than the guard and is the Markov maximum. Periodic approximants
cut far inside the free binary tails, so no high site is introduced
near the seams and the same values are in L.

The range 3+x+F_1113(y) is the sum of two smooth Gauss–Cantor cylinders
of dimension >1/2. The [arithmetic-sum theorem](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf#page=6)
and the elementary binary lower pressure in LOCAL-TOPOLOGY give
HD(L∩M∩(β−ε,β))=1 for every ε>0. This rules out an open complementary
interval directly abutting β on the left, not the possibility that β
is a component endpoint with other components accumulating there.
