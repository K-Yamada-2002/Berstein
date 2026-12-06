## Source-specific restart commands

These commands use the scratch directory produced by both prepare
scripts. GNU timeout is optional; set a bounded CPU allocation.
Set `snap` to this draft directory and get every archived file from
the same Git revision. Rebuild the files; do not substitute a
similar-looking input matrix without checking its SHA-256.

### Native eleven, elementary bands, balanced alternatives

    python3 "$snap/../pack.py" unpack "$snap/../eleven.mask.xz.b64" original-eleven.bin f8696d9ba989a7cf2ea3451ef7b3debf19baf5f1afb4df4a317383c49f3ee441
    python3 "$snap/bands-atomic.py" eleven eleven-atomic original-eleven.bin
    python3 "$snap/add-balanced.py" eleven eleven-balanced 3/2
    python3 "$snap/add-balanced.py" eleven-atomic eleven-atomic-balanced 3/2
    python3 "$snap/compact-ratios.py" eleven eleven-atomic eleven-balanced eleven-atomic-balanced

Check each archived mask's expected DAT and byte hash in
`snapshots-2200.json`. One archived pair can start as e.g.

    python3 "$snap/../pack.py" unpack "$snap/eleven-atomic.mask.xz.b64" old-atomic.bin HASH
    V1_WORKERS=3 ./cache-search eleven-atomic.dat trial --resume old-atomic.bin --round-limit 20

The archived split-audit mask is reproducible by one pass of the
`split-search` binary from the original eleven seed. A representative
local check (not full closure):

    ./shape-audit-depth24 eleven.dat split-first.bin 74 53 18

### Nominal length 13 and 17

    python3 "$snap/lift-long.py" thirteen 3121312131213
    python3 "$snap/lift-long.py" seventeen 31213121312131213
    python3 "$snap/audit-lift-fast.py" thirteen
    python3 "$snap/audit-lift-fast.py" seventeen
    python3 "$snap/compact-ratios.py" thirteen seventeen
    node "$snap/guard-shortcut.mjs" 313,31213121312131213 1332 1221 20 4472135910000000

For a nominal restart use `cache-search` as above with its own
input and exact archived hash. Length 13 guard uses the cap
4.472113 and the verified core 1332/1221; length 17 uses
4.47213591. Both were compatible with physical root bands
crossing √20. Coordinate extrema need not be legal tails:
under a closed verified table all actual chosen arcs remain
inside the full continued-fraction cylinders, and legal tails
follow by infinite descent. The displayed snapshots do not
satisfy the full certificate requirements yet.

### Binary and buffered ternary controls

    python3 "$snap/generate-binary-bound.py" test-bin "" --memory 2 --shape-steps 8 --depth 6 --spine 10 --width 96 --pitch 21/20
    python3 "$snap/audit-binary-bound.py" test-bin.dat test-bin.json
    python3 "$snap/generate-buffered-three.py" test-buffer 13,31 --memory 2 --shape-steps 7 --depth 5 --spine 9 --width 92 --pitch 21/20
    python3 base/audit-native.py test-buffer.dat test-buffer.json
    python3 "$snap/compact-ratios.py" test-bin test-buffer

Run the usual `./cache-search ... --round-limit ...` without a
mask to regenerate these cold controls. They are exhausted as
tested; repeating them unchanged is not a next step. The new
mathematical guards from main apply to different families with
fixed conditions, not to arbitrary states of a candidate table.

### Bounded outer searches

    python3 "$snap/near-floor-outer.py" 4.47197 4.472135954999
    cp "$snap/near-floor-outer.py" .
    python3 "$snap/slim-outer.py"
    python3 slim-outer-generated.py 4.1000000001845 4.1000000001945

No outer-cover hole was found in either tested window.
