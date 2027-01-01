# B7 physical-history invariant, exact moving bands and adaptive local experiments (1 January 2027, night)

**Exploratory continuation of draft #201. No new interval or spectral gap.**
The fixed B7 actual-hull chart and literal geometry have SHA256
`234ecac7aad11dd68db34bec27656eef48d0b791b9e72cb2e7872a3b4f21f3db`
and `2e489b1e90468dbf40d1d54de8365f5fb34baf7e0c9d43dcd7b549f96025eb29`.
The current B7 wave-12 candidate, all raw historical proof alternatives
and the exact frozen wave-13 targets were restored from their
hash-pinned private archives. The restore logs are included.
No discarded atom is silently added to the global mask.

## 1. A finite invariant for actual source shapes

An actual finite past word has shape r=q_prev/q in lowest terms.
Appending an ordinary digit d updates r to 1/(d+r). A terminal
restriction menu preserves r; the effective chart state changes to
the specified restriction. Canonical swapping merely exchanges the
two arm shapes.

For each of the 55 B7 states partition the exact Q-scaled chart shape
interval by the same integer-floor interpolation as the verifier. Insert
every closed cell meeting an exact root seed shape. For each marked cell
and each ordinary or zero-menu transition mark every closed successor
cell meeting its **entire** image (including touching endpoints).
Iterate to a finite fixed point. Every actual finite history from any
of the original guarded entrance stems is covered by the marked
cells, by induction; no independence or simultaneous attainability
of all included pairs is asserted.

The independent integer cross-product audit checks every seed,
shape chart inclusion, positive and zero-menu edge, and all images
of marked cells. Its synchronous fixed point agrees bit-for-bit
with the discovery BFS. Negative controls remove both a marked
seed and marked nonseed cells, and are rejected. On the fine
8192-mesh the invariant retains 71,995/450,560 state/shape cells.
The exact projection to a proof mesh includes every coarse closed
cell intersecting the fine support; this need not itself be
forward-closed, since the fine invariant supplies soundness.

| proof grid | total cells | projected marked |
|---:|---:|---:|
| 16 | 880 | 627 |
| 32 | 1760 | 1,019 |
| 64 | 3520 | 1,694 |
| 128 | 7040 | 2,769 |

See `shape_closure.py`, `audit_shape_closure_fast.py`, and
`project_shape_closure.py`; masks, exact checks, and seed records
are included. All subsequent shape-dependent proofs must pin this
root set, chart and invariant; a new root requires an appropriate
recomputed invariant. Old full-parameter proofs remain valid on
this smaller physical domain. Skip an entire proof box only if
an arm's shape interval has no marked fine cell. A closed
coarse box may also be trimmed to the hull of fine possible cells,
before the unchanged Möbius segment and positive-width estimates.

Matched wave-13 sample, 6,144 rows / 29,625 demanded atoms:
the unrestricted vs physically restricted S16/32/64 checkers
accepted 27,573/27,599; 27,598/27,623; 27,595/27,626 respectively.
All six sets were independently replayed with exact geometry
and their own shape-domain assumptions. This is modest but genuine
gain; the shot-level differences are not monotonic because of
search order. No runtime multiplier is claimed.

## 2. Exact reverse history and singleton-denominator exclusion

The fine-grid shape invariant is a finite exterior approximation.
A separate exact depth-n union is obtained from all state chart
intervals at n=0, by inserting exact finite root seeds at every
step, taking ordinary Möbius images and zero-menu closure. For
each n, this exterior union contains every actual finite history.
At depth 10 the discovery union has 2,000,661 components,
including 269,698 isolated rational points. This large union was
used only to discover candidate empty and singleton cells.
Every credited cell was then rechecked locally by **two exact
methods**: backwards preimage intervals and independent directed
Möbius-matrix image enumeration. Both include finite termination
at every root seed and retain all long-history exterior intervals.

An exact singleton shape p/q forces the denominator of its
finite continued fraction to be q. Write the width of the
physical arm cylinder through its state-tail extrema m,M as

    width = (M-m)/(q²(1+r m)(1+r M)).

If one arm has fixed q, the prescribed physical right/left width
ratio imposes an exact interval for the square of the other arm's
integer denominator. Even if the interval contains an integer
denominator, its fractional shape must have reduced denominator
q and lie inside the surviving shape interval. The checker can
exclude a box when no such reduced rational candidate is possible.
The producer uses integer directed bounds for the positive width
factor; an independent implementation uses GMP exact rational
corner bounds using M/(1+rM)-m/(1+rm). Both test the integer
denominator and numerator intervals with no floating acceptance.

Two actual failed parameter leaves from the S64 pilot (163
distinct traced domains) are impossible physical pairs.
In one, the right shape is exactly 5/12, forcing the other
denominator strictly between 6 and 7; in the other, right
shape 139/178 forces the other denominator strictly between
142 and 143. The exact reverse/matrix support and ratio audit
agree at depth 8 and 10; both general checker implementations
also exclude these two actual boxes. This is a
proof of a local physical-domain impossibility, not a spectral gap.
The depth-10 singleton table for the audited fine hull and S64
contains 26 empty and 95 singleton state cells; every one
was independently reverse/matrix checked, with the precise fine
hull independently recomputed. No arbitrary external cell list
is accepted as an unconditionally sound proof object.

## 3. Moving-band graph

For a local parameter box, an ordinary donor is eligible only
when its normalized run is available in every possible child
ratio/shape bin, with the original orientation, legal extension
and terminal menu checks. Separately projecting each donor to
its fixed inward interval may introduce artificial gaps. Instead
retain its two moving endpoints on the same parameter box.
For two moving bands A and B, prove A.upper>=B.lower and
B.upper>=A.lower uniformly, including both endpoints of the
parent width ratio. The numerator is affine in the common ratio;
checking both extreme ratios suffices. A connected chain of
overlapping moving intervals gives a connected pointwise union;
only its two exterior endpoints need fixed inward bounds.

The producer gathers a bounded set of eligible complete donor
runs, builds a spanning forest and captures every child band on
the path between the two chosen exterior endpoints (not a
fragment from an invalid proof). The independent code uses a
separate graph reachability implementation and checks the
same uniform inequalities directly. Candidate truncation or
early traversal is only an omission. A conditioned donor valid
on only part of the parameter box is never mixed with an
unconditionally eligible donor in this graph.

At the original S64 sample's 1,999 failed target atoms, a direct
rerun with smaller requested groups but no moving rule recovered
6; the shared-ratio moving rule recovered 25, and all 25 were
independently exactly checked. The two selection sets must be
compared, not merely the counts. The moving proofs record all
required child intervals; they do not close the global table.

A further common-shape comparison uses the normalized difference

    P_r(x)-P_r(y) =
      (x-y)/(M-m) * (1+r m)(1+r M)/((1+r x)(1+r y)).

For signed differences use the appropriate directed extrema
of the positive factor. The producer uses Q-rounded outward
affine factors and positive quadratic Bernstein coefficient
ratios; the independent verifier computes the exact unscaled
coefficients with GMP big integers. The four weighted endpoint
differences for an affine donor knot are summed before the
parent width-ratio comparison. This certifies only uniform
overlap, never a numerical midpoint test.

## 4. Exact entrance covers need not be table members

All 20 original guarded B7 entrance-band boxes were reconstructed
from the actual finite stems, exact rationals for the reverse
shapes, and exact greedy tail bounds for the width ratio. A
separate continuant matrix audit checks containment using only
the independently verified chart's directed extremum brackets.
The original root guard receipt was independently reproduced
against the original frozen table, unchanged root list and stems.

Both pre-existing ordinary local verification paths were run with
the source restricted to the actual containing closed parameter
box, while retaining all exact donor geometry and reading the
unchanged **wave-12 donor table**. Their entry-only reader permits
a source target outside that table (never alters donor membership).
All 2,943 atoms of the 20 original root bands pass, including
the atom 8 of row 234491 lost in an earlier whole-row pruning
wave. If a donor table were separately proved closed, its
one-step verified entrance cover could use this band without
resurrecting it as a whole general source row. The old root band
is therefore not a physical entrance obstruction. This result is
conditional on the fixed donor mask: later pruning requires
fresh entrance verification. It is not a completed interval.

## 5. Wave 13 and next steps

The wave-13 exact root-directed demand list has 457,098 rows,
2,199,738 atoms. Using the audited fine-to-S64 physical
shape invariant and the original depth-8 proof geometry, all
demanded atoms were processed. Independent partition and
all-target geometry replay: 159,007 deletions, 2,040,731 retained
tested atoms in 409,786 rows; zero independent failures and
zero unprocessed. The primary candidate has 426,477,269 atoms.
The full spectral interval is unchanged. A selected 8,192-atom
rescue requested only these failed atoms of the same frozen
wave-12 candidate, prioritized by overlapping recorded dependency
incidences rather than a claim of distinct parents or guaranteed
recovery. Rescue, next demand and recorded-choice closure are
tracked separately below.

## 6. Adaptive conditional donor masks and exact two-step compounding

A donor atom need not have a uniform cover on its entire
abstract parameter row. On 256 distinct high-impact targets
deleted from the wave-13 primary table, cut the two normalized
shape ranges into 2×2 closed quadrants while leaving the
canonical physical ratio bin unchanged. Each quadrant was
checked against the **same frozen wave-13 primary mask**,
not against a copy that resurrected the target. Both independent
entry-style geometry verifiers matched all 1,024 decisions:
355 accepted, of which 351 have nonempty independently supported
shape domains (4 vacuous). In 134 rows some but not all
supported quadrants are accepted. Hence the partially surviving
domains are mathematically useful local information, not
merely a choice of deeper word-search parameter.

Create a sparse conditional layer from these accepted quadrant
bands. To use an extra atom as a donor, compute the exact child
shape image (ordinary Möbius maps and canonical exchange) and
intersect the available child runs across ALL possible child
quadrants, each formed from base plus independently proved
conditional extra. Both normal and conditioned ratio-bin paths
apply this same check. The independent implementation intersects
atomwise, independent of the producer's run intersection. The
conditional proof supplies one additional step into the original
base. It is not a new global row admitted by fiat.

A reproducible sample of 512 still-retained parent atoms was
selected from 14,024,138 recent dependency spans by incidences
with these extra conditional atoms. Both checkers agreed:
412 accepted by the original base alone, 423 by the base plus
conditional layer. Eleven new parent atoms pass; none of
the 412 controls was lost. The conditional layer itself is
proved using only the immutable base; no circular reference
to the extra bands is introduced.

To turn this into an ordinary base-only dependency alternative,
capture the accepted conditional local trees on the same base
and the eleven accepted parent proofs using the sparse layer.
Every missing base donor atom is replaced by all the child
dependencies of its accepted quadrant proofs; direct base
members retain their direct dependency. In the concrete result
only two missing intermediate atoms and six quadrant proofs are
needed. The union of the composed base dependencies has
2,461 atoms in 241 ordinary table rows. Both stages were
independently verified on EXACTLY this thin base, with only
the used six proved conditional quadrants available. All six
intermediate targets and all eleven parent targets pass.

The exported conservative OR-cache alternative requires this
whole common thin base for each of the eleven parent targets.
It is more expensive than a minimal per-parent representation,
but independently sound relative to the same physical shape
invariant. No arbitrary conditional rows are installed in the
global atom table and no unproved circularity is credited.
The raw record SHA256 is
`83b59ad955275fb291e014538bcb93c8d249dbc4d1fc25ae075ddd3c46b3ca6c`.
A globally closed base remains a separate obligation.

## 7. Bounded finite-history tests and physical-shape partition

If a shape is a reduced rational p/q, its finite continued
fraction consists of its canonical finite digit expansion or
the equivalent terminal-1 expansion. Reverse these digits to
obtain the physical prefix word. Every actual physical prefix
must extend one of the original guarded root stems, and must
be a legal chart path (allowing zero-digit restriction menus).
If neither expansion can do so, that reduced-rational candidate
cannot occur. The new producer checks this using a forward
finite-state set with menu closure at each step. The independent
implementation traces all possible predecessors back through
the digits and reversed menus. This is a necessary condition
only: passing it does not assert simultaneous realizability
with the other arm or a specific chosen covering path.

In a failed elementary parameter leaf one may also partition the
fine-grid surviving shape support into a bounded number of
closed groups (up to four contiguous groups per arm); a group
uses the hull of its components. Independently check every
Cartesian product of the resulting closed hulls using the exact
segment and width arithmetic and common same-ratio donor rules.
Only if every such product passes is the original physical
residual certified. If any subproof fails, roll back the
captured dependencies and leave the original residual
unproved. No component or combination is dropped because
of a sample. This is not merely increasing the uniform
shape mesh: it reuses the separately proved reachable-domain
invariant and omits the gaps between actual support groups.

The finite-history test was exercised on 13,351 parameter
boxes in 128 distinct genuine high-impact failed target rows,
using their full canonical ratio bins. The independent forward
and backward history checkers both reject 27 boxes which the
denominator/hull-only test by that implementation does not
reject. These are exact box-domain exclusions, not statements
about every point in the row or a classical spectral gap.
The two earlier singleton-ratio example boxes independently
pass the general exclusion routine before this extra history
filter. The sample results and explicit probe cases are saved.

The fast targeted rescue used the fine hull, singleton checks
and physical-component partitions at depth 10, independently
accepting 841 previously failed atoms from 4,682 tested rows
(out of the 7,167 requested; the remaining 2,485 rows were
unprocessed at the bounded deadline). A different depth-8
rescue of target atoms not accepted in the preceding producer
passes added 130 independently verified atoms, with the
finite-root candidate test enabled. These accepted and
unprocessed counts are kept separately; a bounded run is
never credited for unprocessed atoms.

A separate depth-10 coupled moving-rescue producer completed
1,700 rows / 2,083 target atoms, identifying 609 prospective
retained atoms. Its independent replays are tracked separately;
only the independently accepted subset can enter the final
combined recorded-choice bank. No unverified rescue is
credited from a timeout.

## 8. Fixed literal entrances, not entire root rows

All 20 original guarded root bands (2,943 original height atoms)
replay against the frozen wave-12 mask in both implementations.
With the actual finite shapes, the previously discarded row 234491
atom 8 is no longer a local obstruction. Capturing the donors of
the literal entries and replaying on only the 4,792 captured atoms
(93 rows) accepts the same 2,943 entrance atoms. This is sufficient
for the entry *conditional on the donor table being closed*; the
entry source atom need not belong to that table. On the wave-13
history-rescued candidate the independent thin-entry replay again
accepts all entrance atoms with 4,795 donor atoms (95 rows).
The entry-derived target file is included for follow-up.

The full recorded-choice backward demand comparison on wave 12,
however, gives essentially the same repair burden: 457,101 rows /
2,199,779 atoms from the literal entry donors versus 457,098 rows /
2,199,738 atoms from the old abstract root demands. Root specialization
alone is therefore not an effective global closure shortcut on this
bank. This is a matched negative result, not an assertion of
mathematical impossibility.

## 9. Independently verified wave-13 baseline

The whole demanded partition is processed, with no unfinished
primary target. Of 2,199,738 atoms in 457,098 rows, the primary
proof retains 2,040,731 (independent recheck with zero failures),
and the two separately independently rechecked rescue passes
restore 841 + 130 further atoms. The jointly audited baseline has
2,041,702 retained, 158,036 deleted, and 426,478,240 total candidate
atoms across the original 2,534,950 rows. This is a candidate for
the next repair wave, **not** a closed invariant table.

Exact clipped-root arithmetic gives the same conditional union
[4.301922980815770948, 4.311817639275288707] from 21 split guarded
root bands. Neither this conditional union nor the exact entrance
test constitutes a certified spectral interval without closure.

## 10. Source and checkpoint archives

The split public archive is reproducible with:

```sh
sha256sum -c parts/SHA256SUMS
mkdir replay
cat parts/source-receipts.tar.zst.part-* | zstd -dc | tar -xf - -C replay
(cd replay && sha256sum -c MANIFEST.sha256)
```

Concatenated compressed source/receipt SHA256:
`aaa31581e9da1daa39d1f7745efd24d8eb0609dcfd46e1d52afdd3a1a86abb17`.
The manifest includes the new C++ code, independent local audit
sources, shape invariants and exact positive and negative controls,
thin dependency example and wave-13 baseline receipts. The large
raw enumerated depth-10 discovery components are not distributed;
credited restricted cells were independently audited using finite
inverse histories and direct rational continuants. The source
package is an overlay on the previous B7 checkouts and archived
raw proof banks, not a claim of a standalone end-to-end certified
interval.

The complete wave-13 baseline raw checkpoint is separately preserved
with compressed SHA256
`13739dfa505bb5d1b3d3f9328333c31c99a708e27513449ece8ff38674ad8cee`;
44 files were checked directly in the compressed archive against
their SHA256 manifest. All conditional status labels remain in force.

A separate direct scan of the conservative two-step dependency
records checks 2,959 donor spans in 241 rows, from 11 parent
records, against the final history-rescued baseline: every span
is contained in that candidate, zero violations. Such records
remain conditional until a global closed subset is proved.

## 11. Final independently rechecked extension of the checkpoint

The final bounded slow-coupled recheck explicitly recorded accepted
identities: 81/220 rows tested, 87/234 uniquely prospective atoms
accepted, zero failures. The 147 unprocessed prospective atoms
receive no credit. All 87 are disjoint from the two previous rescue
passes and were formerly deleted in the baseline. The exact merger
and full partition audit now give **1,058 total rescues, 157,949
deletions, 2,041,789 retained demanded atoms, and 426,478,327 total
candidate atoms**. The 21 exact guarded root bands and the conditional
union are byte-identical to the baseline. No spectral interval claim.

The independently audited depth-10 extreme-support experiment
finished all 32 selected leaves: two fully empty, 36 extreme
singletons removed. It uses backward finite-history checks, direct
matrix arithmetic and width-corner tests; all three agree on the
credited removals. This is a local diagnostic, not global closure.
The audit receipt is in `pruned-extremes10-audit.json`.

The final raw overlay has compressed SHA256
`a4c0fcb4343ba4539b71e5fe68ca8a88ea7c43ffcdd0aad5f1df829d4d4610f1`.
From the baseline checkpoint and old `or12/next.rows`, unpack
the overlay, check its manifest, and regenerate the full final mask:

```sh
zstd -dc berstein-b7-2027-01-01-wave13-unique-overlay.tar.zst | tar -xf -
sha256sum -c wave13-unique-overlay.MANIFEST.sha256
mkdir -p or13/final-raw
./combine_rescue 2534950 or13/targets or13/final-history/trim.rows or13/final-history or13/rescue/unique-checked.targets or13/rescue/verified-unique.trim or13/rescue or13/final-raw/trim.rows or13/final-raw/dep.0
touch or13/final-raw/unfinished
./audit_partial or12/next.rows or13/targets or13/final-raw
./apply-trim-fast or12/next.rows or13/final-raw/trim.rows or13/next.rows
sha256sum -c or13/final.sha256
```

The final mask SHA256 is
`22eeee335e8bf31f0ba32de94ab87b3ea0234606e2f9de9041b92067965240eb`.
The raw dependency bank is
`036f0334be8f4734e0694758f33754d7f08c27b556cdf3acc70caf2a02701802`.
Both are exploratory candidate state.

## 12. Per-parent dependency thinning and exact mmap demand control

The conservative common 2,461-atom base for all eleven successful
two-step parents can be reduced separately: compute only the direct
base atoms and all proved child quadrants necessary for that parent.
Each separate thin mask was regenerated and independently replayed
for both its layer and parent, with no fallback to the common base.
All 42 repeated quadrant checks and all eleven parent checks pass.
The eleven individual masks contain 265–1,377 atoms each, with
6,308 total atom incidences versus 27,071 for the common-mask
records (**76.7% fewer**). All new dependency spans are independently
checked atomwise subsets of the conservative bank. This is a
local proof representation improvement, not a global table result.
The new bank `conditional-per-parent/dep.0` has SHA256
`a0a948058eb1abf234d05a669d604ad50d9f2579e281dd97a3c768d9c553aa31`.

The compressed package `night-per-parent.tar.zst` (SHA256
`6874bfe9c72356c3cfea48bc3d60910bf3ba1428b4ea723086b679bc7ab7342c`)
contains the generator, all eleven exact thin masks, both-stage
independent receipts, and records:
```sh
mkdir per-parent-replay
zstd -dc night-per-parent.tar.zst | tar -xf - -C per-parent-replay
(cd per-parent-replay && sha256sum -c MANIFEST.sha256)
```

The mmap recorded-choice demand optimization additionally matches
200 deterministic atomwise synthetic controls. On the full wave-12
B7 frozen input with exactly the old abstract roots and proof bank
ordering, the optimized code reproduces **both** the old demand
mask and repair list byte-for-byte: 9,235,663 queries, 2,081,591
active rows / 240,373,647 demanded atoms, 457,098 repair rows /
2,199,738 repair atoms. SHA256 demand
`d01bff7bda64e55093440074c8c66fe1aeecf206ed2e62948514cd1cf584e9c0`;
repair list
`1ac736fe400e5f317af0f8beae138a482b35b0455093030cd41148381da8aa8e`.
The faster implementation changes data access, not donor-choice
criteria. The full control log and the source are preserved.

## 13. Independent one-pass combinatorial demand audit

For a proposed demand mask, a separate bitset implementation
checks the root spans are demanded, the demand is a subset of the
frozen candidate, and explicit repair atoms lie in the demand.
For every nonrepair atom it requires at least one **whole** cached
local-cover record whose donor spans touching that atom are all
contained in the demand. It does not mix incomplete records.
The check assumes prior exact geometric validity of each record;
it proves neither the pending repairs nor a spectral interval.

Synthetic controls accept a valid one-step demand and reject a
record with an omitted donor. The full independently computed
wave-13 demand from the preceding wave-12 candidate passes:
240,373,647 demanded atoms partition into 2,199,738 explicit
repairs and 238,173,909 atoms supported by an entire recorded
choice, zero invalid. It scanned 7,489,474 records and
548,859,457 spans. A full-size negative control
uses only the primary portions of the wave-10/11 banks instead
of the final combined raw records: the independent checker
rejects 2,356,004 nonrepair atoms. This caught a real input-list
mistake before a subsequent demand extraction was credited.
Both logs and source are preserved. No geometry proof is
inferred merely from this combinatorial audit.

## 14. Exact next repair wave, prepared rather than claimed closed

Starting from the 4,795 literal-entrance donor atoms and the final
wave-13 mask, using the per-parent and common conditional proof
alternatives first and all complete raw historical cache banks,
the exact recorded-choice traversal prepares wave 14:
9,939,077 queries, 2,074,492 active demand rows, 239,170,248
demanded atoms. **384,818 repair rows / 1,701,816 repair atoms**
remain, compared to 457,098 / 2,199,738 in wave 13. The repair count
is down 72,280 rows (15.8%) and 497,922 atoms (22.6%); this compares
successive waves with different masks, roots and available proofs,
not a controlled causal attribution to one method.

The independent one-pass demand audit accepts all roots and
verifies the partition into 1,701,816 explicit repair atoms
and 237,468,432 supported atoms, zero invalid. It scans 7,946,594
records and 555,684,687 dependency spans. The next repair itself
is **not done** and there is still no closed table or new spectral
interval. The exact demand mask hash is
`35cb3b6f542a5b2fbd86f4d08140c182229d69230c7f1a1af573440d641b95ad`;
repair list
`b9895cd5496a4fa591f4f706b2ab909d265940e2eb37eeb266ec99e4ee164928`.
The raw checkpoint is separately preserved as a compressed archive
with SHA256
`a8fcbf374365a6c2e40d3bf6ef43afb8dcf85ea9f7a5de91475ea468d552b648`;
see `wave14/` for manifest, logs and exact replay command.
