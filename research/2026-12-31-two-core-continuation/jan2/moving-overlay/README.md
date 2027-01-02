# H2 #504 local moving-band scale extension (2 January supplementary overlay)

This extends only the exact conditional parameter neighborhood of logged
first failure box 504. It does not close that entire first box, any
global flag, or create an L/M interval. The actual rooted witness and
fixed scale 2^-9 result are in the core package
`H2-2027-01-02-exact-root-and-neighborhood.tar.zst`.

At scale 2^-8, the earlier fixed-band intersection left one residual
interval of the original logged normalized target. Allow two donor
bands to move with the same shape and ratio parameters: compare their
actual moving endpoints with shared-source rational arithmetic.
A two-band chain for the residual has direct extension words
(left/right) 211312113/311221 and 211311133/31113.
For every parameter triple in the literal closed rectangle, verify both
directed overlap inequalities, together with a *fixed* lower target
bound on the first band and a *fixed* upper target bound on the last.
No moving old-atom endpoint can weaken this target; it is the full
logged fixed target. Rank constraints on each donor use all touched
receiver bins and the exact allowable rank budget.

The resulting chain fills the uncovered fixed target piece
approximately [0.7447629756973608, 0.7447629840642034]. Together with
fifteen fixed inward donor bands the entire original logged target is
covered on the larger parameter box. Exact widths/coordinates and
target endpoints are in the untrusted receipt and independent replay.
The independent audit passed all fifteen fixed donor bands and the
two moving donor bands in one chain, using fifteen raw rank rows.
Exact rectangle widths:
- `22536755/140737488355328`
- `19972273/140737488355328`
- `15953725888243475790942343133546321140552307549952564166133942789611081405043861986034995645/213146961891207389192443454675414247221569114381704974996484285534180652481619950020776252080652288`
The three coordinate widths are approximately 1.6013e-7, 1.4191e-7,
7.4848e-8, roughly twice the previously certified scale 2^-9 rectangle.
The ratio width includes the actual physical ratio enclosure, so its
exact factor is slightly less than two. The actual finite source pair
is independently verified as before; the proof quantifies over all
parameter triples in the given rectangle and literal context without
assuming each is actually realized.

The common-source comparison uses positive denominator factors and
Bernstein coefficient bounds for the resulting single-variable rational
polynomials, per arm. The separate independent verifier expands the
same polynomials in the ordinary power basis on [0,1], converts to
Bernstein coefficients, checks positivity and the two directed
overlap inequalities, and reads all rank rows directly from the immutable
raw tables. Exact affine endpoint interpolation coefficients and
the fixed start/end tests are checked, not inferred from sampled overlap.

Replay inside the same restored #195 workspace after applying the
core January 2 source/receipt archive and this small overlay:

    python -BS audit-point-neighborhood-moving.py jan2-output/point-neighborhood-moving-quick.json

The quick producer tests at most 24 graph edges per residual, uses
the same depth-16 candidate atlas and no new alarm/rank rules. Only
the completed and independently audited chain receives credit.

No full first-box, global-flag, interval, gap, or Lean update.
