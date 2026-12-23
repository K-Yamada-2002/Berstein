"""State-adaptive shape subdivision for the exact dependency experiment."""
from pathlib import Path
s=Path('local/mutable.hpp').read_text()
q='vector<int> shape_slots(const Side& s, Range w) {'
assert s.count(q)==1
s=s.replace(q,'''Int shape_pitch=Q/200;
int shape_parts(const Side& s) {
    int g=1;
    while (g<G && s.shape.hi-s.shape.lo>g*shape_pitch)g*=2;
    return g;
}
vector<int> shape_slots(const Side& s, Range w) {
    int gs=shape_parts(s);''')
s=s.replace('for(int a=0;a<G;a++) {\n        Int l=shape(s,a*(S/G)), h=shape(s,(a+1)*(S/G));',
            'for(int a=0;a<gs;a++) {\n        Int l=shape(s,a*(S/gs)), h=shape(s,(a+1)*(S/gs));')
Path('hybrid/mutable.hpp').write_text(s)
for f in ('watched','frozen','layers'):
 s=Path(f'local/{f}.cpp').read_text()
 s=s.replace('    load(argv[1],argv[2]);','''    load(argv[1],argv[2]);
    if(const char* e=std::getenv("SHAPE_PITCH_DEN")) {
        int n=stoi(e);
        check(n>=1 && n<=10000,"shape pitch");
        shape_pitch=Q/n;
    }
    check((G&(G-1))==0,"shape grid must be a power of two");''')
 s=s.replace('        Query q{g/2/N,g/2%N,g%2,','''        int gx=shape_parts(sides[g/2/N]),gy=shape_parts(sides[g/2%N]);
        check(x<gx&&y<gy,"shape index out of adaptive grid");
        Query q{g/2/N,g/2%N,g%2,''')
 s=s.replace('{x*S/G,(x+1)*S/G},{y*S/G,(y+1)*S/G}', '{x*S/gx,(x+1)*S/gx},{y*S/gy,(y+1)*S/gy}')
 if f=='layers':
  k='        return Query{g/2/N,g/2%N,g%2,'
  assert k in s
  s=s.replace(k,"        int gx=shape_parts(sides[g/2/N]),gy=shape_parts(sides[g/2%N]);\n"
                "        check(a.x<gx&&a.y<gy,\"shape index out of adaptive grid\");\n"+k)
  s=s.replace('{a.x*S/G,(a.x+1)*S/G},{a.y*S/G,(a.y+1)*S/G}',
              '{a.x*S/gx,(a.x+1)*S/gx},{a.y*S/gy,(a.y+1)*S/gy}')
 Path(f'hybrid/{f}.cpp').write_text(s)
