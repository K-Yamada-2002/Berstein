# Reproduction map

Read the exact scope in README before interpreting any mask. The witness
tapes are the R7 tapes of private PR #40 at `218f560ac59d60e63b36149355e6cfefd6336e5d`,
generated from the pinned source and unchanged R7 mask. They are not inputs
to the independent stock checker and are not distributed with this kit.

The archive from Dec 5 15 JST in PR #25 supplies the pinned scripts
`directed-graph-guard.py`, `directed-graph-guard.mjs`,
`directional-overlay.py`, `prune-global.cpp` and `dirty-prune.py`;
see the earlier `BUILD-REPLAY.md` for their digest. From the archive's
directory:
```sh
python3 dirty-prune.py
python3 "$THIS/reclosure_driver.py" prune-dirty.cpp selective.cpp
python3 "$THIS/tape_accelerate.py" selective.cpp tape-selective.cpp
python3 "$THIS/cache_reclosure.py" tape-selective.cpp cached.cpp
python3 "$THIS/resume_dirty.py" cached.cpp resumed.cpp
g++ -O3 -std=c++17 -pthread resumed.cpp -o reclose
g++ -O3 -std=c++20 "$THIS/tape_core.cpp" -o tape-core
python3 "$THIS/outward_guard.py" directed-graph-guard.py outward-guard.py
```
Here `$THIS` is the unpacked script directory. Use `left/right` in the
root arguments in the order outward from the central 3.

Use the pinned R7 public-to-this-private-repo verifier's **local-only**
setup to regenerate `full.dat/json` and `candidate.dat/json` and recover
`adopted.bin`. They are in a separate directory called `$ORIGINAL` below.
Its source and expected base hashes are in the R7 main release. To make the
candidate with the 11-digit rule:
```sh
truncate -s "$((60*60*281*32))" base-zero.bin
python3 directional-overlay.py "$ORIGINAL/full" candidate base-zero.bin zero.bin split 3121213 21311131212
python3 "$THIS/project_r7.py" "$ORIGINAL/candidate" "$ORIGINAL/adopted.bin" candidate seed.bin changed.txt > project.json
python3 "$THIS/audit-outward.py" "$ORIGINAL/full" candidate
python3 -c 'import json;print(*json.load(open("project.json"))["copied_states"],sep="\n")' > back.txt
B=1313,3131,21312,311131213,312131113,131212131,3121213,21311131212
python3 outward-guard.py 874687673/200000000 24 11133/12132 "$B"
node "$THIS/outward-guard.mjs" 874687673/200000000 24 11133/12132 "$B"
python3 "$THIS/outward_seams.py" "$B" 24 > seams.json
node "$THIS/independent_outward_seams.mjs" seams.json
```
Make the demand mask in a separate file with just atom 15 at g2463/bin
−3 for the bounded search control, or all 13–15 for an entry checker
against a frozen snapshot. Search uses `CACHE_ALT=1 SAVE_EVERY=3`,
`TAPE_FOLDER` pointing to the regenerated and checked R7 tape folder,
`BACK_STATES=back.txt CHANGED_SIDES=changed.txt IGNORE_ROOTS=1`.
Run `reclose candidate.dat seed.bin demand.bin 20 2 output`. Order
is synchronous by pruning round. `DIRTY_BEFORE` resumes with an
earlier full iteration as conservative dirty frontier; never use a
mask from a different graph. A preceding mask must include the last
deletions. Final independence requires the original unmodified
`audit-closure.cpp` on every geometry and every adopted row of the
same immutable output mask, in addition to the physical entry check.
Scan only g2463 or the three demanded types as a local diagnostic.

Other separate experiments:
```sh
python3 prefix_census.py 4.3734768 4.373476836 9 > top.json
node independent_census.mjs top.json
python3 conditional_family.py 4.3734768 4.373476836 14 24000
node independent_conditional.mjs 4.373476805
python3 alternate_points.py 4.245895112460981 4.245895258293372 15 11111/11123
```
For the alternate relative gap use `exact-root-hole.py` and
`sharp-root-hole.py` from the Dec 5 22 JST kit with `131` and
`11111/11123`. Its independent `rooted-outer.mjs` returns no
leaves on [4.245895112460981,4.245895163]. The new
`middle_exact_surd.py` checks the radical coefficients using
exact field arithmetic against the periodic endpoint receipt.
No output in this kit is a full global gap certificate.
