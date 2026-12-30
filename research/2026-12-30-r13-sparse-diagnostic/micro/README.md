# Restricted source-shape micro-test

Three failed A13 atoms from the high-failure pair (8,27,0) were transformed by the exact mandatory digit3 edge into the child shape chart pair (8,13,1). Original rows 398051 atom46, 398092 atom159, 398231 atom156 become rows 386738 atom46, 386779 atom159, 386918 atom156. The height atom is unchanged and the relative sign flips. The target file lists the mapped rows.

The separate diagnostic patch only allows an explicit absent target atom (PROBE_MISSING) and a restricted integer source right shape box (PROBE_Y_LO/HI). It leaves the chart and all frozen A13 donor rows unchanged and uses the same exact arithmetic, geometry, ratio, bisection and donor rules. No shape-support mask is enabled, so the source query cannot be skipped as impossible geometry. This is not a certificate producer for new shaped rows. With S=16, child13 grid indices 14..16 give outward enclosing shape [.28090319996044855,.280975858666352], containing the exact mapped range [.2809294120601138,.2809601052851123]. The comparison is the full child grid indices 0..16 versus 14..16, i.e. 12.5% of the child chart width, not an exact match to the 5.3% physical mapped range.

From the restored previous public source and final A13 frozen candidate:
```sh
cp lowerA/trim-tiered.cpp trim-narrow-probe.cpp
# From the scratch root, patch the separate copy with the provided diff.
patch trim-narrow-probe.cpp < trim-narrow-probe.patch
g++ -O3 -std=c++20 -fopenmp trim-narrow-probe.cpp -o trim-narrow-probe
for a in 0 14; do
  mkdir -p micro-$a
  OMP_NUM_THREADS=1 HAZEL_GEOMETRY_MASK="$PWD/lowerA_true/geometry" PROBE_MISSING=1 PROBE_Y_LO="$a" PROBE_Y_HI=16 RISK_TARGETS=targets RISK_DEP_DIR=micro-$a RISK_UNFINISHED=micro-$a/unfinished ./trim-narrow-probe lowerA_true/chart lowerA_true/sparse13/next.rows stable/aux/safe8-corrected.txt 16 8 2 1 0 >micro-$a/trim.rows 2>micro-$a/trim.log
done
```
Both assays completed: **all 3 atoms rejected** against A13 frozen donors in both ranges, with 6 proof queries each and empty unfinished file. This is a finite negative result for the same checker and candidate, not evidence of an actual gap or impossibility of a precise restricted chart. No altered mask was retained. Considering a new state with exact incoming shape range (and its own recertified donor rows) remains meaningful; the 2/16-grid restriction alone did not repair the three sample atoms.
