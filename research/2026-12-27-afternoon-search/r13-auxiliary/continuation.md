# R13 auxiliary continuation (not a certificate)
Requires first archive Berstein-2026-12-27-R13-auxiliary-round1.tar.zst (SHA 5d9571379b18947714e8291577fc95a5c4cc6ce54a42fc6f64ce1e5bf2a7f84f).
Overlay aux files into the first archive's aux directory. The round1-root checkpoint was rebound to frozen rows.round1; all 115991 captured blocks reverified, but closure core is empty. cache.cpp records exact distinct donor row IDs for successful whole-row proofs; the 4096 sample recorded 3797 passing rows, 124222 row references (mean 32.72, max225). Future deletion rounds need only reprove prior successes whose captured donor masks changed, *if* all original proofs were recorded and the rows themselves have unchanged masks; always finish with independent exact full verification. No interval/gap theorem follows from these runs.
The conditional projection spans a useful overlap with the known component but depends on unproved closure. The exact physical projection uses inward rational endpoints.

Follow up a partial pass with (paths relative to the overlay root):
```sh
export HAZEL_GEOMETRY_MASK="$PWD/aux/geometry" OMP_NUM_THREADS=4
RISK_TARGETS="$PWD/aux/round1.unfinished" RISK_ONLY_CHANGED=1 RISK_UNFINISHED="$PWD/aux/round1.remaining2" ./trim aux/chart aux/rows.round1 aux/safe8-corrected.txt 16 8 2 1 0 >aux/round1.finish.trim
# Only if remaining2 is empty and row accounting / disjointness are verified:
cat aux/round1.trim aux/round1.finish.trim >aux/round1.all.trim
python3 source/public-package/apply-trim.py aux/rows.round1 aux/round1.all.trim aux/rows.round2
```
The root's local whole-row check against frozen round1 passed with all 187 atoms (see round1-root-target.trim.log); this does not establish global closure of round1 or its descendants.
Partial all-row frozen round1 pass. Finish remaining target rows against *same* rows.round1, concatenate disjoint trim receipts, verify accounting, then apply to construct round2. Do not use partially trimmed donor masks while finishing the same pass.
