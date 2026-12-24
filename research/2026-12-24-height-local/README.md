# Height-grid refinement of the near-closed Hazel graph (2026-12-24)

Base main 5aaf16351a3c661e103a6278c2b1597583d5cc92.
The earlier exploratory product-graph checkpoint (1,424,080 locally
accepted blocks, **not a closed table**) had 42,229,825 proved candidate
atoms, 42,232,078 wanted atoms, and 2,253 missing atoms. The raw checkpoint
SHA-256 is d097e6b4898a6253aeb2ad634819518a6624bba6f006497901531745b28f8a37.
There is **no new interval** in this local diagnostic.

The same fixed donor mask (just the already locally proved heights) and
same 53-state old-envelope product chart are used throughout. Height
resolution alone is refined, not the language, width-ratio bins, shape
mask, or physical semantics of the donor runs. Each old normalized
interval [a/D,b/D] is represented by [ka/(kD),kb/(kD)] exactly; the
query is subdivided, but the physical donor set stays unchanged.
The original fixed-table integer cover kernel is invoked on every
query separately. Failed query halves alone are subdivided further.

| Height mesh factor | New local queries | Accepted | Remaining subatoms | Width of residual in old atom units |
|---:|---:|---:|---:|---:|
| 1 | 2,253 | 0 | 2,253 | 2,253 |
| 2 | 4,506 | 2,053 | 2,453 | 1,226.5 |
| 4 | 4,906 | 2,034 | 2,872 | 718 |
| 8 | 5,744 | 2,046 | 3,698 | 462.25 |
| 16 | 7,396 | 2,086 | 5,310 | 331.875 |
| 16, total digit limit 10 | 5,310 | 680 | 4,630 | 289.375 |
| 16, total digit limit 12 | 4,630 | 97 | 4,533 | 283.3125 |

The shape cells16 and ratio subdivisions64 are unchanged.
Each local success covers the requested normalized subatom under the
fixed donor mask by the same exact sufficient condition. The last two
tests extend only the total successor-word depth, retaining the original
8-digit per-arm limit. These are not logical noncoverage certificates for
the remaining atoms. Most of the local difficulty of the old missing
height bins can therefore be avoided by not demanding full coarse atoms
(87.4% of their total normalized width is locally covered after these
refinements). This is neither a closed graph nor evidence that 87.4% of
the physical interval has been proved.

## Public reproducibility without the giant checkpoint

The original fixed proved-mask rows were projected onto the 93,902 rows
actually read by local-cover queries over all seven tests. Those rows
contain 69,721 nonempty rows, 4,826,358 of the original mask's atoms.
Other rows were blanked. The compressed projection is included. The
trace-local discovery helper instruments both original donor-table
lookup loops to report the read set, but the package's independent replay
does not use the instrumented executable. It starts from the smaller
projection, rescales the identical coordinates at each level, executes the
unmodified local verifier, and compares every query ID and acceptance flag
with the complete original-mask run. All ordered receipt digests match.
Thus the displayed local outcomes are publicly reproducible even without
the original exploratory checkpoint. The projection is not a certificate
of any omitted row, nor a closed donor table.

From a checkout containing this research directory, run

    python3 -B replay.py /path/to/Berstein /fresh/output

It re-generates all 34,745 queried ID/flag records using C++17 and the pinned
original product-verifier source and chart. The exact row count, outcomes
and SHA-256 of the ordered triples appear in receipts.json. (Measured
runtime is deliberately not hashed into the mathematical receipt.)
focus-bound.py separately evaluates the old-envelope root
111111 / 1231 at the refined height cuts; it is only an entrance-band
calculation, conditional on a future closed table and the existing guard.
