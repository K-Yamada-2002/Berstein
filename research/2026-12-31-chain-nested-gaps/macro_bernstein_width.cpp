// Discovery only: real-width normalized macro return covers. Exact independent checker separate.
#include <bits/stdc++.h>
using namespace std;
struct E{int dst;string w;double a,b,c,d;int odd,len;double l[2],h[2],vmin,vmax,vmid,xlo,xhi;};
struct S{string name;double lo,hi,rlo,rhi;vector<E> edges;};
vector<S> S0;
int A,Q,Z,B,SS=4,TT=8,MAXNODES=15; double q0,dq;
using Bits=vector<uint64_t>; struct R{int l,h;};
using Runs=vector<R>;
vector<Bits> mask;vector<unordered_map<long,Runs>> cache;
const vector<Bits>* altMask=nullptr;vector<unordered_map<long,Runs>>* altCache=nullptr;
long gidx(int i,int j,int s){return ((long)i*A+j)*2+s;}
long row(long g,int q){return g*Q+q;}
bool get(const Bits&B,int i){return B[i/64]>>(i%64)&1;}
void setb(Bits&B,int i){B[i/64]|=1ULL<<(i%64);}
bool anybits(const Bits&B){return any_of(B.begin(),B.end(),[](auto x){return x;});}
long countb(const Bits&B){long t=0;for(auto x:B)t+=__builtin_popcountll(x);return t;}
Runs runs(const Bits&B){Runs a;int t=-1;for(int i=0;i<=Z;i++){bool h=i<Z&&get(B,i);if(h&&t<0)t=i;if(!h&&t>=0){a.push_back({t,i});t=-1;}}return a;}
const Runs&common(long g,int l,int h){
 auto&V=altMask?*altMask:mask;auto&U=altCache?(*altCache)[g]:cache[g];long k=long(l)*Q+h-1;auto it=U.find(k);if(it!=U.end())return it->second;
 Bits b=V[row(g,l)];for(int q=l+1;q<h;q++)for(int j=0;j<B;j++)b[j]&=V[row(g,q)][j];
 return U.emplace(k,runs(b)).first->second;
}
double F(const E&e,double x){return (e.a*x+e.b)/(e.c*x+e.d);}
double P(const S&s,double r,double x){return (x-s.lo)/(s.hi-s.lo)*(1+r*s.hi)/(1+r*x);}
// Positive Bernstein coefficient ratios of the two quadratic products.
// Enclose v(r) jointly rather than multiplying independent factor bounds.
pair<double,double> widthB(double a,double b,double l,double h,double r,double t){
 double x=1+r*a,y=1+r*b,z=1+t*a,w=1+t*b;
 double X=1+r*l,Y=1+r*h,Z=1+t*l,W=1+t*h;
 double v=(h-l)/(b-a);
 double c0=v*x*y/(X*Y),c1=v*(x*w+z*y)/(X*W+Z*Y),c2=v*z*w/(Z*W);
 return {min({c0,c1,c2}), max({c0,c1,c2})};
}
void init(string path){
 ifstream f(path);double unit;f>>A>>unit;S0.resize(A);
 for(int i=0;i<A;i++){
    auto&s=S0[i];int n;f>>s.name>>s.lo>>s.hi>>s.rlo>>s.rhi>>n;
    s.lo/=unit;s.hi/=unit;s.rlo/=unit;s.rhi/=unit;
    for(int j=0;j<n;j++){E e;f>>e.dst>>e.w>>e.a>>e.b>>e.c>>e.d;e.len=e.w=="~"?0:e.w.size();e.odd=e.len%2;s.edges.push_back(e);}
 }
 assert(f);
 for(int i=0;i<A;i++){
  auto&s=S0[i];s.edges.push_back(E{i,"-",1,0,0,1,0,0});
  for(auto&e:s.edges){auto&t=S0[e.dst];double l=F(e,t.lo),h=F(e,t.hi);if(l>h)swap(l,h);
   assert(l>=s.lo-1e-9&&h<=s.hi+1e-9);
   e.xlo=l;e.xhi=h;double r0=s.rlo,r1=s.rhi;
   for(int k=0;k<2;k++){double r=k?r1:r0;e.l[k]=P(s,r,l);e.h[k]=P(s,r,h);}
   double A0=(1+r0*s.lo)/(1+r0*l),A1=(1+r1*s.lo)/(1+r1*l);
   double B0=(1+r0*s.hi)/(1+r0*h),B1=(1+r1*s.hi)/(1+r1*h);
   double v=(h-l)/(s.hi-s.lo);
   auto vb=widthB(s.lo,s.hi,l,h,r0,r1);e.vmin=max(v*A1*B0,vb.first);e.vmax=min(v*A0*B1,vb.second);e.vmid=(e.vmin+e.vmax)/2;
   assert(e.vmin>0&&e.vmax+1e-14>=e.vmin);
  }
 }
}
struct M{int a,b;double minrat,maxrat;};
vector<M> moves(const S&L,const S&R){
 vector<M> m;for(int a=0;a<(int)L.edges.size();a++)for(int b=0;b<(int)R.edges.size();b++){
 auto&l=L.edges[a];auto&r=R.edges[b];if(l.w=="-"&&r.w=="-")continue;
 // ratio prune across all parent q's; loose by 1e-10 for candidate.
 double lr=r.vmin/l.vmax,hr=r.vmax/l.vmin;
 if(hr<q0/(1-q0)*q0/(1-q0)*.9999999999||lr>(1-q0)/q0*(1-q0)/q0*1.0000000001)continue;
 m.push_back({a,b,lr,hr});
 }
 sort(m.begin(),m.end(),[&](auto a,auto b){
 auto k=[&](auto&m){auto&l=L.edges[m.a];auto&r=R.edges[m.b];return make_tuple(max(l.len,r.len),l.len+r.len,-min(l.vmid,r.vmid));};
 return k(a)<k(b);
 });return m;
}
double qchild(double q,double r){return q*r/(1-q+q*r);}
struct D{double l,h;int a,b,cl,ch,zl,zh;};
struct I{double l,h;};
vector<I> merge(const vector<D>&V){
 vector<I>a;for(auto&v:V)if(v.l<v.h)a.push_back({v.l,v.h});sort(a.begin(),a.end(),[](auto x,auto y){return x.l<y.l;});vector<I>u;
 for(auto v:a)if(!u.empty()&&v.l<=u.back().h+1e-14)u.back().h=max(u.back().h,v.h);else u.push_back(v);return u;
}
bool covered(const vector<I>&V,double a,double b){
 auto it=upper_bound(V.begin(),V.end(),a+1e-14,[](double v,auto I){return v<I.l;});if(it==V.begin())return false;--it;return it->h>=b-1e-14;
}
bool allcovered(const vector<I>&V,const Runs&W){for(auto w:W)if(!covered(V,double(w.l)/Z,double(w.h)/Z))return false;return true;}
long evals=0,pairs=0,tightBefore=0,tightAfter=0;
struct EV{double l[2],h[2],vmin,vmax;};
vector<vector<vector<EV>>> es;
int ei(int l,int h){return l*(SS+1)+h;}
void makeEval(){
 es.resize(A);
 for(int i=0;i<A;i++){
 auto&s=S0[i];es[i].resize((SS+1)*(SS+1));
 for(int a=0;a<SS;a++)for(int b=a+1;b<=SS;b++){
  if((b-a)&(b-a-1))continue;
  if(a%(b-a))continue;
  auto&V=es[i][ei(a,b)];V.reserve(s.edges.size());
  double r0=s.rlo+(s.rhi-s.rlo)*a/SS,r1=s.rlo+(s.rhi-s.rlo)*b/SS;
  for(auto&e:s.edges){
   double l=e.xlo,h=e.xhi;
   EV z;
   for(int k=0;k<2;k++){double r=k?r1:r0;z.l[k]=P(s,r,l);z.h[k]=P(s,r,h);}
   double v=(h-l)/(s.hi-s.lo),A0=(1+r0*s.lo)/(1+r0*l),A1=(1+r1*s.lo)/(1+r1*l);
   double B0=(1+r0*s.hi)/(1+r0*h),B1=(1+r1*s.hi)/(1+r1*h);
   auto vb=widthB(s.lo,s.hi,l,h,r0,r1);z.vmin=max(v*A1*B0,vb.first);z.vmax=min(v*A0*B1,vb.second);V.push_back(z);
  }
 }
 }
}
struct Box{int al,ah,bl,bh,ql,qh;};
pair<Bits,vector<D>> testbox(long g,int q,const vector<M>&mm,const Bits&old,Box b0){
 Bits next(B);if(!anybits(old))return{next,{}};
 int s=g%2,i=g/2/A,j=g/2%A;
 auto&L=S0[i];auto&R0=S0[j];
 auto W=runs(old);double yl=double(W.front().l)/Z,yh=double(W.back().h)/Z;
 double u=q0+dq*(q+double(b0.ql)/TT),v=q0+dq*(q+double(b0.qh)/TT);
 const auto &LE=es[i][ei(b0.al,b0.ah)], &RE=es[j][ei(b0.bl,b0.bh)];
 assert(LE.size()==L.edges.size()&&RE.size()==R0.edges.size());
 vector<D> V;vector<I> U;int since=0;
 for(auto m:mm){
    pairs++; auto&l=L.edges[m.a];auto&r=R0.edges[m.b];
    auto&le=LE[m.a];auto&re=RE[m.b];double x=qchild(u,re.vmin/le.vmax),y=qchild(v,re.vmax/le.vmin);
    if(x<q0-1e-12||y>1-q0+1e-12)continue;
    int cl=max(0,int(floor((x-q0)/dq+1e-10))),ch=min(Q,int(ceil((y-q0)/dq-1e-10)));
    if(cl>=ch)continue;
    // Check broad actual location vs active parent y-range before child lookup.
    double l0=le.l[0],l1=le.l[1],lh0=le.h[0],lh1=le.h[1];
    double r0=s?1-re.h[0]:re.l[0],r1=s?1-re.h[1]:re.l[1],rh0=s?1-re.l[0]:re.h[0],rh1=s?1-re.l[1]:re.h[1];
    auto eval=[&](double t,int k){double a=(k?l1:l0)*(1-t)+(k?lh1:lh0)*t,b=(k?r1:r0)*(1-t)+(k?rh1:rh0)*t;return array<double,2>{a,b};};
    // Since monotone: left increase, right increase iff s==0.
    auto low=[&](double t){double a=l1+(lh1-l1)*t,b=s?r0+(rh0-r0)*t:r1+(rh1-r1)*t;return max((1-u)*a+u*b,(1-v)*a+v*b);};
    auto high=[&](double t){double a=l0+(lh0-l0)*t,b=s?r1+(rh1-r1)*t:r0+(rh0-r0)*t;return min((1-u)*a+u*b,(1-v)*a+v*b);};
    if(high(1)<=yl||low(0)>=yh||high(1)<=low(0))continue;
    if(!U.empty()&&covered(U,low(0),high(1)))continue;
    long cg=gidx(l.dst,r.dst,s^l.odd^r.odd);
    auto&C=common(cg,cl,ch);
    for(auto w:C){evals++;int a=w.l,b=w.h;
        double ta=double(l.odd?Z-b:a)/Z,tb=double(l.odd?Z-a:b)/Z;
        double lo=low(ta),hi=high(tb);
        if(lo>=hi||hi<=yl||lo>=yh||covered(U,lo,hi))continue;
        V.push_back({lo,hi,m.a,m.b,cl,ch,a,b});since++;
    }
    if(since>=24){U=merge(V);since=0;if(allcovered(U,W))break;}
 }
 U=merge(V);
 for(auto w:W)for(int z=w.l;z<w.h;z++)if(covered(U,double(z)/Z,double(z+1)/Z))setb(next,z);
 // Greedy sufficient set per retained run, clipping nothing. Recompute against final table later if needed.
 vector<D> proof;sort(V.begin(),V.end(),[](auto a,auto b){return a.l<b.l||(a.l==b.l&&a.h>b.h);});
 for(auto w:runs(next)){
  double x=double(w.l)/Z, y=double(w.h)/Z;size_t p=0;
  while(x<y-1e-14){int best=-1;double hi=x;while(p<V.size()&&V[p].l<=x+1e-14){if(V[p].h>hi){best=p;hi=V[p].h;}p++;}if(best<0){cerr<<"bad greedy "<<g<<" "<<q<<" "<<x<<"\n";return {next,{}};}
    D d=V[best];auto&l=L.edges[d.a];auto&r=R0.edges[d.b];auto&le=LE[d.a];auto&re=RE[d.b];
    double tlo=1e10,thi=-1e10,end=min(hi,y);
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(double qq:{u,v}){
      double a=le.l[i],b=le.h[i],c=s?1-re.h[j]:re.l[j],w=s?1-re.l[j]:re.h[j];
      double lo=(1-qq)*a+qq*c,h=(1-qq)*b+qq*w;assert(h>lo);
      double zlo=(x-lo)/(h-lo),zhi=(end-lo)/(h-lo);
      if(l.odd){double t=1-zhi;zhi=1-zlo;zlo=t;}
      tlo=min(tlo,zlo);thi=max(thi,zhi);
    }
    tightBefore+=(long)(d.ch-d.cl)*(d.zh-d.zl);
    int zl=max(d.zl,int(floor(tlo*Z-1e-9))),zh=min(d.zh,int(ceil(thi*Z+1e-9)));
    if(zl<zh){
      double ta=double(l.odd?Z-zh:zl)/Z,tb=double(l.odd?Z-zl:zh)/Z;
      double lo=-1e10,h=1e10;
      for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(double qq:{u,v}){
        double a=le.l[i],b=le.h[i],c=s?1-re.h[j]:re.l[j],w=s?1-re.l[j]:re.h[j];
        lo=max(lo,(1-qq)*(a+(b-a)*ta)+qq*(c+(w-c)*ta));
        h=min(h,(1-qq)*(a+(b-a)*tb)+qq*(c+(w-c)*tb));
      }
      if(lo<=x+1e-14&&h>=end-1e-14){d.zl=zl;d.zh=zh;d.l=lo;d.h=h;}
    }
    tightAfter+=(long)(d.ch-d.cl)*(d.zh-d.zl);
    proof.push_back(d);x=hi;}
 }
 return{next,proof};
}

struct Node{Box b;vector<D> P;int split=-1;unique_ptr<Node>L,R;};
struct Ret{Bits keep;unique_ptr<Node> node;};
long boxcount=0,refined=0;
Ret rec(long g,int q,const vector<M>&mm,const Bits&old,Box b,int budget,bool receipt=false){
 auto node=make_unique<Node>();node->b=b;boxcount++;
 auto [keep,p]=testbox(g,q,mm,old,b);
 if(receipt)node->P=move(p);
 Bits missing=old;for(int j=0;j<B;j++)missing[j]&=~keep[j];
 if(!anybits(missing)||budget<=1)return{move(keep),move(node)};
 int i=g/2/A,j=g/2%A;auto&L=S0[i];auto&R=S0[j];
 double qx=(b.qh-b.ql)*dq/TT,rx=(b.ah-b.al)*(L.rhi-L.rlo)/SS/5,tx=(b.bh-b.bl)*(R.rhi-R.rlo)/SS/5;
 if(b.qh-b.ql==1)qx=-1;if(b.ah-b.al==1)rx=-1;if(b.bh-b.bl==1)tx=-1;
 if(max({qx,rx,tx})<0)return{move(keep),move(node)};
 int dim=qx>=max(rx,tx)?2:rx>=tx?0:1;
 Box a=b,c=b;
 if(dim==0)a.ah=c.al=(b.al+b.ah)/2;
 if(dim==1)a.bh=c.bl=(b.bl+b.bh)/2;
 if(dim==2)a.qh=c.ql=(b.ql+b.qh)/2;
 int n=(budget-1)/2;refined++;
 auto r1=rec(g,q,mm,missing,a,n,receipt);
 if(!anybits(r1.keep))return{move(keep),move(node)};
 auto r2=rec(g,q,mm,r1.keep,c,n,receipt);
 bool success=false;for(int j=0;j<B;j++){uint64_t v=r1.keep[j]&r2.keep[j];keep[j]|=v;success|=bool(v);}
 if(success&&receipt){node->split=dim;node->L=move(r1.node);node->R=move(r2.node);}
 return{move(keep),move(node)};
}
void emit(ostream&h,const Node&n){
 auto b=n.b;
 h<<b.al<<" "<<b.ah<<" "<<b.bl<<" "<<b.bh<<" "<<b.ql<<" "<<b.qh<<" "<<n.split<<" "<<n.P.size()<<"\n";
 for(auto v:n.P)h<<v.a<<" "<<v.b<<" "<<v.cl<<" "<<v.ch<<" "<<v.zl<<" "<<v.zh<<"\n";
 if(n.split>=0){emit(h,*n.L);emit(h,*n.R);}
}

vector<I> intersect(const vector<I>&A,const vector<I>&B){
 vector<I> C;size_t i=0,j=0;
 while(i<A.size()&&j<B.size()){double l=max(A[i].l,B[j].l),h=min(A[i].h,B[j].h);if(l<=h)C.push_back({l,h});double a=A[i].h,b=B[j].h;if(a<=b)i++;if(b<=a)j++;}
 return C;
}
vector<I> unite(vector<I> a,const vector<I>&b){
 a.insert(a.end(),b.begin(),b.end());sort(a.begin(),a.end(),[](auto x,auto y){return x.l<y.l;});vector<I>out;
 for(auto v:a)if(!out.empty()&&v.l<=out.back().h+1e-14)out.back().h=max(out.back().h,v.h);else out.push_back(v);return out;
}
bool still(long g,const D&d){
 int s=g%2,i=g/2/A,j=g/2%A;const E&l=S0[i].edges[d.a],&r=S0[j].edges[d.b];const auto&C=common(gidx(l.dst,r.dst,s^l.odd^r.odd),d.cl,d.ch);
 return any_of(C.begin(),C.end(),[&](auto x){return x.l<=d.zl&&d.zh<=x.h;});
}
vector<I> valid(long g,Node&node){
 auto&V=node.P;V.erase(remove_if(V.begin(),V.end(),[&](auto&d){return !still(g,d);}),V.end());
 auto C=merge(V);
 if(node.split>=0){auto a=valid(g,*node.L),b=valid(g,*node.R);C=unite(move(C),intersect(a,b));
  if(a.empty()||b.empty()){node.split=-1;node.L.reset();node.R.reset();}
 }
 return C;
}
Bits certified(long g,Node&node,const Bits&old){
 auto C=valid(g,node);Bits b(B);for(int z=0;z<Z;z++)if(get(old,z)&&covered(C,double(z)/Z,double(z+1)/Z))setb(b,z);return b;
}
long mirror(long k){int q=k%Q;long g=k/Q;int s=g%2,i=g/2/A,j=g/2%A;return row(gidx(j,i,s),Q-1-q);}
Bits flip(const Bits&b,int s){if(!s)return b;Bits c(B);for(int z=0;z<Z;z++)if(get(b,z))setb(c,Z-1-z);return c;}
void save(string out,const vector<Bits>&m){
 ofstream f(out,ios::binary);f<<A<<" "<<Q<<" "<<Z<<" "<<setprecision(15)<<q0<<endl;
 for(auto&b:m)for(int z=0;z<Z;z++)f.put(get(b,z));
}
vector<D> mirrorproof(long k,const vector<D>&V){
 int q=k%Q;long g=k/Q;int s=g%2,i=g/2/A,j=g/2%A;vector<D> W;
 for(auto v:V){auto&l=S0[i].edges[v.a];auto&r=S0[j].edges[v.b];int cs=s^l.odd^r.odd;
   W.push_back({s?1-v.h:v.l,s?1-v.l:v.h,v.b,v.a,Q-v.ch,Q-v.cl,cs?Z-v.zh:v.zl,cs?Z-v.zl:v.zh});}
 return W;
}
int main(int argc,char**argv){
 assert(argc==10||argc==11);init(argv[1]);Q=stoi(argv[2]);Z=stoi(argv[3]);q0=stod(argv[4]);int R=stoi(argv[5]);string out=argv[6];SS=stoi(argv[7]);TT=stoi(argv[8]);MAXNODES=stoi(argv[9]);assert((SS&(SS-1))==0&&(TT&(TT-1))==0);dq=(1-2*q0)/Q;B=(Z+63)/64;assert(Q%2==0&&Z>0&&q0>0&&q0<.5);
 long n=2L*A*A*Q;mask.assign(n,Bits(B));
 for(auto&b:mask)for(int z=0;z<Z;z++)setb(b,z);
 if(argc==11){ifstream f(argv[10],ios::binary);int a,q,z;double ql;f>>a>>q>>z>>ql;assert(a==A&&q==Q&&z==Z&&ql==q0);f.get();for(auto&b:mask){b.assign(B,0);for(int y=0;y<Z;y++){char v;assert(f.get(v));if(v)setb(b,y);}}}
 for(long k=0;k<n;k++)if(k<mirror(k)){auto b=flip(mask[mirror(k)],(k/Q)%2);for(int j=0;j<B;j++)mask[k][j]&=b[j];mask[mirror(k)]=flip(mask[k],(k/Q)%2);}
 makeEval();auto start=clock();vector<vector<M>> M0(A*A);for(int i=0;i<A;i++)for(int j=0;j<A;j++)M0[i*A+j]=moves(S0[i],S0[j]);
 cout<<"states "<<A<<" q "<<Q<<" z "<<Z<<" pairs "<<M0[0].size()<<endl;
 vector<vector<unique_ptr<Node>>> proofCache(n);
 for(int round=0;round<R;round++){
  cache.assign(2*A*A,{});vector<Bits> nxt(n,Bits(B));
  long before=0,after=0,reused=0,reusedCells=0,trees=0;evals=0;pairs=0;boxcount=0;refined=0;tightBefore=0;tightAfter=0;
  for(long k=0;k<n;k++)if(k<mirror(k)){
    long g=k/Q;int s=g%2,i=g/2/A,j=g/2%A;before+=2*countb(mask[k]);
    auto& C=proofCache[k];Bits prior(B);vector<unique_ptr<Node>> validTrees;
    for(auto& t:C){auto bits=certified(g,*t,mask[k]);bool useful=false;for(int v=0;v<B;v++){useful|=(bits[v]&~prior[v])!=0;prior[v]|=bits[v];}
       if(useful)validTrees.push_back(move(t));}
    C=move(validTrees);long reusedN=countb(prior);reusedCells+=2*reusedN;
    Bits missing=mask[k];for(int v=0;v<B;v++)missing[v]&=~prior[v];
    if(anybits(missing)){
      auto res=rec(g,k%Q,M0[i*A+j],missing,{0,SS,0,SS,0,TT},MAXNODES,true);
      for(int v=0;v<B;v++)prior[v]|=res.keep[v];
      if(anybits(res.keep))C.push_back(move(res.node));
    }else reused++;
    trees+=C.size();nxt[k]=move(prior);nxt[mirror(k)]=flip(nxt[k],s);
    after+=2*countb(nxt[k]);}
  cout<<round<<" remain "<<after<<" drop "<<before-after<<" pairs "<<pairs<<" eval "<<evals<<" reusedRows "<<reused<<" reusedCells "<<reusedCells<<" trees "<<trees<<" donorCells "<<tightBefore<<"->"<<tightAfter<<" boxes "<<boxcount<<" refined "<<refined<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  mask=move(nxt); save(out+".mask",mask);
  if(!after)break;
  if(after==before){
     ofstream f(out+".proof");f<<n<<" "<<SS<<" "<<TT<<endl;
     for(long k=0;k<n;k++)if(k<mirror(k)){auto&V=proofCache[k];f<<k<<" "<<V.size()<<endl;for(auto&t:V)emit(f,*t);}
     cout<<"FLOAT ADAPTIVE FIXED POINT "<<after<<endl;break;
   }
 }
}
