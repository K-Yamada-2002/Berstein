"""Inject a second calculation for the fractional parts of the replay."""
from pathlib import Path
from build import sub


def adapt(a):
    a = sub(a, 'Range fraction(int id,int z,int side,int tag) {',
            (Path(__file__).with_name("audit.hpp")).read_text()+
            '\nRange fraction(int id,int z,int side,int tag) {')
    a = sub(a, '    int refused=0,walked=0;',
            '    audit::load(argv[10]);\n    int refused=0,walked=0;')
    a = sub(a, '    check(pending.empty(),"unresolved atoms");',
            '    audit::finish();\n    check(pending.empty(),"unresolved atoms");')
    a = sub(a, '    for(auto [z,b,n]:hist.bans[id]){',
            '    auto before=remain;\n    for(auto [z,b,n]:hist.bans[id]){')
    a = sub(a, '        erase_part(remain,it->second.lo,it->second.hi);\n    }',
            '''        erase_part(remain,it->second.lo,it->second.hi);
    }
    ++audit::landing_tests;
    audit::sweep(id,before,remain,[&](int side,int n){
        auto p=side==(bin>=0)?Path{isrc,u,0}:Path{jsrc,v,0};
        return hist.before(p,n)>=-1;
    });''')
    a = sub(a, '            if(hist.has[pid]) for(auto [z,h,c]:hist.bans[pid]){',
            '''            Pieces before;
            if(subdivided[pid])before=q.need;
            if(hist.has[pid]) for(auto [z,h,c]:hist.bans[pid]){''')
    a = sub(a, '            // These alarms fire',
            '''            if(subdivided[pid]){
                ++audit::source_tests;
                audit::sweep(pid,before,q.need,[&](int b,int m){
                    return m==-1 || (m==n && side==b);
                });
            }
            // These alarms fire''')
    a = sub(a, '    if(flip) target={D*Q-target.hi,D*Q-target.lo};',
            '''    if(flip) target={D*Q-target.hi,D*Q-target.lo};
    if(f.rule==ban && subdivided[id]){
        auto [a,b]=audit::lookup(id,f.z,f.side,f.count);
        if(flip){
            ++audit::reflected;
            swap(a,b); a=D*1024-a; b=D*1024-b;
        }
        check(target.lo==a*audit::tick && target.hi==b*audit::tick,"target");
    }''')
    # Alternative formula using the segment length. If the small
    # endpoint boxes overlap, signed rounding is still explicit.
    a = sub(a, 'Int knot_at(Segment v,Int z,bool up) {',
            'Int primary_knot(Segment v,Int z,bool up) {')
    a = sub(a, 'bool repair(const Path& x,const Path& y,int bin,int z,const Query &q,',
            '''Int knot_at(Segment v,Int z,bool up) {
    auto A=up?v.left.hi:v.left.lo;
    auto B=up?v.right.hi:v.right.lo;
    Wide a=Wide(B-A)*z;
    Int n=Int(a/Q);
    if(up && a%Q>0)++n;
    if(!up && a%Q<0)--n;
    Int value=D*A+n;
    check(0<=z && z<=D*Q && value==primary_knot(v,z,up),"interpolation");
    if(z%Q!=0)++audit::knots;
    return value;
}
bool repair(const Path& x,const Path& y,int bin,int z,const Query &q,''')
    return a
