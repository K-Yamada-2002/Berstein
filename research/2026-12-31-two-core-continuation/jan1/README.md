# 1 January: H2 stage 6 complete, additional post-context relaxation

**Candidate only.** Established interval remains unchanged. The source pin is
the preceding #195 head f2580bc1df5a975cd99e6f7f679d7e3b09905823; the owner E11
commit 443542328f41d41fa0f630e4a5a6fd294cac20e4 and upstream
3d149dc34f94e67fee0bd2a9a51642a9ba8fd537 are unchanged.

## Completed cold stage 6

All prior rank archive members were checked against the public manifest.
The thirteen prepared E11 hashes, exact 1,167,207 alarm-flag plan, and
the original checker source hashes were regenerated to identical digests.
The earlier stage 5 receipt was reaudited (638 -> 593). The seven missing
stage 6 rows finished normally, using the same full frozen active6 list at
all three disjoint ranges [388,390), [390,392), [393,396): four accepted and
three deferred. Combined with earlier exact prefixes the auditor fully
partitions 593 targets, **60 accepted and 533 deferred**. The new exact
active7 SHA256 is
15f99b3f0d91c5b0958df6fc1fa2f4b97d966b037ca9ea15d3f29963cc365169.
Stage 7 begins from this entire active7 list. This is not a covered interval.

Restore preceding public archive receipts as instructed in the original and
evening READMEs; then extract this archive to the pair31 working directory,
check all member hashes, and run:

```sh
python3 -BS audit-global-stage.py global-active6.txt 6 rebuilt-active7.txt \
  pilot6-base evening6-0 prefix:evening6-1-prefix jan6-388 jan6-390 \
  prefix:evening6-1b-prefix jan6-393 evening6-2
cmp rebuilt-active7.txt global-active7.txt
```

The new three raw records contain no incomplete test. The stage-6 audit
identifies each old prefix and new range, preserving all hashes.

## Third-post-digit guard (no forward proof)

The exact previous second-post language is refined by one more legal digit.
Of 174 elementary rejecting patterns, exactly five can be omitted
individually without exceeding H2, and all five can simultaneously be omitted
with exact H2 ties checked in the quadratic field. Monotonicity therefore
gives precisely 32 safe subsets in this fixed family. The safe omissions are
(8,211312112,111), (18,121311231,221), (18,121311231,222),
(27,211312112,111), and (27,211312112,112).
The literal language is strictly larger by rooted product comparison:
58 irredundant bans of max length 18, 122 monitor vertices, 296 edges;
all live states pad to all-2 within four digits.

Exact integer Collatz--Wielandt brackets show symbolic growth increasing
from 2.9220770253157835 to 2.92207769492823. This is a small gain;
not a Hausdorff dimension or central-cover result. The outward integer DP
on the independent literal suffix graph (248 vertices, 603 edges) gives
a matching H2 bound of width <4e-93. It also checks the fixed noncentral
3 strictly below H2. The earlier exact alternating-tail evaluator verifies
the tie; the DP is a separate numerical enclosure, not a different
proof of the radical equality.

Higher rational caps 4.311075, 4.3111, 4.31112, 4.3112, 4.3113 give
unique maximal omission sets of sizes 6, 9, 18, 33, 49 among the 174
third-post patterns. Exact rational guard bounds are checked at their
unions. They are refinements within this fixed family, not arbitrary
language optima and not proposed interval claims.

Run third-post-guard.py, third-post-ties.py, third-post-literal.py,
third-guard-entropy.py, third-guard-dp.py and third-guard-cap-tradeoff.py
in that order with the same pinned rank chart and earlier source files.
Outputs are included in the hashed archive. No main or Lean changes.
