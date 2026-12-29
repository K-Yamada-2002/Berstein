# Directed restrictions of the certified R13 language

This is a documented search checkpoint, **not a new interval or a
proof of no cover**. The underlying R13 closed table is already
verified on main. The new restrictions require their own closed
cover, exact physical entrances and an infinite construction.

Two candidate restriction families were tested:

* A deletes two complete ordinary transitions. Its exact background
  cap is < 4.308910302014802. It can be expressed by six literal
  additional bans. Its initial full pruning and four selective
  repair waves leave a candidate of 416,324,691 atoms with all 13
  guarded entrance bands intact, conditionally reaching
  4.308910302015245594. A conservative closure using only the
  captured recorded witnesses is empty after ten sweeps; alternate
  witnesses could still give a cover. This rules out that witness
  selection only.
* B restricts the future paths 231 from old state 27 and 21 from
  old state 42 instead of deleting the whole transitions; equivalently,
  six literal bans (see exact synchronizing-suffix audit). Its
  exact background cap is < 4.310836359468723. One full exact pruning
  wave tested 2,722,662 rows / 488,145,933 atoms, with 5,493,034
  exact queries and no unfinished rows. It deleted 2,508,252 atoms,
  leaving 485,637,681. An independent root-envelope replay confirmed
  that all eleven guarded entrance bands remain on that candidate,
  conditionally giving [4.310836359469628172,4.311648167217608873].
  Overlap with main alone does not prove the candidate.

Quantitative exact CF endpoint enclosures explain the different
geometry: near the old state 27, blanket deletion A reduces
the actual arm width to about 22.2% of the prior width, while
contextual B retains about 97.15% of the ordinary state's width
but shrinks some rare monitor clones. The heuristic keep/delete
counts measure the success of the tested recurrence, not genuine
spectral gaps. We therefore propose a separate exact coordinate
transport onto the actual restricted hulls, explained in the
archive, to remove impossible coordinates before reciprocal
dependency repair. That proposed seed method is not yet a proof.

The source/geometry archive retains exact cap, literal-language
and root checks, conditional receipts, pruning and density
diagnostics, build/resume tools and the cumulative scope statement.
Its large raw candidate masks and capture chunks are deliberately
not included in the public source-only archive. They can be
regenerated using the hash-pinned public R13 round-34 data and
the documented replay commands. Do not treat a code-only archive
as a certified table. The separate root exact audit files reproduce
the B greedy cap, the literal language equivalences and the first
wave physical root bounds, and independently match the width-loss
diagnostic.

No interval registry or Lean claim has changed.

The second selective B pruning wave tested 134,976 rows and
2,994,583 demanded atoms; it removed 658,428 atoms and restored
1,232 singleton candidates (859,765 queries). Candidate count
484,979,253, and all eleven guarded root bands still match the
same conditional union. Capture merge: 187,480,337 spans checked,
new_uncovered=0. This is another nonstationary pruning wave,
not a recurrence proof. No third round replay was performed here.

The round-three demand traversal (no replay) reached 1,841,016 rows
and 176,876,413 atoms, with 148,392 repair rows / 3,100,618 atoms.
Stop and resume from the complete round-two snapshot. The frozen
candidate mask SHA-256 is
923a6ea89e578c8bfb0885db0bfc0e66fcb266e8704ec5a1aa556a8361972237.
The source and receipt archive is split for transport; reconstruct
and unpack via

    cat source-and-receipts.tar.zst.part-* > source-and-receipts.tar.zst
    sha256sum source-and-receipts.tar.zst
    tar --use-compress-program=zstd -xf source-and-receipts.tar.zst

The recombined archive SHA-256 is
d2b824d2e3ee5f10c6350ed3c7e85b26991118c1fd237198b0a0ef3100044146.
The archived source README describes optional large masks and caches
that are not included in this source-only bundle; use the public
base and reproducible replay commands to regenerate them. All
candidate calculations stopped at the recorded checkpoints.
