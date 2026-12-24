// Parent-region inverse union, floating candidate only. Boundaries of available
// regions are encoded by exact reconstructible child excluded-edge constraints.
double area(const Poly&P){double v=0;for(int i=0;i<(int)P.size();i++){auto a=P[i],b=P[(i+1)%P.size()];v+=a.x*b.y-a.y*b.x;}return v/2;}
Plane plane(P a,P b){return{a.y-b.y,b.x-a.x,a.x*b.y-a.y*b.x};}
Plane addp(Plane a,Plane b,double k=1){return{a.x+k*b.x,a.y+k*b.y,a.b+k*b.b};}
Plane scalep(Plane a,double k){return{a.x*k,a.y*k,a.b*k};}
Poly clipP(const Poly&P0,Plane h){
 if(P0.empty())return {};
 double n=hypot(h.x,h.y);if(n<1e-30){return h.b>=0?P0:Poly{};}
 Poly R;for(int i=0;i<(int)P0.size();i++){
   auto a=P0[i],b=P0[(i+1)%P0.size()];double u=val(h,a),v=val(h,b);
   if(u>=0)R.push_back(a);
   if((u>0&&v<0)||(u<0&&v>0)){double t=u/(u-v);R.push_back({a.x+t*(b.x-a.x),a.y+t*(b.y-a.y)});}
 }
 if(R.size()<3||area(R)<1e-13)return {};return R;
}
vector<Poly> subtractP(Poly R,const Poly&V){
 Poly X=R;for(int k=0;k<(int)V.size()&&!X.empty();k++)X=clipP(X,plane(V[k],V[(k+1)%V.size()]));
 if(X.empty())return{R};
 vector<Poly> out;
 for(int k=0;k<(int)V.size();k++){auto h=plane(V[k],V[(k+1)%V.size()]);auto U=clipP(R,scalep(h,-1));if(!U.empty())out.push_back(move(U));R=clipP(R,h);if(R.empty())break;}
 return out;
}
struct Con{int l,r;long k;int e;};
struct Frag{Poly P;vector<Con> C;};
struct PolygonProof{int a,b;vector<Con> C;vector<long> dep;};
struct InvPart{int pi,ti,ps;vector<PolygonProof> pieces;};
using InvProof=vector<InvPart>;
long invtrials=0,invavailable=0;
Poly imageH(const Piece&M,const Poly&P0){
 Poly V;for(auto&m:M.m)for(auto p:P0){double d=val(m.D,p);if(d<=0)return{};V.push_back({val(m.X,p)/d,val(m.Y,p)/d});}
 return convex(V);
}
void missing(long k,const Tri&T,const Poly&H,vector<long>&out){
 if(!overlap(H,T))return;
 long ck=canon(k);
 if(!alive[actual(base(ck))]||dead.count(ck)){out.push_back(k);return;}
 if(splits.count(ck)){auto sub=divide(T);for(int i=0;i<4;i++)missing(key(base(k),node(k)*4+i),sub[i],H,out);}
 else if(innerMask&&!innerMask->count(ck))out.push_back(k);
}
bool captureP(const Move&M,const Poly&P0,vector<long>&ds){
 for(auto&C:M.parts){
  auto H=imageH(C,P0);if(H.size()<3)return false;
  double xl=Q,xh=0,yl=Z,yh=0;
  for(auto p:H){if(p.x < -1e-8||p.x>Q+1e-8||p.y < -1e-8||p.y>Z+1e-8)return false;xl=min(xl,p.x);xh=max(xh,p.x);yl=min(yl,p.y);yh=max(yh,p.y);}
  size_t n=ds.size();
  for(int x=max(0,int(floor(xl-EPS)));x<=min(Q-1,int(floor(xh+EPS)));x++)
   for(int y=max(0,int(floor(yl-EPS)));y<=min(Z-1,int(floor(yh+EPS)));y++)
    for(int t=0;t<2;t++)if(!capture(key(sb(id(M.cg,x,y,t),C.l,C.r)),symtri(M.cg,x,y,t),H,ds))return false;
  if(ds.size()==n)return false;
 }
 sort(ds.begin(),ds.end());ds.erase(unique(ds.begin(),ds.end()),ds.end());return !ds.empty();
}
vector<Frag> availableP(const Move&M,const Poly&T){
 ++invtrials;
 Poly P=T;
 for(auto&C:M.parts)for(auto&m:C.m){
  if(any_of(T.begin(),T.end(),[&](auto p){return val(m.D,p)<=0;}))return {};
  for(auto h:{m.X,addp(scalep(m.D,Q),m.X,-1),m.Y,addp(scalep(m.D,Z),m.Y,-1)}){
   P=clipP(P,h);if(P.empty())return{};
  }
 }
 vector<Frag> R{{P,{}}};
 for(auto&C:M.parts){
  auto H=imageH(C,P);if(H.size()<3)return{};
  double xl=Q,xh=0,yl=Z,yh=0;for(auto p:H){xl=min(xl,p.x);xh=max(xh,p.x);yl=min(yl,p.y);yh=max(yh,p.y);}
  int x0=max(0,int(floor(xl-EPS))),x1=min(Q-1,int(floor(xh+EPS))),y0=max(0,int(floor(yl-EPS))),y1=min(Z-1,int(floor(yh+EPS)));
  if(x1-x0>20||y1-y0>120)return{};
  vector<long> holes;
  for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++)for(int t=0;t<2;t++)
   missing(key(sb(id(M.cg,x,y,t),C.l,C.r)),symtri(M.cg,x,y,t),H,holes);
  // Sequential elimination by separating along one edge of each missing
  // triangle. This may discard points separated by some other axis.
  if(holes.size()>200)return {};
  for(long k:holes){
    Tri U=domain(k);vector<Frag> next;
    for(auto&F:R){
      auto I=imageH(C,F.P);
      if(I.size()>=3&&!overlap(I,U)){next.push_back(move(F));continue;}
      bool all=false;
      for(int e=0;e<3;e++){
       auto h=plane(U[e],U[(e+1)%3]);Poly V=F.P;
       for(auto&m:C.m){auto g=addp(addp(scalep(m.X,-h.x),m.Y,-h.y),m.D,-h.b);V=clipP(V,g);if(V.empty())break;}
       if(V.empty())continue;
       Frag N{move(V),F.C};N.C.push_back({C.l,C.r,k,e});next.push_back(move(N));
       if(abs(area(next.back().P)-area(F.P))<1e-13){all=true;break;}
      }
      (void)all;
    }
    if(next.empty())return{};
    if(next.size()>32){sort(next.begin(),next.end(),[](auto&a,auto&b){return area(a.P)>area(b.P);});next.resize(32);}
    R=move(next);
  }
 }
 return R;
}
bool invcover(const Tri&T,vector<Move>&M,vector<PolygonProof>&out){
 Poly P(T.begin(),T.end());vector<Poly> remaining{P};
 for(auto&m:M){
  auto R=availableP(m,P);if(R.empty())continue;
  for(auto&F:R){
   vector<Poly> after;for(auto&V:remaining){auto N=subtractP(V,F.P);for(auto&U:N)after.push_back(move(U));}
   double beforeA=0,afterA=0;for(auto&V:remaining)beforeA+=area(V);for(auto&V:after)afterA+=area(V);
   if(beforeA-afterA<1e-12)continue;
   vector<long> deps;if(!captureP(m,F.P,deps))continue;
   ++invavailable;out.push_back({m.a,m.b,move(F.C),move(deps)});remaining=move(after);
   if(remaining.empty())return true;
   if(remaining.size()>256)return false;
  }
 }
 return false;
}
bool invcertify(long target,InvProof&out){
 Cell B=dec(actual(base(target)));Tri T=domain(target);int li=lb(base(target)),ri=rb(base(target));
 for(int ps:PS==SHAPE_SPLIT?vector<int>{PS}:vector<int>{PS,SHAPE_SPLIT}){
  out.clear();bool ok=true;
  for(int i=0;i<ps&&ok;i++)for(int j=0;j<ps&&ok;j++){
   double l=bin(B.i,li),h=bin(B.i,li+1),r=bin(B.j,ri),t=bin(B.j,ri+1);
   Shape p{l+(h-l)*i/ps,l+(h-l)*(i+1)/ps,r+(t-r)*j/ps,r+(t-r)*(j+1)/ps};
   auto M=moves(B,p);InvPart part{i,j,ps,{}};
   if(!invcover(T,M,part.pieces))ok=false;else out.push_back(move(part));
  }
  if(ok)return true;
 }
 return false;
}
void emit_inv(ostream&g,long k,const InvProof&out){
 g<<k<<" "<<out.size()<<endl;
 for(auto&p:out){g<<p.pi<<" "<<p.ti<<" "<<p.ps<<" "<<p.pieces.size()<<endl;
  for(auto&F:p.pieces){
   g<<F.a<<" "<<F.b<<" "<<F.C.size()<<" "<<F.dep.size()<<endl;
   for(auto C:F.C)g<<C.l<<" "<<C.r<<" "<<C.k<<" "<<C.e<<endl;
   for(auto d:F.dep)g<<d<<" ";g<<endl;
  }
 }
}
