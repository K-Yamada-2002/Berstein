# The simultaneous rank strategy: initial Lean bridge (2026-12-24)

This is **not full verification of the 4.3118997824499431300111733
lower endpoint**. The ordinary fixed Hazel table and its existing guard
span are a separate result. The 23 December rank strategy requires
extra certificates, finite reach bounds, and radius-34 guards.

## Kernel results

- [HazelPeriodPilot.lean](../HazelPeriodPilot.lean): the six monitored
  chart states are exactly checked as phases of the 2313 cycle.
  `extremeFlag_iff_cycle` identifies the flag with a matching appended
  period segment and a legal next periodic digit, including empty
  restrictions. `extremeFlag_monitored_landing` proves that a continuing
  extremal branch stays in the appropriate monitored phase.
- [HazelDonorWitness.lean](../HazelDonorWitness.lean): strengthens the
  ordinary donor proof to expose the actual donated certificate and the
  landing bin within its declared range. A proof-only duplication was
  kept separate during the fixed executable replay; consolidate it into
  HazelTraceSound when integrating the ranked track.
- [HazelRankPilot.lean](../HazelRankPilot.lean) and
  [HazelRankSound.lean](../HazelRankSound.lean): the additional rank mask
  check requires lower-rank child-band containment on every continued
  cycle. The exact geometric successor uses that same donor. Rank 1
  allows no continuing donor. The rank drop includes the number of
  appended digits on each monitored landing arm, at least one overall.
- [HazelRankPath.lean](../HazelRankPath.lean): conditional infinite
  normalized path with the actual selected donor, rank descent, and
  conversion to the ordinary relation. The kept-arm digit count is paid
  by the selected common rank drop.
- [HazelRankMono.lean](../HazelRankMono.lean): if cumulative masks are
  monotone by containing runs, an earlier accepted first-rank tree
  remains sound at every later rank. A first-rank cover of each point,
  rather than re-verifying every cumulative mask, suffices for the
  conditional infinite ranked path.

All these are kernel proofs with standard axioms only. They do not
assert full ranked mask acceptance. The ranked path still needs physical
word alignment tied to the *same* donor and the global 19-digit bound,
including the exact reach tests for the two inequalities in Budget.lean.
The radius-34 noncentral windows and periodic-break padding remain
separate obligations.

## Actual rank-2 and rank-1 pilot

The exact original numerical rank strategy was regenerated with **every
residual layer**, by changing only the residual output condition from
pass >=6 to pass >=1. All 13 layer counts match the archived verification;
the original pass >=6 SHA256 is unchanged
84a0460c342271a4a3200a979f2d7547428ebe6635bbd96b3a3f6150e4ffa655.
The full residual SHA256 is
736bba35548bb0cab19538aa07415cb916bc89c08c44e3d826a420f3460a3dd1.
The reconstructed cumulative rank-1 mask has 67,105,199 earned atoms
out of 71,423,449 and digest
7e181a813af44905cbc411f30474d26f38e5e8166bd5bd9695187b4dd72d7084.
These counts and masks are numerical candidate inputs, not Lean
acceptance.

The independent Lean **rank-aware local checker** accepted the actual
row 14246 at rank 2, with 41 continuing donors (including four
zero-digit donors). The exact lower-rank dependency extraction lists
51 child rows. Every one of those rank-1 mask rows passed the same
checker: 3,939 useful donors, zero continuing donors and no remaining
rank dependency. Removing the rank-1 mask entirely rejects the
rank-2 trace. Thus the sample is a genuine two-rank local cover, not
just a test of an empty checker or a numerical point. The unranked
ordinary cover remains a separate prerequisite for departing branches.

[Inputs](reproduce-inputs.sh) regenerates exact residual/mask files;
[replay-pilot](replay-pilot.sh) checks the published small trace sample
and the empty-mask mutation. The rank replay checks only those selected
rows and cannot certify the other rank masks. Its proof source and
input hashes distinguish it from the ordinary bulk replay.

With the fixed prepared build and pin described in the parent Hazel
guide:
    bash reproduce-inputs.sh /path/to/Berstein /path/to/pinned-numeric /path/to/build /fresh/rank
    bash replay-pilot.sh /path/to/build /path/to/pinned-numeric /fresh/rank /path/to/lean /fresh/pilot

## First-rank partition prepared

The full regenerated residual file was also converted into a partition
of the original 71,423,449 monitored chart atoms by their first earned
rank. An independent bitset audit confirms every atom in all 392,184
tracked rows occurs exactly once, with no outside atom, duplicate,
or omission. The counts of newly earned atoms at each rank are:

    67105199 3289837 575324 219656 111457 73306 34344
    10230 3005 809 240 37 5

The resulting 1,398,344 rank-row records have SHA256
63b51e682d7715aae2117ea7d3c8f3637319c5437d586d488ceb74015db21aeb.
This is an independently validated **numerical partition**, not a
Lean-ranked-cover acceptance receipt. Its first-rank bands are the
inputs for the efficient conditional theorem in HazelRankMono.

    python3 first-rank.py /path/to/build/hazel-rows /fresh/rank/residual-all.txt /fresh/rank/first-rank.txt /fresh/rank/strategy.json
    python3 audit-first-rank.py /path/to/build/hazel-rows /fresh/rank/first-rank.txt /fresh/rank/strategy.json

## Next proof stage

See [25 December least-rank and exact first-band verification](../rank-2026-12-25/README.md).
