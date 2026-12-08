# A smaller fixed certificate for the exact B19 window

This proves the **same** interval as #58 (not an extension and
not a claim to the left endpoint of the component):
`[g, 4.37347684] ⊂ M₃ ∩ L₃`, where
`g = 3 + (1234 − 2√10)/1677 + (−2131 + 6√252590)/1379`.

- The last outward ban shortens from `1312121213111312121` to
  `131212121311131212`. The other bans, center and outward
  entry stay the same. Any arm legal for the shorter ban is
  legal for the longer one, since the shorter word is a prefix.
  The exact all-noncentral guard at g already proved on the
  larger family therefore stays valid, including tails crossing
  the mark. An independent graph/BigInt calculation also returns
  exactly the same two quadratic contributions for the smaller
  family.
- The split atlas has 126 rather than 130 states per side. The
  new adopted table has **3,086,986** rows rather than 10,360,706
  (~70% fewer), in 15,876 geometry classes. It was selected by
  searching reachable child covers, then frozen and checked by
  the unchanged exhaustive C++ verifier. The checker does not
  use the search heuristics, old adopted mask, or transfer claim.
- The exact physical entry `11133 / 12132` goes from
  4.373473241262 to 4.37347684, so it straddles g. At all
  noncentral positions, the marked guard above is at most g.
  Adopted successor covers therefore give (M₃)-inclusion
  from g. As in [the B19 proof](../2026-12-08-r7-prefix19-exact-guard/README.md), the empty interior of (M\setminus L)
  and closedness of L give L-inclusion including both endpoints.
  Below 4.4 the classical L-values are eventually ternary, so
  the included interval is also in L₃.

Run `bash research/2026-12-08-r7-prefix18-closed/verify.sh`
from the repository root. The default is two parallel shards; raise
`AUDIT_JOBS` only when the machine has ample memory. The
fixed certificate uses Python 3 with NumPy, Node.js, a C++17 compiler and
standard shell utilities. The optional `--prepare-only` stops
before checking successor closure, so it is **not** a full
verification. The B19 certificate remains unchanged. No Lean
verification is asserted for this certificate.
