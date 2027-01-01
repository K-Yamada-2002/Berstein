# Independent replay commands

Run inside the restored previous pair31 workspace after extracting this overlay. Check the old pinned inputs first. See inputs.sha256. The large rank tables are intentionally reused rather than duplicated. The frozen stage7 logs and active lists are included. The 19MB pair plan is regenerated exactly from the pinned chart and old rank tables, so is not duplicated. The receipt overlay preserves original relative paths. 

    python regenerate-flags.py
    bash regenerate-plan.sh
    sha256sum -c ../inputs.sha256
    python audit-support-components.py night-output/support{71,72,75,76,97,98,101,102}-8.json
    python audit-singleton-ratio.py
    python audit-pruned-old-preimage.py night-output/prune43-10.json night-output/prune161-10.json
    python audit-shared-support.py night-output/shared-support-14.json
    python audit-shared-prune.py night-output/shared-prune-14.json night-output/shared-support-14.json
    python audit-moving-demand-batch.py $(cat night-output/complete26-list.txt)
    python audit-moving-demand-pruned-hull.py $(cat night-output/pruned24-list.txt)
    python summarize-night.py
    python high-extrema.py
    python test-barycentric.py
    python test-physical-difference.py
    python parse-stage7.py
    python audit-stage7-context.py night-output/stage7-context10.json
    python audit-stage7-physical.py night-output/stage7-physical13-100.json
    python audit-stage7-pointwise.py night-output/stage7-pointwise24-30.json

Commands involving the prior stage7 logs require jan7-{0,1,2}.log and global-active{7,8}.txt. The old frozen input exceptional-adaptive-preimage8-safe.json remains an exact pinned upstream conditional partition. Some helper scripts load earlier reviewed source definitions before the exploratory search begins. These are provided as an overlay, not a new standalone spectral certificate.

For the initial uniform direct-donor fragments:

    python audit-stage7-uniform.py night-output/stage7-uniform30.json

The independent rank replay is intentionally slower than the indexed exploratory search because it scans the original rank layers, using only the rows cited by each receipt. Every source input used by a partial proof is retained in the overlay or pinned to the earlier #195 workspace.

Full global numerical diagnostics (positive finite receipts only):

    python audit-stage7-physical.py night-output/stage7-physical13-all.json
    python audit-stage7-pointwise.py night-output/stage7-pointwise14-all.json

    python audit-stage7-uniform.py night-output/stage7-uniform-all.json

## Reassemble the public lossless receipt overlay

From this directory:

```sh
cd parts
sha256sum -c parts.sha256
cat H2-2027-01-01-night-receipts.tar.zst.part-* > H2-2027-01-01-night-receipts.tar.zst
sha256sum -c archive.sha256
zstd -t H2-2027-01-01-night-receipts.tar.zst
```

Extract into the restored earlier paired-rank workspace, preserving
the relative files in the overlay and checking its internal manifest.
