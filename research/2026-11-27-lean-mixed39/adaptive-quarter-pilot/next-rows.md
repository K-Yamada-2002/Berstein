# Triage for a multi-row Lean replay

Using the frozen #66 graph and mask described in `replay-witness.sh`,
`triage-next.py verify.cpp --wide` emits an instrumented verifier. Build
with `c++ -O2 -std=c++17` and run `./triage g.dat cuts rows`. The probe
selects at most 96 geometries with nonzero sampled bins, in order
`(127*x+58) mod 3136`, sampling every seventh negative bin. A row
is logged only **after** the original verifier accepts the chain.
This is a diagnostic corpus, not a whole-table check or Lean result.

The 7,768 accepted chains included 11 with at least one spine hop
and 69 with equal nonidentity anchor tags. First targets for extending
the Lean checker:

| Type | Geometry | Bin | Atoms | Fine exponents | Hops |
|---|---:|---:|---|---|---:|
| Ordinary, different geometry | 9 | −155 | [21,22) | [−620,−616] | 1 |
| Spine | 175 | −43 | [2,3) | [−172,−168] | 2 |
| Equal nonidentity tags | 517 | −120 | [45,46) | [−480,−476] | 1 |

The equal-tag case needs a semantic equality test for the two multiplier
constants, not just the individual anchor identity already proved.
The spine case needs the actual admissible-prefix rule justified in
Lean and its use kept distinct from the ordinary extension case.
