# Restart the December 4 short-rule trials
No trial artifact is a proof or a registry addition unless a later record links independent fixed-mask closure plus physical entry, all-position guard and seam checks. Exact relative exclusions and controls in this directory are independent of these trial artifacts.

The pinned base and replay input generator are from main 88a49d75da87a942aa981ceeb587b08df6ec27b0. For the scoped adaptive kernel use `research/2026-12-03-2200/below-left-edge/search-kernel.cpp` at draft pin 502c5173234d3a1e980894b9499367da8d369727. `make-accelerated.py` includes the two optional search-only reproducibility ablations. In the second ablation, the ordered sweep and nested-scan continuations for the same 1,800 cells again produced byte-identical state and partial mask; CPU time for the pair was 51.175 s versus 46.663 s. No claim of speedup for every configuration. Original independent closure audit is not changed.

An intact restart bundle consists of the compressed search state, exact candidate graph and metadata, original Boolean seed, entry demand and preference bits. Verify ZIP CRC, each compressed member digest and every decompressed byte count and digest in the manifest. Keep the source branch/pin and guard/entry JSON for the desired geometry. The checkpoint count is cumulative search visits and re-openings across resumes, not unique rows or certified proof progress. Re-run from an identical input only; never load into a different graph even if its dimensions match.

```sh
python3 make-accelerated.py ORIGINAL_SEARCH_KERNEL.cpp scope.cpp
g++ -O3 -DNDEBUG -std=c++17 -pthread scope.cpp -o scope
MIDPOINT_PREFILTER=1 SWEEP_PRIORITY=1 PREFER_ATOMS=preference.bin\
 PREFERENCE_VERIFIED=1 PREFERENCE_LIVE=1 SCOPE_THREADS=3 SCOPE_BATCH=112\
 SCOPE_RESUME=scope.state SCOPE_CHECKPOINT=next.state SCOPE_CHECKPOINT_EVERY=30000\
 ./scope candidate.dat seed.bin demand.bin CUMULATIVE_CAP next-mask.bin regular
```

On exit 0, do not treat the result as certified until every geometry and adopted row passes the independent checker and the exact physical entries, rational guards and padding are rechecked against the actual mask. Exit 3 is only a bounded partial search. Exit 1 is a failed root of that proof grammar, not a claim about the full spectrum. The more promising way to avoid repeating the same round is to re-use independently tested R7 witness paths for compatible suffix states, recompute where a move became illegal, and cross relative holes with a different guarded root. The [4.244,4.246] middle entry remains a separate candidate.
