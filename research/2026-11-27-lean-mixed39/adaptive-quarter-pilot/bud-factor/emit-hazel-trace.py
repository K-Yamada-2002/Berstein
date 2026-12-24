"""Generate a selected-row emitter; its output is untrusted.

The factor mode reuses the Bud exporter. The Bernstein mode retains the
common shape parameter using three quadratic Bernstein coefficients,
with outward integer rounding. Lean independently checks every donor.
Usage: emit-hazel-trace.py verify.cpp ids.txt|--runtime-ids [factor|bernstein|bernstein-tight|bernstein-tight-zero|original|original-zero]
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve()
runtime=sys.argv[2]=="--runtime-ids"
if not runtime:
    ids=sorted(set(map(int,Path(sys.argv[2]).read_text().split())))
    assert ids and all(0<=i<1478232 for i in ids)
mode=sys.argv[3] if len(sys.argv)>3 else "factor"
assert mode in ("factor","bernstein","bernstein-tight","bernstein-tight-zero","original","original-zero")
if mode in ("original","original-zero"):
    s=src.read_text()
    opening="                Segment x0,Segment x1,Segment y0,Segment y1) {\n        int parity="
    assert s.count(opening)==1
    if mode=="original":
        s=s.replace(opening,opening.replace("        int parity=","        if (x.length+y.length == 0) return;\n        int parity="))
else:
    s=subprocess.check_output([sys.executable,str(here/"factor-verifier.py"),str(src)],text=True)
if mode=="bernstein-tight-zero":
    old="        if (x.length+y.length == 0) return;"
    assert s.count(old)==1
    s=s.replace(old,"        if (x.length+y.length == 0 && x.state==i && y.state==j) return;")
if mode in ("bernstein","bernstein-tight","bernstein-tight-zero"):
    # Add tighter bounds to the existing conservative factor result.
    marker='Range factor_span(const Side& parent,const Axis& ax,int left,int right){'
    assert s.count(marker)==1
    s=s.replace(marker,r'''
Range linear(Range z,Int r){
    return {Q+floor_q(Wide(r)*z.lo,Q),Q+ceil_q(Wide(r)*z.hi,Q)};
}
Range p0(Range m,Range M,Int r){return prod(linear(m,r),linear(M,r));}
Range p1(Range m,Range M,Int a,Int b){
    auto x=prod(linear(m,a),linear(M,b));
    auto y=prod(linear(m,b),linear(M,a));
    return {(x.lo+y.lo)/2,(x.hi+y.hi+1)/2};
}
Range quotient(Range a,Range b){
    check(b.lo>0,"zero Bernstein denominator");
    return {floor_q(Wide(Q)*a.lo,b.hi),ceil_q(Wide(Q)*a.hi,b.lo)};
}
Range bern_ratio(Range m,Range M,Range u,Range v,Int a,Int b){
    auto x=quotient(p0(m,M,a),p0(u,v,a));
    auto y=quotient(p1(m,M,a,b),p1(u,v,a,b));
    auto z=quotient(p0(m,M,b),p0(u,v,b));
    return {min({x.lo,y.lo,z.lo}),max({x.hi,y.hi,z.hi})};
}
''' + marker)
    old='    return {lo.lo,min(Q,hi.hi)};'
    new='''    auto z=prod(k,bern_ratio(parent.m,parent.M,u,v,a,b));
    return {max(lo.lo,z.lo),min({Q,hi.hi,z.hi})};'''
    if mode in ("bernstein-tight","bernstein-tight-zero"):
        new="""    auto z=prod(k,bern_ratio(parent.m,parent.M,u,v,a,b));
    auto x=ax.segments[left], y=ax.segments[right];
    return {max({lo.lo,z.lo,x.right.lo-y.left.hi}),
      min({Q,hi.hi,z.hi,y.right.hi-x.left.lo})};"""
    assert s.count(old)==1
    s=s.replace(old,new)
with TemporaryDirectory() as tmp:
    f=Path(tmp)/"factor.cpp"; f.write_text(s)
    s=subprocess.check_output([sys.executable,str(here/"emit-factor-trace.py"),str(f)],text=True)
old='        const Row& r=table[id];'
assert s.count(old)==1
if runtime:
    oldargc='    check(argc==5 || argc==6,"usage: verify chart rows shape_parts max_digits [ratio_slots]");\n    if (argc==6) F=stoi(argv[5]);'
    assert s.count(oldargc)==1
    s=s.replace(oldargc,
        '    check(argc==6,"usage: trace chart rows shape_parts max_digits ids.txt");\n'
        '    ifstream wanted_file(argv[5]);\n'
        '    check(bool(wanted_file),"cannot read row list");\n'
        '    vector<int> wanted; int want; while(wanted_file>>want) wanted.push_back(want);\n'
        '    check(wanted_file.eof() && !wanted.empty() && is_sorted(wanted.begin(),wanted.end()) && adjacent_find(wanted.begin(),wanted.end())==wanted.end() && wanted.front()>=0 && wanted.back()<1478232,"bad row list");')
    s=s.replace(old,'        if(!binary_search(wanted.begin(),wanted.end(),id)) continue;\n'+old)
else:
    s=s.replace(old,'        static const vector<int> wanted={'+','.join(map(str,ids))+'};\n        if(!binary_search(wanted.begin(),wanted.end(),id)) continue;\n'+old)
print(s,end="")
