# Deleted physical root with an exact shallow return but costly ambient-cell coverage

This is a local result from the four-short-ban island search, **not a new interval of the spectrum**. The frozen donor masks are intermediate, unclosed search masks. Their role is to define the finite return tests, not to assert any recurrence theorem.

The old independently verified three-ban chart geometry on main (research/2026-12-28-projective, base ff0a0d2) is refined to the nine ordinary suffix states for 1312,1313,2131,3131, retaining the old integer chart matrices and angle cuts. The exact replay checks the literal suffix graph (23 edges), invariant past and future hull enclosures, padded physical support (1,891 literal depth-four obligations and 3,072 exact root equations), and all-position guard cap <4.281744192888377 with all-2 padding available. The target contact test imposes the two linear hull inequalities with normalized strict margin 10^-8.

The first frozen donor contains fifteen exact guarded binary-root entrance bands near 4.287–4.2923. Of the original floating-picked atom IDs, six required swapping the chart orientation; the exact audit records the corrected atoms and a positive closed entrance band for each.

In a later donor the physical root in row429 atom56 has been deleted by the discovery's whole-cell test. Its outward binary stems are 12211 / 11221, and height is approximately 4.291726508518573. Against this later frozen donor, an independent exact geometric-incidence search finds a legal total-three-digit return 3 / 11, terminal states 1 and 0, to retained row183 band [54,123]/144. Independent direct homogeneous matrix multiplication and affine halfspace intersection verify the same legal return throughout the closed height band

    [4.2917265055585725..., 4.291731658576996...]

(width approximately 5.153e-6; exact rational endpoints in receipts/lost-root-return-audit.json), preserving the strict hull-contact margin and the original physical guard.

Consequently, deletion of a configuration atom in this search does not establish that the actual physical roots located inside it lack even a short return.

## Exact local subdivision comparison

For the **same explicit move into the same target band**, each source subcell is a convex polyhedron given by angular Q bounds, relative mixed-coefficient G/radius bounds, and normalized diagonal t bounds. Its eight vertices are obtained by choosing the six extreme walls in triples. All target conditions are homogeneous linear halfspaces, so exact rational tests of the eight normalized vertices suffice.

- The uniform dyadic subcell containing the actual root first passes all eight target tests at depth 14 (factor 16,384 separately in Q, G/radius, and t). Every shallower level 0–13 has at least one failing vertex.
- Among all anisotropic dyadic exponent triples in 0…20, the minimum total exponent is 32, attained only at (Q,G/radius,t)=(14,5,13) and (14,12,6). The exact replay tests 5,453 triples through this minimum.
- Even the intersection of each uniform subcell with the exact two-dimensional physical shape plane G = B P + A Q + A B Z, where A,B are obtained from the actual fixed binary pasts, first passes all vertices at depth14. Exact plane/edge intersections are used; this is not a broader padded shape approximation.

All three results are scoped to these dyadic cells and the stated fixed return move, not a lower bound on alternative legal moves or a general inability to cover the root. They exhibit a concrete angle–height coupling bottleneck despite a robust shallow return along the physical height line. This motivates adapting the parameter domain to the physical line and actual return boundaries instead of uniformly refining entire ambient cells.

## Reproduction

Run bash replay.sh (Python 3 standard library only) to replay the exact background and geometry obligations, initial conditional entrances, independent geometric index, direct interval return verification, and the three exact subdivision comparisons. SHA256SUMS pins all files. No network, old repository checkout, or generated code is needed.

The returned local entrance/return bands are **not** spectral intervals until a complete infinite recurrence proof is supplied. No gap or new global endpoint is claimed.

Wall-by-wall exact audit clarifies the mechanism: the actual target angular ratio is approximately 0.411362514, within [0.406126897,0.437003223], and the relative mixed value approximately 0.592955249 is within [0.5,1]. Levels 0–1 have both lower-angle and upper-height vertex failures; levels 2–13 fail **only the upper target height wall**. The fine source Q subdivision is needed because variation of source angle couples to transformed height near the band endpoint. It is not a tiny margin to a target angular cut. The exact wall failure counts and target normalized margins are in the receipts.

The exact source bundle is stored in exact-replay.tar.gz. Extract it
into a disposable directory, verify its SHA256SUMS, then run replay.sh.
This archive includes both frozen donor masks and all receipts.
A separate root replay of the final package passed; see root-replay.log.
