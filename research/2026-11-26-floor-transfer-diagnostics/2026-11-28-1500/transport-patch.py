"""Keep original sound bounds by default; rotate exact 2x2 transport under a trial switch."""
from pathlib import Path
s=Path("cached-sweep.cpp").read_text()
a=s.index('Z diff_lo(')
b=s.index('struct Rect',a)
s=s[:b]+'''// Both extreme transports from the pinned independent Graph V1 audit.
bool sharp_transport=false;
Z diff_tight(const Side& s,const Ext& x,Z tx,const Ext& y,Z ty) {
 array<int,4> ix{};array<Z,4> c{};int n=0;
 auto ins=[&](int i,Z t){for(int j=0;j<n;++j)if(ix[j]==i){c[j]+=t;return;}ix[n]=i;c[n++]=t;};
 ins(x.x[0],D-tx);ins(x.x[1],tx);ins(y.x[0],ty-D);ins(y.x[1],-ty);
 array<int,2> p{},q{};array<Z,2> A{},B{};int np=0,nq=0;
 for(int i=0;i<n;++i)if(c[i]>0){p[np]=ix[i];A[np++]=c[i];}else if(c[i]<0){q[nq]=ix[i];B[nq++]=-c[i];}
 assert(np<=2&&nq<=2);
 if(!np){assert(!nq);return 0;}
 Z result=numeric_limits<Z>::min();int M=s.tails.size();
 for(int r=0;r<(nq==2?2:1);++r){
   auto aa=A,bb=B;W sum=0;int i=0,j=0;
   while(i<np&&j<nq){
     int k=r?nq-1-j:j;Z m=min(aa[i],bb[k]);
     sum+=W(m)*s.deltas[p[i]*M+q[k]].l;aa[i]-=m;bb[k]-=m;
     if(!aa[i])++i;if(!bb[k])++j;
   }
   assert(i==np&&j==nq);
   result=max(result,down(sum,D));
 }
 return result;
}
''' +s[b:]
s=s.replace('Z diff_lo(', 'Z diff_greedy(').replace('diff_lo(', 'diff_bound(')
u=s.index('struct Rect')
s=s[:u]+'''Z diff_bound(const Side& s,const Ext& x,Z tx,const Ext& y,Z ty) {
  return sharp_transport?diff_tight(s,x,tx,y,ty):diff_greedy(s,x,tx,y,ty);
}
'''+s[u:]
s=s.replace(' bool verification_only=argc==4;',''' bool verification_only=argc==4;
 sharp_transport=getenv("V1_TIGHT_TRANSPORT")!=nullptr;
 int front_limit=8;
 if(const char* v=getenv("V1_FRONT_LIMIT"))front_limit=stoi(v);
 assert(front_limit>=8);''')
s=s.replace('if(current.front.size()>8)current.front.resize(8)','if(current.front.size()>size_t(front_limit))current.front.resize(front_limit)')
s=s.replace('iota(work.begin(),work.end(),0);int round=0;', '''iota(work.begin(),work.end(),0);int round=0;
 if(const char* lo=getenv("V1_SAMPLE_GEOM_LO")){
  assert(round_limit==1 && !verification_only);
  int left=stoi(lo),right=stoi(getenv("V1_SAMPLE_GEOM_HI"));
  assert(0<=left&&left<right&&right<=S*S);
  work.resize((right-left)*B);iota(work.begin(),work.end(),left*B);
 }''')
assert s.count('diff_bound(')==5 and 'left*B' in s
Path('cached-transport.cpp').write_text(s)
