# Independent replay of #127, rank checkpoints
Pinned candidate draft 971a7eadc8f2f807ddc4b129a3702bfc1c98f720.
Reported lower 4.31180159050316831821970 not yet accepted. 
 
Independent old Hazel closure and upper span from original source
reproduced hazel-span.json byte-for-byte (1,478,232 cells, 0 failures,
807 continuation entries). Physical root binding and exact arithmetic
margin from reported noncentral bound checked, but the new noncentral
graph and all 106,158 flags are not yet independently regenerated.
 
Original branch.cpp ran the first two rank layers from scratch in
948.432 CPU sec and produced its complete lowres prefix. Counts agree
with published layers.json. A checkpoint loader rebuilding complete,
earned, and todo from monotone whole-layer residuals (see ../source/
make-branch-resume.py) independently recomputed pass2 from pass1, byte
identical combined lowres, SHA-256:
a2cb1b44ab96cfefb71f813f218c80b344d2daa303744454d435f30985805f08.
 
A deterministic fork-based per-layer parallel implementation
(../source/make-parallel.py, applied to branch-resume.cpp in the pinned
original source tree) uses the unchanged cover function and read-only
previous-layer rank tables in each isolated process. The parent checks
exact binding, monotonicity, and totals before accepting row results.
Four workers independently recomputed original pass1 residual and every
recorded layer statistic byte-for-byte. Each worker used 27–45 CPU sec
versus 165 sec serial. The loader and parallel changes are computational
replay accelerations, not modifications of mathematical coverage.
 
Compare JSON files here to the fixed original receipts; note that resume
JSON includes only the newly recomputed layer. The original exact rank
prefix must be known complete. Checkpoint archive
PR127-independent-rank-pass2.tar.zst SHA-256
85a2dd865db425d14cc41e9020dc474d2564d78b8c932ad5cf21a588f42aba5d.
 
Remaining: rank layers 3–19, final SHA of lowres and bres, independent
noncentral graph/guard and flagged local closure, full infinite
construction, and review. No numerical ledger update or merge of #127.

16:24 update: independently parallel-recomputed complete third rank
matches all exact counters (6 digits; 13,361,816 boxes; 1,056,442
unresolved rows; 18,867,418 unresolved atoms). Combined rank1–3
prefix SHA256 a1ef930e2cde563c0cfe2ddf6e9a45bafeba0fcd2b2d0c38b0dbe1aca801d9a1.
The original serial pass3 is not complete; final full rank file SHA
checks are needed. Latest durable archive PR127-independent-rank-pass3.tar.zst
SHA256 465fc6f29038702cc70065d39ccffb462f0b8622843d0f9cc6302e608152955c.
At 16:25 original width verify.py hazel also completed, matching the
full pinned semantic receipt; old-verified.json included here, SHA256
1533065cb143e363f71bf87288eb2d9cd35487f1593d2706945f9b74f5076fa4.
The independent finish-127.py recipe assembles actual per-layer outputs
(no filling missing layers from original receipt) and calls the original
rank proof and four checker after all 19 passes. Remaining ranks4–19
and new closure still pending. No ledger update.
