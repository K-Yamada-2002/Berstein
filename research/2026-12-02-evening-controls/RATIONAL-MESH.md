# Common L/M points below the covered component

These are finite point certificates, not an interval certificate. The
base pack contains every reduced rational in [4.1, 4.3736] with denominator
at most 64 (348 points). The supplemental pack contains 326 distinct
points inserted into the widest spacings. After the independent
quadratic-branch and all-position/seam replays the largest remaining
spacing in the window is 1/1539, between 235/57 and 334/81. The right
end of the tested window is only a boundary of the calculation, not
itself claimed as a witness. Any gap disjoint from L (or M) intersected
with this window has width at most this spacing. Neither the gap
between those specific adjacent mesh points nor any other gap is
asserted to be genuinely missing.

Check the frozen packs without the search or any C++ verifier:

    python3 pack-rational-grid.py unpack rational-grid grid.ndjson
    python3 pack-rational-mesh.py unpack rational-mesh more.ndjson
    cat grid.ndjson more.ndjson > points.ndjson
    P=../2026-12-01-rational-state
    python3 "$P/audit_rational_lasso.py" points.ndjson > polynomial.ndjson
    python3 "$P/point_guard.py" points.ndjson 32 > guard.ndjson
    python3 audit-mesh-output.py points.ndjson polynomial.ndjson guard.ndjson

The fixed lasso search used necessary forbidden words from strict rational
lower bounds of a finite window. On some proposed lassos an exact
off-centre rival was higher than the prescribed marked value; those
required another search with new necessary words. The audit is the
witness polynomial, branch isolation and explicit all-position and seam
check, not acceptance of that heuristic or a completeness claim about
its finite-state search. In the separate 4.10002–4.10007 controls some
rational searches reached their cap; they are no exclusion.
