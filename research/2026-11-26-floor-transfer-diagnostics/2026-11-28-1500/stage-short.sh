#!/bin/bash
set -euo pipefail
i=$1
r=$(python3 -c "import json;print(','.join(json.load(open('cap435/short-candidates.json'))[$i][1]))")
d=short-$i
mkdir -p "$d"
cp chart-43508-selective8/{generate-selective.py,audit-live.py,pad-live.py} "$d/"
cd "$d"
S=../source
ln -sf ../incremental-search.cpp incremental-search.cpp
sed -i "s/('11111','1212')]/('11111','1212'),('12','12')]/" generate-selective.py
python3 generate-selective.py base "$r" --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 > prep.log
python3 "$S/bands-atomic.py" base atom >>prep.log
python3 "$S/add-balanced.py" atom candidate 3/2 >>prep.log
python3 "$S/compact-ratios.py" candidate
python3 audit-live.py candidate.dat candidate.json >semantics.log
python3 pad-live.py >padding.log
python3 -c '_,s,_,l,h,t,*_=open("candidate.dat").readline().split(); open("all-unverified.bin","wb").write(bytes([1])*(int(s)**2*(int(h)-int(l)+1)*int(t)))'
for k in 3 4; do
 BIND_ROOTS=11/12,11/132,11/133,12/12,11/11 BIND_EXACT_RANGE=4.35126,4.3775  python3 "$S/bind-narrow.py" candidate all-unverified.bin seven "$k" "optimistic-$k.json" >>bind.log
done
sha256sum candidate.dat
cat semantics.log padding.log bind.log
