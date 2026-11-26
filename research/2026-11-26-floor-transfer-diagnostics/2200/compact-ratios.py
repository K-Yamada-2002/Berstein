from pathlib import Path
from fractions import Fraction as F
import json,sys
D=1<<48
def grid(stem):
 meta=json.loads(Path(stem+".json").read_text());r=F(meta['pitch'])
 a=Path(stem+".dat").read_text().splitlines()
 h=a[0].split();L,H,T,P=map(int,(h[3],h[4],h[5],h[6]));B=H-L+1
 def enc(k):
  x=D*r**k;return f"{x.__floor__()} {x.__ceil__()}"
 start=1+T+P
 assert a[start:start+B+1]==[enc(k) for k in range(L,H+2)]
 Path(stem+".dat.ratio-grid").write_text(f"{B}\n"+"\n".join(enc(k) for k in range(-B,B+1))+"\n")
for stem in sys.argv[1:]:grid(stem)
s=Path('incremental-search.cpp').read_text()
p=s.index(' assert(in);vector<vector<Rect>> rects(N);')
q=s.index(' vector<unsigned char> alive',p)
s=s[:p]+''' assert(in);
 auto started=chrono::steady_clock::now();
 std::ifstream relat(string(argv[1])+".ratio-grid");
 int bound; relat>>bound;
 if(!relat||bound!=B)throw runtime_error("relative grid missing or malformatted");
 vector<I> shift(2*B+1);
 for(auto&v:shift)relat>>v.l>>v.h;
 if(!relat)throw runtime_error("bad relative-grid enclosure");
 struct Relative{int u,w,child,lo,hi;};
 vector<vector<Relative>> offsets(S*S);
 for(int a=0;a<S;a++)for(int b=0;b<S;b++){
  auto&row=offsets[a*S+b];
  for(auto pair:pairs){
   int u=pair[0],w=pair[1];const auto&x=ext[a][u];const auto&y=ext[b][w];
   if(x.child<0||y.child<0||(pair[2]&&(!x.spine||!y.spine)))continue;
   int g=x.child*S+y.child;
   if(x.constant&&x.constant==y.constant){row.push_back({u,w,g,0,0});continue;}
   // Guard quotient before fixed-point conversion; out-of-bound ratios
   // cannot have a cover for any of the actual parent bins anyway.
   if(W(y.scale.l)*D<W(shift.front().h)*x.scale.h ||
      W(y.scale.h)*D>W(shift.back().l)*x.scale.l)continue;
   I f=divi(y.scale,x.scale);
   auto i=upper_bound(shift.begin(),shift.end(),f.l,[](Z a,I cut){return a<cut.h;});
   auto j=lower_bound(shift.begin(),shift.end(),f.h,[](I cut,Z a){return cut.l<a;});
   if(i==shift.begin()||j==shift.end())continue;
   int lo=int(i-shift.begin())-B-1,hi=int(j-shift.begin())-B;
   assert(lo<=hi);
   row.push_back({u,w,g,lo,hi});
  }
 }
'''+s[q:]
s=s.replace('   auto child_band_bits=[&](const auto& table,const Rect& rect){\n     int lev=lg[rect.hi-rect.lo+1];\n     return table[lev][rect.child*B+rect.lo]&table[lev][rect.child*B+rect.hi-(1<<lev)+1];\n   };','''   int k=cell%B;
   auto &rectangles=offsets[cell/B];
   auto child_band_bits=[&](const auto& table,const Relative& rect)->uint64_t{
     int lo=k+rect.lo,hi=k+rect.hi;
     if(lo<0||hi>=B)return 0;
     int lev=lg[hi-lo+1];
     return table[lev][rect.child*B+lo]&table[lev][rect.child*B+hi-(1<<lev)+1];
   };''')
s=s.replace('for(auto& rect:rects[cell])','for(auto& rect:rectangles)')
s=s.replace('int g=cell/B,a=g/S,b=g%S,k=cell%B;','int g=cell/B,a=g/S,b=g%S;')
s=s.replace('for(const auto&rect:rects[cell])','for(const auto&rect:rectangles)')
s=s.replace('rect.child,rect.lo,rect.hi','rect.child,k+rect.lo,k+rect.hi')
assert 'rects' not in s
Path('offset-search.cpp').write_text(s)
