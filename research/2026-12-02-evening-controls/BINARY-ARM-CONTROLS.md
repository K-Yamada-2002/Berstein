# Binary arms around 4.12: exact slits, not classical gaps

Let C2 consist of tails with digits 1 and 2. A bi-infinite word
formed by two such arms and one marked 3 has all other Perron heights
at most 2 + 2(19/24) < 4. In this range every element of 3+C2+C2 lies in
M, and lies in L by joining longer marked blocks with a growing
binary separator. Conversely this very simple construction can give
only points of 3+C2+C2.

The exact height 103/25 is attained by two purely binary arms:

| arm | preperiod | period |
| --- | --- | --- |
| left | 121212111111212 | 12111111212 |
| right | 211212121111112 | 12121111112 |

In fact the fibre at this rational contains a positive-dimensional
binary subfamily. With starting outward prefixes
1222221212211222121121 and 22212221121211112211211, either append
(1121121,1211211) or append (2211,1122) at every later round. In the
remaining tail coordinates the bilinear equation has matrix
[[5,-26],[25,-5]], up to sign. The first pair preserves this matrix
up to minus sign and the second preserves it exactly. Direct integer
matrix multiplication has checked the initial transport and both
return identities. The equation has a root in [1/3,3/4]^2 by two
opposite corner signs. Applying any finite sequence of returns to
that point preserves the equation, and the two coordinate cylinders
shrink. The two left words start on different digits, so infinite
binary choices yield distinct tails. The derivative lower bounds
16/(3c+4d)^2 on the two return cylinders imply strictly positive
Hausdorff dimension; no interval of different heights follows.

Similarly at 21/5, start with 11/11 and alternate arbitrarily between
(1112,2111) and (2111,1112). The matrix [[4,3],[3,-4]] is unchanged.
The same argument gives uncountably many binary representations.

Nevertheless the binary model excludes the exact closed slits
[4.120021,4.120026], [4.119999538,4.119999540] and [4.12005,4.12010].
Both Fraction and BigInt branch and bound independently dispose of
every rectangle. The exact maximal gaps in this *restricted sumset*
are computed independently of the candidate table in
binary-exact-endpoints.mjs by arithmetic in Q(sqrt(3)). In particular
the much larger one containing 4.18 has ends
(56-sqrt(3))/13 and (114+14sqrt(3))/33. The four maximal gap records
give explicit paired prefix/period extrema. Such gaps do not exclude
other ternary Markov constructions.

The first and third smaller slits actually contain exact classical
L and M points: e.g. 6419/1558 and 1784/433, respectively.
The archived lasso roots, primitive-quadratic branch check and radius-32
all-position/seam check apply to each witness. They use 3 away from
the marked site. We do not claim an interval within either slit.

For comparison, the simple eight-state search with ban 3 reaches an
empty bitmap after ten rounds with the stated 32-atom/depth-4 setup.
That is a failure of this numerical certificate template, not a
proof that every interval is absent even in the binary sumset.
