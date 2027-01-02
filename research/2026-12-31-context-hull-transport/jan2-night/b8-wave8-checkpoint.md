# R13∩B8: wave 8 completed, stronger wave 7 dependency recheck

No globally closed cover, spectral interval or Lean frontier is claimed.
The previous wave 7 independent full-mask geometry check has now been
strengthened: all 57,381,405 retained old atoms pass independent grouped
thin replay using their exact recorded donor sets (33,967,332 and
23,414,073 in the two capture files). The combined independent checked
IDs agree byte-for-byte with the old full-mask accepted ID list.
Consequently all 98,856,513 retained wave 7 repaired atoms (old and
new portions) have exact recorded dependency rechecks.

The wave 8 primary adaptive pass examined all 1,656,299 repair rows and
64,338,620 atoms. Its audited partition is 64,148,355 retained,
190,265 deleted, no unfinished atoms; 62,783,846 captured spans.
This is a local proof on the frozen wave 7 donor mask, not a proof
that the resulting wave 8 candidate is a fixed point.

## Durable raw checkpoints

- Old wave 7 independent thin receipts:
  B8-2027-01-02-old-thin.tar.zst;
  SHA256 5f6ac3702c53db7f4324c4ea5c70a22e457c3d69ed5fcb44746127f29d905169.
- Wave 8 primary raw archive (concatenate part-00, part-01 in order):
  B8-2027-01-02-wave8-primary.tar.zst;
  SHA256 3d1e1e0803b2d0e502db2a1f441e503a6bbd10a5eedc87219c34dd9aabda383d.
  Part-00: 858be3a06b51e4dceaa1e67dcba196c4b89e079db3a618fd9e90fbe78f331cd7.
  Part-01: e0d537053f47b1c162a05d120001eabd5075d69cc4ca2040ed5ae8a13b6235d1.
- Both compressed archives were extracted and every member independently
  hash-checked. Restore over the verified wave 7 complete primary overlay
  and its original wave 6 / partial wave 7 archives, plus wave 8 demand.

## Independent wave 8 replay and assembly

All six capture shards completed the independent grouped thin replay.
Their independently accepted atom counts are 5,213,912; 13,110,773;
15,941,307; 4,967,078; 10,049,474; 14,865,811. There are zero failures.
A separate exact identity merge verifies that the accepted IDs equal
the primary retained complement, not just the same count:
64,148,355 checked, zero missing, 1,643,294 nonempty rows.
The complete repaired candidate after applying the deletions contains
592,160,965 atoms in 3,432,448 rows. All 14 original root masks are
unchanged by clipping; the exact conditional root guard union still
contains [4.307062127506487872, 4.311817594544344362].
This does not re-certify literal entry donor sets against the new
mask, and no global closure is claimed.

- Independent wave 8 receipt archive:
  B8-2027-01-02-wave8-independent.tar.zst,
  SHA256 0a2a27139576b95ba03bb042fdbb5c549ddd056e08a32ef828fc82c67a469214.
- Reconstructed candidate and exact conditional root guards:
  B8-2027-01-02-wave8-assembly.tar.zst,
  SHA256 22f77449c7dab897094ab289f66fa0287145a52b33b2817ab554f6bbab3fe04b.
  Both extracted archives passed every recorded member hash.

Next: re-check actual root entry donors against this frozen mask,
then use the exact newest-first demand traversal (wave 9) or a
separately justified OR-choice bank. Neither local pass nor a
conditional root union suffices for an interval proof.
