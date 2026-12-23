"""Instrument exact donor replay with transported shape/ratio obligations."""
from pathlib import Path
s=Path('analysis/wave_verify_trace.hpp').read_text()
def replace(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
replace('int F=1;', 'int F=1, R=1, G=1, min_digits=0;')
replace('cut(k*(T/F))','cut(k*(T/R))')
replace('cut(-k*(T/F))','cut(-k*(T/R))')
replace('int lo=-W*F-1,hi=W*F+1;', 'int lo=-W*R-1,hi=W*R+1;')
replace('struct Capture { int row, lo, hi; };','''int canonical_slot(int k) {
    check(-W*R<=k && k<W*R,"ratio slot outside chart");
    return k<0?k+W*R:W*R-1-k;
}
struct Capture { int row, lo, hi, xs, ys, rr; };
Range transport(const Axis& x, const Side& s, Param p) {
    const auto f=x.f;
    auto eval=[&](Int r,bool up){
        Wide num=Wide(Q)*(f.c*Q+f.a*r);
        Int den=f.d*Q+f.b*r;
        return up ? ceil_q(num,den) : floor_q(num,den);
    };
    Int a=shape(s,p.a),b=shape(s,p.b);
    return {min(eval(a,false),eval(b,false)),max(eval(a,true),eval(b,true))};
}
vector<int> shape_slots(const Side& s, Range w) {
    vector<int> out;
    if(w.lo<s.shape.lo || w.hi>s.shape.hi)return out;
    for(int a=0;a<G;a++) {
        Int l=shape(s,a*(S/G)), h=shape(s,(a+1)*(S/G));
        if(w.lo<=h&&l<=w.hi)out.push_back(a);
    }
    return out;
}''')
replace('        int parity=sign^((x.length+y.length)&1);','''        if (x.length+y.length<min_digits) return;
        auto px=shape_slots(sides[x.state],transport(x,sides[i],box.x));
        auto py=shape_slots(sides[y.state],transport(y,sides[j],box.y));
        if(px.empty()||py.empty())return;
        int parity=sign^((x.length+y.length)&1);''')
replace('            return owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];',
        '            return owner[(2*ab+parity+1)*W+(canonical_slot(k)/R-W)];')
replace('                        used_rows.push_back({id,rev?D-E:A,rev?D-A:E});','''                        int ratio=canonical_slot(k)%R;
                        for(int xa:px)for(int ya:py)
                            used_rows.push_back({id,rev?D-E:A,rev?D-A:E,k<0?xa:ya,k<0?ya:xa,ratio});''')
s=s.replace('-W*F<=first','-W*R<=first').replace('last<W*F','last<W*R').replace('-W*F<=start','-W*R<=start').replace('end<W*F','end<W*R').replace('first>=-W*F','first>=-W*R')
Path('local/kernel.hpp').write_text(s)
