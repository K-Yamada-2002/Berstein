"""Pin the integer chart and adapt it to a subinterval of a height cell."""
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DETOURS = ROOT / "2026-12-28-detours"
sys.path.insert(0, str(DETOURS))
import detours as d


def sub(s, src, dst, n=1):
    assert s.count(src) == n, src
    return s.replace(src, dst)


def pin(s, digest):
    assert sha256(s.encode()).hexdigest() == digest
    return s


def sources():
    route = ROOT / "2026-12-25-revisable/reroute"
    w = pin((ROOT / "2026-12-20-width/verify.cpp").read_text(),
            '1180ad9f864277c10ce69d16c8a9353ccd4d833d78d2850d276d251176862c57')
    r = pin((route / "routes.hpp").read_text(),
            '584b85afdea7d55238932a1ea77a3df1351df96c05f60031449dceded9933b29')
    f = pin((route / "replace.hpp").read_text(),
            '409c1f984474595ec12804785f2d7a6117f61adab35b4de1445e286ae3a60db5')
    a = pin(d.source(), 'ae856bd96c1afee4cf6c2fc0939ad5064e60a0f506fb03de7586d0e48992233a')
    b = pin((DETOURS / "forest.hpp").read_text(),
            '6aabcbc71c9cecbc8f28caf0be096099f2cafcde04db748958251a7e0364e175')

    # Keep the integer row cache. Apply fractional cuts outside that cache,
    # before reflecting and intersecting offers across all possible bins.
    w = sub(w, '#ifdef WIDTH_ESCAPE\nconst Row& escape_row', '''Int knot_at(Segment,Int,bool);
extern vector<unsigned char> subdivided;
void trim(int,int,const Axis&,const Axis&,Pieces&);
#ifdef WIDTH_ESCAPE
const Row& escape_row''')
    w = sub(w, 'auto donor=[&](int a,int b){', 'auto donor=[&](Int a,Int b){')
    w = sub(w, 'auto&& self,int k,int a,int b', 'auto&& self,int k,Int a,Int b')
    for arg in ('x1,a,true', 'y1,a,true', 'x0,b,false', 'y0,b,false'):
        w = sub(w, 'knot('+arg+')', 'knot_at('+arg+')')
    w = sub(w, '''                if (flip(k)) { int tmp=l; l=D-h; h=D-tmp; }
                int start=max(l,a), end=min(h,b);
                if (start<end) self(self,next,start,end);''', '''                auto donate_piece=[&](Int u,Int v) {
                    if(flip(k)) { Int t=u; u=D*Q-v; v=D*Q-t; }
                    Int start=max(u,a), end=min(v,b);
                    if(start<end) self(self,next,start,end);
                };
                if(!subdivided[id]) donate_piece(l*Q,h*Q);
                else {
                    Pieces remain{{l*Q,h*Q}};
                    trim(id,k,x,y,remain);
                    for(auto [u,v]:remain) donate_piece(u,v);
                }''')
    w = sub(w, 'intersect_rows(intersect_rows,first,0,D);',
               'intersect_rows(intersect_rows,first,0,D*Q);')
    r = sub(r, '#include "../../2026-12-20-width/verify.cpp"', w)

    # The outer inverse of an old donation uses the opposite rounding.
    f = sub(f, '    int b,z;', '    int b,z;\n    Range target;')
    for x in 'xy':
        f = sub(f, f'Query::knot({x}0,z,false)', f'knot_at({x}0,target.lo,false)')
        f = sub(f, f'Query::knot({x}1,z+1,true)', f'knot_at({x}1,target.hi,true)')

    a = sub(a, 'argc>=6,"usage:', 'argc==11,"usage:')
    a = sub(a, '    int extra=0;', '    subdivided.resize(table.size());\n    int extra=0;')
    a = sub(a, '            n=hist.add(j,id,z,h,n);', '''            n=hist.add(j,id,z,h,n);
            if(j==5) {
                int lo,hi;
                check(bool(file>>lo>>hi) && 0<=lo && lo<hi && hi<=1024,"piece");
                Range cut{z*Q+lo*(Q/1024),z*Q+hi*(Q/1024)};
                check(pieces.emplace(array<int,4>{id,z,h,n},cut).second,"duplicate");
                subdivided[id]=1;
            }''')
    a = sub(a, 'const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {',
            (HERE / "pieces.hpp").read_text()+
            '\nconst Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {')
    a = sub(a, 'if(hist.has[id]) for(auto [z,b,n]:hist.bans[id]){',
            '''if(hist.has[id]) for(auto [z,b,n]:hist.bans[id]){
        if(subdivided[id] && pieces.count({id,z,b,n}))continue;''')
    a = sub(a, 'return a[0]==z && ((a[1]?by:bx)&hist.mask(a[2]));',
            '''return a[0]==z && ((a[1]?by:bx)&hist.mask(a[2]))
                && !(subdivided[id] && pieces.count({id,z,a[1],a[2]}));''')
    a = sub(a, '    int z=flip?D-1-f.z:f.z;',
            '''    int z=flip?D-1-f.z:f.z;
    Range target=f.rule==ban ? fraction(f.id,f.z,f.side,f.count)
                             : Range{f.z*Q,(f.z+1)*Q};
    if(flip) target={D*Q-target.hi,D*Q-target.lo};''')
    a = sub(a, 'Test test{x,y,sw?-1-k:k,z};', 'Test test{x,y,sw?-1-k:k,z,target};')
    a = sub(a, ' || hist.stop(pid,p,side,n)', '')
    a = sub(a, '            // These alarms fire', '''            if(hist.has[pid]) for(auto [z,h,c]:hist.bans[pid]){
                if(c>=0 && (side!=h || n!=c)) continue;
                auto w=fraction(pid,z,h,c);
                erase_part(q.need,w.lo,w.hi);
            }
            // These alarms fire''')
    a = sub(a, '#include "../2026-12-25-revisable/reroute/routes.hpp"', r)
    a = sub(a, '#include "../2026-12-25-revisable/reroute/replace.hpp"', f)
    a = sub(a, '#include "forest.hpp"', b)
    return a, (HERE / "forward.cpp").read_text()


def write(directory):
    paths = []
    for name, text in zip(('main', 'forward'), sources()):
        path = directory / (name+'.cpp')
        path.write_text(text)
        paths.append(path)
    return paths


if __name__ == '__main__':
    for p in write(Path(sys.argv[1])):
        print(p.name, sha256(p.read_bytes()).hexdigest())
