# Replay receipts (2026-12-30, UTC)

Owner source pinned at 059863d02e615e295385b358ceddd7451b84454d. No prior saved table was used.

The cloud provided GCC 14.2.0; no Clang executable was installed. All runs use independent execution from scratch of the owner generator/verifier, not an implementation-independent recreation of the full 64M-step algorithm. The independent input checks and mathematical review are separate.

## Passed
- `CXX=./cxx-ubsan python3 -BS research/2026-12-28-mesh/verify.py --only one` (wrapper must be addressed by absolute path if run in repository root): six windows, 3,142,479 advances, raw SHA256 bdaca5f078ef44de5bbd74c50168a9061ef75467c892317b647acbb952757a82; exit 0; no UBSAN reports. Wall 9m13.023s, user 7m26.747s, sys 6.308s (see ubsan-one.log).
- `python3 -BS research/2026-12-28-mesh/shell.py`: 110 windows, 34,597,219 advances, raw SHA256 1c4e62c8d86fdfb898794bfdae6bc5c93e97bd245cd63535cd264369bed6e43e; exit 0. Wall 17m54.000s, user 13m13.059s, sys 19.746s (see gcc-shell.log).
- `python3 -BS independent_inputs.py /path/to/research/2026-12-28-mesh`: direct exact input audit for both absolute models; 24,294 integer threshold inequalities, 348 independent rival comparisons, 757 cut-pair checks, 40 literal states and 112 literal transitions. Regenerated input SHA256 identical to owner. See independent_inputs.json.
- `python3 -BS shell_independent.py /path/to/research/2026-12-28-mesh`: independent 200-bit square-root enclosure + direct exact rational shell arithmetic; all 110 windows and 2,954 eligible stem guards passed. See shell_independent.json.

With the prior independently verified zero-error main interval, the one-ban replay and shell are enough for the stated relative proximity theorem on [4.217,4.52]. Neither proves the absolute bound below 4.217; that additionally requires fine's 78 windows to be fully replayed.

## Prior verification found; duplicate work stopped

At 06:32 UTC discovered main already contains exactly this finite-mesh source and all prior complete replays in `research/2026-12-28-codex-audit/mesh.md` from commit `599e680f8abf8fa10cfb3f774671577fdcbf0fed`. The pinned source here differs from main only in README and shell.md explanation of the bridge plus two additional bridge files; no computational file or receipt differs. The earlier verified extra bridge was 645 advances, connecting the then-established main lower endpoint 4.311801590503168319. Main #181 now overlaps directly.

Both redundant fine executions were deliberately stopped (exit 130): normal stderr shows 56/78 successful windows without machine-checked full receipt comparison; UBSAN raw stdout contains 14/78 exact matching window rows, 10,801,689 advances, all table-level rows and accounting verified by partial-check.py. This is **not** a fresh complete fine replay; complete prior verified evidence is retained and sufficient. No extra normal one was launched. New work of record in this run is the independent direct CF input/guard checks and additional UBSAN complete one replay; the shell replay is redundant confirmation, not a new result. No notification or reintegration of the already published global theorem is appropriate.
