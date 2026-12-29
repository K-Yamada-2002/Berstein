# The physical depth-ten obstruction persists on a height interval

This supplements the guarded rational F4 example in the [physical-return package](../2026-12-29-first-physical-return/README.md) (same fixed, unclosed donor, same binary root stems). Let

    T = 34467149273567943708177674998985997495703 / 8036541527101558008739578908589037822206.
    e = 1 / 1000000000000.

For **every** height in the nondegenerate closed interval [T-e,T+e], with outward stems `122122121 / 1122212111`, the same source atom (row 5311, atom 55) and strict noncentral guard apply. None of its 3,879,918 legal pairs of total length at most ten enters the frozen donor. The same legal length-eleven move `13313 / 211113` into states 6,8 enters row 4041, band [62,63]/64 **throughout this interval**.

This is a statement about the finite return geometry of a particular unclosed donor. It is neither a gap of the spectrum nor a new certified spectral interval, and does not prove a general lower bound on move depth.

## Exact interval proof

For fixed stems, the homogeneous projective coefficient matrix is affine in the height. For each particular legal move, its transformed homogeneous coefficients remain affine in the height, and positive scale is tracked by the established convention. The exact input script computes the two endpoint matrices with common integer scale and checks the source inequalities and strict guard at both ends. The source homogeneous halfspaces then hold on the entire segment.

The brute GMP implementation checks all possible canonical orientations, angular bins and accepted height bands. It intersects the parameter interval [0,1] with the six relevant affine halfspaces (and positivity). An affine inequality is checked at the endpoint values; when they have opposite signs the exact rational crossing is retained. Even a singleton contact would count as a valid return. The direct enumeration counts exactly the point-proof's 3,879,918 legal moves and all intersections are empty. It checks the explicit length-eleven move at both endpoints against the **same** child cell; its inequalities are linear, hence hold on the entire segment.

The second implementation independently prunes impossible branch pairs by rational incidence. For fixed left coordinate X the required right coordinate Y is a fractional-linear function of the height, with positive denominator (the endpoint inequalities imply this throughout). At each endpoint height the Y(X) function is strictly decreasing; its determinant sign and chart denominator follow from the independently computed root form. Therefore the entire opposing range on a branch pair is contained in the interval bounded by the four exact corner values. The same argument works with arms reversed. All potentially intersecting branch pairs are retained. Their transformed matrices are computed by the independent corner-algebra method and the closed halfspace parameter intersection is replayed with Python fractions. An arbitrary positive scaling of either endpoint matrix preserves the set of projective rays along their segment.

The geometric index prunes 3,630,546 pair returns and independently rejects all 249,372 retained pairs. The explicit positive child band is verified by the C++ endpoint replay.

## Reproduction

First replay the parent physical-return package to establish the background and guard. Then from any directory run `bash replay.sh /path/to/physical-return-package`. Python 3 and C++17 with GMP required. The exact donor is reused by path, never regenerated. SHA256SUMS covers the supplemental source and receipts.
