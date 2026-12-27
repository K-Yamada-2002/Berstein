// Necessary one-return test at selected exact parameter samples. It admits
// every legal pair of prefixes total length<=depth and menu restrictions,
// even moves pruned by discovery. Uncertain ratio bins and endpoints
// are enclosed outward; the donor set is the frozen W only.
#define WIDTH_AS_LIBRARY
#include "shape_product_outer12.cpp"
#include "run-mask.hpp"
#include <map>
#include <set>
#include <gmpxx.h>
unordered_map<int,Row> P,Want;
constexpr Int WUNIT=Int(1)<<60;
long long direct_widths=0,unresolved_widths=0;
Range direct_width(int i,const Axis&x,int k){
 auto a=x.segments[k].width();
 if(a.lo>0&&a.hi-a.lo<=a.lo/20){return {a.lo*(WUNIT/Q),a.hi*(WUNIT/Q)};}
 ++direct_widths;
 const Side &p=sides[i],&c=sides[x.state];mpz_class q(shape(p,k)),unit(Q),unit2=unit*unit;
 auto z=[&](Int v)->mpz_class{return mpz_class(v);};
 auto A=[&](Int v)->mpz_class{return unit2+q*z(v);};
 auto C=[&](Int v)->mpz_class{return (z(x.f.c)*unit+q*z(x.f.a))*z(v)+(z(x.f.d)*unit+q*z(x.f.b))*unit;};
 mpz_class nlo=z(c.M.lo-c.m.hi)*A(p.m.lo)*A(p.M.lo)*z(WUNIT),
 nhi=z(c.M.hi-c.m.lo)*A(p.m.hi)*A(p.M.hi)*z(WUNIT),
 dlo=z(p.M.hi-p.m.lo)*C(c.m.hi)*C(c.M.hi),
 dhi=z(p.M.lo-p.m.hi)*C(c.m.lo)*C(c.M.lo);
 check(nlo>0&&nhi>=nlo&&dlo>=dhi&&dhi>0,"direct width arithmetic");
 mpz_class L=nlo/dlo,H=(nhi+dhi-1)/dhi;
 check(L>=0&&L<=H&&L<=z(WUNIT),"width output");
 H=min(H,z(WUNIT));Int lo=L.get_si(),hi=H.get_si();
 if(lo<=0)unresolved_widths++;
 return {lo,hi};
}
int main(int argc,char**argv)try{
 check(argc==6||argc==8,"chart rows seed depth out [rowlo rowhi]");ifstream f(argv[3],ios::binary);
 auto get=[&](){uint32_t u;f.read((char*)&u,4);check(bool(f),"short");return int(u);};
 check(get()==0x48535031,"magic");int nn=get(),ww=get(),dd=get();G=get();S=get();get();int root=get(),ra=get(),n=get();depth=stoi(argv[4]);
 check(G==1&&depth>0&&depth<=12,"grid");load(argv[1],argv[2]);check(N==nn&&W==ww&&D==dd,"binding");load_shape_mask();
 for(int k=0;k<n;k++){int r=get(),nt=get(),nd=get();for(int j=0;j<nt;j++){int a=get(),h=get();row_add(P[r],a,h);row_add(Want[r],a,h);}for(int j=0;j<nd;j++){int r=get(),a=get(),h=get();row_add(Want[r],a,h);}}
 check(f.peek()==EOF,"end");row_add(Want[root],ra,ra+1);tree.resize(N); int rowlo=argc==8?stoi(argv[6]):0,rowhi=argc==8?stoi(argv[7]):2*N*N*W; set<int> needstates;for(auto &[r,v]:Want)if(r>=rowlo&&r<rowhi&&!row_difference(v,P[r]).empty()){int g=r/W;needstates.insert(g/2/N);needstates.insert(g/2%N);}for(int i:needstates)make_tree(i);vector<vector<vector<const Axis*>>> bylen(N,vector<vector<const Axis*>>(depth+1));for(int i:needstates)for(auto &a:tree[i])bylen[i][a.length].push_back(&a);vector<vector<array<Range,3>>> wb(N);for(int i:needstates){for(const Axis& a:tree[i]){array<Range,3> w;for(int t=0;t<3;t++)w[t]=direct_width(i,a,t*S/2);wb[i].push_back(w);}}cerr<<"direct_widths "<<direct_widths<<" unresolved_widths "<<unresolved_widths<<endl;
 // Index wanted rows by ordered state pair/parity; only rows intersecting
 // the outward child-ratio interval can contribute a move.
 map<int,vector<int>> lookup;for(auto &[r,v]:Want)if(!v.empty())lookup[r/W].push_back(r);
 auto weighted=[&](Segment x,Segment y,int z,Int lam,bool ishi){Int p=ishi?ceil_q(Wide(D-z)*x.left.hi+Wide(z)*x.right.hi,D):floor_q(Wide(D-z)*x.left.lo+Wide(z)*x.right.lo,D);
  Int q=ishi?ceil_q(Wide(D-z)*y.left.hi+Wide(z)*y.right.hi,D):floor_q(Wide(D-z)*y.left.lo+Wide(z)*y.right.lo,D);
  return ishi?ceil_q(Wide(Q)*p+Wide(lam)*q,Q+lam):floor_q(Wide(Q)*p+Wide(lam)*q,Q+lam);};
 ofstream o(argv[5]);long long total=0,lost=0,rows=0,loops=0;vector<int>keys;for(auto &[r,v]:Want)if(r>=rowlo&&r<rowhi&&!row_difference(v,P[r]).empty())keys.push_back(r);sort(keys.begin(),keys.end());
 for(int r:keys){int g=r/W,k=r%W,i=g/2/N,j=g/2%N,sg=g%2;Row rem=row_difference(Want[r],P[r]);for(auto[a,h]:rem)total+=h-a;
  vector<array<int,3>> params{{S/2,S/2,T/2}};for(int a:{0,S})for(int b:{0,S})for(int t:{0,T})params.push_back({a,b,t});
  for(auto p:params){if(rem.empty())break;Int lam=cuts[k*T+p[2]];vector<Range> ranges;
   for(int nx=0;nx<=depth;nx++)for(int ny=0;ny<=depth-nx;ny++)for(const Axis*xx:bylen[i][nx])for(const Axis*yy:bylen[j][ny]){const Axis&x=*xx,&y=*yy;
    if(x.length+y.length==0&&x.state==i&&y.state==j)continue;
    int parity=sg^((x.length+y.length)&1); if(lookup.find(2*(x.state*N+y.state)+parity)==lookup.end()&&lookup.find(2*(y.state*N+x.state)+parity)==lookup.end())continue;
    Segment a=x.segments[p[0]],b=y.segments[p[1]];if(sg)b=b.reflect();Range wx=wb[i][&x-tree[i].data()][p[0]*2/S],wy=wb[j][&y-tree[j].data()][p[1]*2/S];
    check(wx.hi>0&&wy.hi>0,"width");
    Wide rlo=0,rhi=Wide(1)<<120; if(wx.lo>0&&wy.lo>0){rlo=Wide(lam)*wy.lo/wx.hi;rhi=(Wide(lam)*wy.hi+wx.lo-1)/wx.lo;}
    for(int sw=0;sw<2;sw++){if((sw==0&&rlo>Q)||(sw==1&&rhi<Q))continue;
      Wide invden=max(Wide(Q),rlo); Int lo=sw==0?Int(rlo):Int(Wide(Q)*Q/rhi),hi=sw==0?Int(min(Wide(Q),rhi)):Int((Wide(Q)*Q+invden-1)/invden);
      if(hi<cuts.front()||lo>Q)continue;
      int geom=(2*(sw==0?x.state*N+y.state:y.state*N+x.state)+parity);
      auto it=lookup.find(geom);if(it==lookup.end())continue;
      bool flip=(x.length%2)^(parity&&sw);
      for(int donor:it->second){int dk=donor%W;if(cuts[dk*T]>hi||lo>cuts[(dk+1)*T])continue;
       for(auto[l,h]:Want[donor]){if(flip){int tmp=D-h;h=D-l;l=tmp;}
         ranges.push_back({weighted(a,b,l,lam,false),weighted(a,b,h,lam,true)});loops++;
       }}
    }
   }
   sort(ranges.begin(),ranges.end(),[](Range a,Range b){return a.lo<b.lo;});vector<Range> U;for(auto z:ranges){if(U.empty()||U.back().hi<z.lo)U.push_back(z);else U.back().hi=max(U.back().hi,z.hi);}
   Row next;size_t q=0;for(auto[l,h]:rem)for(int a=l;a<h;a++){Int x=Int(a)*Q,y=Int(a+1)*Q;while(q<U.size()&&D*U[q].hi<x)q++;if(q<U.size()&&D*U[q].lo<=x&&y<=D*U[q].hi)row_add(next,a,a+1);}
   for(auto[l,h]:row_difference(rem,next)){o<<r<<" "<<l<<" "<<h<<" "<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<depth<<"\n";lost+=h-l;}
   rem.swap(next);
  }
  rows++;cout<<"row "<<r<<" unresolved "<<([&](){int z=0;for(auto[a,h]:rem)z+=h-a;return z;})()<<endl;
 }
 cout<<"FINAL rows "<<rows<<" atoms "<<total<<" excluded "<<lost<<" donor_runs "<<loops<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
