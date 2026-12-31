#!/bin/bash
set -euo pipefail
root="$(cd .. && pwd)"
P="$root/leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor"
export PATH="$root/lean-tools/lean-4.32.1-linux/bin:$PATH"
export LEAN_PATH="$PWD:$root/lean-overlay:$(cat ../mathpath.txt)"
for m in HazelSparseCensusCore19 HazelGroupedCensus19 HazelGroupedCertificate19 HazelOrdinaryRank19 HazelPartitionedCertificate19 HazelSparseCensus19 HazelResidualArrayBridge19 HazelStreamingWitness19 HazelPreparedCensusCore19 HazelPreparedCensus19 HazelPreparedAssembly19; do
 case "$m" in HazelGroupedCensus19|HazelGroupedCertificate19) source="$P/branch19-2026-12-29/source/$m.lean";; *) source="$P/branch19-2026-12-30/source/$m.lean";; esac
 cp "$source" "$m.lean"
 echo "BEGIN $m"
 lean -o "$m.olean" "$m.lean" >"$m.rebuild.log" 2>&1 || { cat "$m.rebuild.log";exit 1; }
 if grep -qiE 'sorryAx|declaration uses .sorry.' "$m.rebuild.log";then cat "$m.rebuild.log";exit 1;fi
 echo "DONE $m  $(sha256sum "$m.lean" "$m.olean"|tr '\n' ' ')"
done
