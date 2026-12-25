#define main hidden_main
#include "macro_sliced_width.cpp"
#undef main
Bits uniformbox(long g,int q,const vector<M>&mm,const Bits&old,Box b0){
 Bits next(B);if(!anybits(old))return next;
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
        V.push_back({lo,hi,m.a,m.b,cl,ch,{}});since++;
    }
    if(since>=24){U=merge(V);since=0;if(allcovered(U,W))break;}
 }
 U=merge(V);
 for(auto w:W)for(int z=w.l;z<w.h;z++)if(covered(U,double(z)/Z,double(z+1)/Z))setb(next,z);
 return next;
}
int main(int argc,char**argv){
 assert(argc==6);init(argv[1]);ifstream f(argv[2],ios::binary);int AA;f>>AA>>Q>>Z>>q0;assert(AA==A);f.get();
 dq=(1-2*q0)/Q;B=(Z+63)/64;SS=4;TT=8;MAXNODES=stoi(argv[3]);int want=stoi(argv[4]);string out=argv[5];
 long n=2L*A*A*Q;mask.assign(n,Bits(B));
 for(auto&b:mask)for(int z=0;z<Z;z++){char c;assert(f.get(c));if(c)setb(b,z);}
 cache.assign(2*A*A,{});makeEval();
 ofstream h(out);h<<n<<" "<<SS<<" "<<TT<<endl;
 long done=0,gains=0,checked=0;mt19937 rng(1729);
 vector<long> ids;for(long k=0;k<n;k++)if(k<mirror(k)&&anybits(mask[k]))ids.push_back(k);shuffle(ids.begin(),ids.end(),rng);
 for(long k:ids){
  long g=k/Q;int q=k%Q,s=g%2,i=g/2/A,j=g/2%A;
  auto M=moves(S0[i],S0[j]); auto base=uniformbox(g,q,M,mask[k],{0,SS,0,SS,0,TT});
  auto d=rec(g,q,M,mask[k],{0,SS,0,SS,0,TT},1,true);
  Bits extra=d.keep;for(int v=0;v<B;v++)extra[v]&=~base[v];
  long c=countb(extra);checked++;
  if(c){
   cout<<"row "<<k<<" old "<<countb(mask[k])<<" base "<<countb(base)<<" adapt "<<countb(d.keep)<<" gain "<<c<<endl;
   int z=0;while(z<Z&&!get(extra,z))z++;assert(z<Z);
   h<<k<<" "<<z<<endl;emit(h,*d.node);h.flush();done++;gains+=c;
  }
  if(done>=want||checked>=2000)break;
 }
 cout<<"checked "<<checked<<" examples "<<done<<" gains "<<gains<<endl;
}
