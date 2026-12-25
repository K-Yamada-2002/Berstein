// Sparse high-resolution continuous bands, ratio-sliced donor geometry.
// Float discovery; exact replay required for any stable sparse mask.
#define main old_main
#include "macro_sliced_width.cpp"
#undef main
using Sparse=vector<Runs>;
Sparse SM;
int MAXRUN=32,MINRUN=1;
long evalD=0,evalP=0,evalB=0;
vector<I> iruns(const Runs&W){vector<I> V;for(auto w:W)V.push_back({double(w.l)/Z,double(w.h)/Z});return V;}
Runs mirrorR(const Runs&W,int s){if(!s)return W;Runs V;for(auto it=W.rbegin();it!=W.rend();it++)V.push_back({Z-it->h,Z-it->l});return V;}
long atoms(const Runs&W){long n=0;for(auto w:W)n+=w.h-w.l;return n;}
vector<I> clipI(vector<I> V,const vector<I>&W){return intersect(V,W);}
Runs roundI(vector<I> V){
 Runs W;for(auto v:V){int a=max(0,int(ceil(v.l*Z-1e-9))),b=min(Z,int(floor(v.h*Z+1e-9)));if(b-a<MINRUN)continue;
 if(!W.empty()&&a<=W.back().h)W.back().h=max(W.back().h,b);else W.push_back({a,b});}
 if((int)W.size()>MAXRUN){stable_sort(W.begin(),W.end(),[](auto a,auto b){return a.h-a.l>b.h-b.l;});W.resize(MAXRUN);sort(W.begin(),W.end(),[](auto a,auto b){return a.l<b.l;});}
 return W;
}
struct CRes{vector<I> U;vector<D> V;};
CRes sparsebox(long g,int q,const vector<M>&mm,const vector<I>&W,Box b0,bool proof=false){
 if(W.empty())return{};evalB++;
 int s=g%2,i=g/2/A,j=g/2%A;auto&L=S0[i];auto&R0=S0[j];
 double yl=W.front().l,yh=W.back().h;
 double u=q0+dq*(q+double(b0.ql)/TT),v=q0+dq*(q+double(b0.qh)/TT);
 auto&LE=es[i][ei(b0.al,b0.ah)];auto&RE=es[j][ei(b0.bl,b0.bh)];
 vector<D> V;vector<I> U;int since=0;
 for(auto m:mm){
  evalP++;auto&l=L.edges[m.a];auto&r=R0.edges[m.b];auto&le=LE[m.a];auto&re=RE[m.b];
  double rmin=re.vmin/le.vmax,rmax=re.vmax/le.vmin;
  double x=qchild(u,rmin),y=qchild(v,rmax);
  if(x<q0-1e-12||y>1-q0+1e-12)continue;
  int cl=max(0,int(floor((x-q0)/dq+1e-10))),ch=min(Q,int(ceil((y-q0)/dq-1e-10)));if(cl>=ch)continue;
  double l0=le.l[0],l1=le.l[1],lh0=le.h[0],lh1=le.h[1];
  double r0=s?1-re.h[0]:re.l[0],r1=s?1-re.h[1]:re.l[1],rh0=s?1-re.l[0]:re.h[0],rh1=s?1-re.l[1]:re.h[1];
  auto low=[&](double t,double a,double b){double x=l1+(lh1-l1)*t,y=s?r0+(rh0-r0)*t:r1+(rh1-r1)*t;return max((1-a)*x+a*y,(1-b)*x+b*y);};
  auto high=[&](double t,double a,double b){double x=l0+(lh0-l0)*t,y=s?r1+(rh1-r1)*t:r0+(rh0-r0)*t;return min((1-a)*x+a*y,(1-b)*x+b*y);};
  double lo0=low(0,u,v),hi0=high(1,u,v);
  if(hi0<=yl||lo0>=yh||hi0<=lo0||covered(U,lo0,hi0))continue;
  long cg=gidx(l.dst,r.dst,s^l.odd^r.odd);auto inv=[](double t,double r){return t/(r*(1-t)+t);};
  vector<D> X={{-1e10,1e10,m.a,m.b,cl,ch,{}}};
  for(int k=cl;k<ch&&!X.empty();k++){
   double qu=max(u,inv(q0+k*dq,rmax)),qv=min(v,inv(q0+(k+1)*dq,rmin));if(qu>qv+1e-12){X.clear();break;}if(qu>qv)qu=qv;
   auto&C=SM[row(cg,k)];vector<D> Y;
   for(auto it=C.begin();it!=C.end();it++){
    auto w=*it;evalD++;double ta=double(l.odd?Z-w.h:w.l)/Z,tb=double(l.odd?Z-w.l:w.h)/Z;
    double lo=low(ta,qu,qv),hi=high(tb,qu,qv);if(lo>=hi||hi<=yl||lo>=yh)continue;
    for(auto &d:X){double a=max(lo,d.l),b=min(hi,d.h);if(a>=b)continue;D e=d;e.l=a;e.h=b;if(proof)e.slices.push_back(w);Y.push_back(move(e));}
   }
   X=move(Y);
  }
  for(auto&d:X)if(!covered(U,d.l,d.h)){V.push_back(move(d));since++;}
  if(since>=24){U=merge(V);since=0;bool all=true;for(auto w:W)if(!covered(U,w.l,w.h)){all=false;break;}if(all)break;}
 }
 U=clipI(merge(V),W);
 if(proof){
  // Select sufficient donors greedily for every continuously-covered run.
  vector<D> keep;sort(V.begin(),V.end(),[](const D&a,const D&b){return a.l<b.l||(a.l==b.l&&a.h>b.h);});
  for(auto w:U){double x=w.l;size_t p=0;while(x<w.h-1e-14){int k=-1;double h=x;
   while(p<V.size()&&V[p].l<=x+1e-14){if(V[p].h>h){h=V[p].h;k=p;}p++;}
   if(k<0)break;keep.push_back(V[k]);x=h;
  }}
  V=move(keep);
 }else V.clear();
 return{move(U),move(V)};
}
vector<I> removeI(const vector<I>&W,const vector<I>&C){
 vector<I> V;for(auto w:W){double a=w.l;for(auto c:C){if(c.h<=a)continue;if(c.l>=w.h)break;if(c.l>a)V.push_back({a,min(c.l,w.h)});a=max(a,c.h);if(a>=w.h)break;}if(a<w.h)V.push_back({a,w.h});}return V;
}
struct SR{vector<I> U;unique_ptr<Node> node;};
SR sparseRec(long g,int q,const vector<M>&mm,const vector<I>&W,Box b,int budget,bool proof){
 auto node=make_unique<Node>();node->b=b;auto r=sparsebox(g,q,mm,W,b,proof);if(proof)node->P=move(r.V);auto keep=move(r.U);
 auto missing=removeI(W,keep);if(missing.empty()||budget<=1)return{move(keep),move(node)};
 int i=g/2/A,j=g/2%A;auto&L=S0[i];auto&R=S0[j];
 double qx=(b.qh-b.ql)*dq/TT,rx=(b.ah-b.al)*(L.rhi-L.rlo)/SS/5,tx=(b.bh-b.bl)*(R.rhi-R.rlo)/SS/5;
 if(b.qh-b.ql==1)qx=-1;if(b.ah-b.al==1)rx=-1;if(b.bh-b.bl==1)tx=-1;
 if(max({qx,rx,tx})<0)return{move(keep),move(node)};
 int dim=qx>=max(rx,tx)?2:rx>=tx?0:1;Box a=b,c=b;
 if(dim==0)a.ah=c.al=(b.al+b.ah)/2;if(dim==1)a.bh=c.bl=(b.bl+b.bh)/2;if(dim==2)a.qh=c.ql=(b.ql+b.qh)/2;
 int n=(budget-1)/2;auto r1=sparseRec(g,q,mm,missing,a,n,proof);if(r1.U.empty())return{move(keep),move(node)};
 auto r2=sparseRec(g,q,mm,r1.U,c,n,proof);
 auto z=intersect(r1.U,r2.U);if(!z.empty()){keep=unite(move(keep),z);if(proof){node->split=dim;node->L=move(r1.node);node->R=move(r2.node);}}
 return{move(keep),move(node)};
}
void saveSparse(string out,const Sparse& V){ofstream f(out);f<<A<<" "<<Q<<" "<<Z<<" "<<setprecision(15)<<q0<<"\n";for(auto&v:V){f<<v.size();for(auto w:v)f<<" "<<w.l<<" "<<w.h;f<<"\n";}}
Sparse loadSparse(string path,long n){ifstream f(path);int a,q,z;double r;f>>a>>q>>z>>r;assert(a==A&&q==Q&&z==Z&&r==q0);Sparse M(n);for(auto&v:M){int k;f>>k;assert(k>=0);for(int i=0;i<k;i++){R w;f>>w.l>>w.h;assert(w.l<w.h);v.push_back(w);}}assert(f);return M;}
int main(int argc,char**argv){
 assert(argc==12||argc==13);init(argv[1]);Q=stoi(argv[2]);Z=stoi(argv[3]);q0=stod(argv[4]);int rounds=stoi(argv[5]);string out=argv[6];SS=stoi(argv[7]);TT=stoi(argv[8]);MAXNODES=stoi(argv[9]);MAXRUN=stoi(argv[10]);MINRUN=stoi(argv[11]);dq=(1-2*q0)/Q;B=(Z+63)/64;assert(Q%2==0);
 long n=2L*A*A*Q;SM.assign(n,Runs{{0,Z}});if(argc==13)SM=loadSparse(argv[12],n);
 makeEval();vector<vector<M>> M0(A*A);for(int i=0;i<A;i++)for(int j=0;j<A;j++)M0[i*A+j]=moves(S0[i],S0[j]);
 auto start=clock();cout<<"SPARSE graph "<<A<<" Q "<<Q<<" Z "<<Z<<" maxrun "<<MAXRUN<<" minrun "<<MINRUN<<endl;
 for(int it=0;it<rounds;it++){
  Sparse N(n);long before=0,after=0,nruns=0,nonempty=0,rootatoms=0;evalD=evalP=evalB=0;
  for(long k=0;k<n;k++)if(k<mirror(k)&&!SM[k].empty()){
   long g=k/Q;int i=g/2/A,j=g/2%A,s=g%2;before+=2*atoms(SM[k]);
   auto d=sparseRec(g,k%Q,M0[i*A+j],iruns(SM[k]),{0,SS,0,SS,0,TT},MAXNODES,false);
   N[k]=roundI(move(d.U));N[mirror(k)]=mirrorR(N[k],s);after+=2*atoms(N[k]);nruns+=2*N[k].size();nonempty+=any_of(N[k].begin(),N[k].end(),[](auto w){return w.h>w.l;})*2;
   if(i==0&&j==0)rootatoms+=2*atoms(N[k]);
  }
  cout<<it<<" remain "<<after<<" drop "<<before-after<<" runs "<<nruns<<" rows "<<nonempty<<" root "<<rootatoms<<" pairs "<<evalP<<" eval "<<evalD<<" boxes "<<evalB<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  SM=move(N);saveSparse(out+".sparse",SM);
  if(!after)break;
  if(after==before){
   cout<<"FLOAT SPARSE FIXED POINT "<<after<<endl;
   ofstream f(out+".proof");f<<n<<" "<<SS<<" "<<TT<<"\n";
   for(long k=0;k<n;k++)if(k<mirror(k)){
    long g=k/Q;int i=g/2/A,j=g/2%A;f<<k<<" "<<(SM[k].empty()?0:1)<<"\n";
    if(SM[k].empty())continue;
    auto d=sparseRec(g,k%Q,M0[i*A+j],iruns(SM[k]),{0,SS,0,SS,0,TT},MAXNODES,true);emit(f,*d.node);
   }
   break;
  }
 }
}
