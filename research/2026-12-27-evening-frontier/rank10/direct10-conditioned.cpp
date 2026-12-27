// Direct selected-cover diagnostic: never accept a donor which fires a flag.
// Based on existing exact steer verifier, no inverse search. Only an exact
// exhaustive row/rank partition and global path argument could prove closure.
#define STEER_AS_LIBRARY
#include "steer-conditioned.cpp"
#include <chrono>
#include <fstream>
using namespace std;
void refine(int resolution) {
 if(S==resolution)return; S=resolution;depth=8;
 for(int i=0;i<N;i++) {
  vector<Axis> old;old.swap(tree[i]);make_tree(i);check(tree[i].size()==old.size(),"shape mesh");
  for(size_t u=0;u<old.size();u++) {
   auto fields=[](const Axis& a){return make_tuple(a.state,a.length,a.first,a.end,a.prev,a.partial,a.second,a.f.a,a.f.b,a.f.c,a.f.d,a.at_min,a.at_max);};
   auto &v=tree[i][u];check(fields(v)==fields(old[u]),"path");
   auto w=::span(v.segments[0],v.segments[S],sides[i].shape.hi-sides[i].shape.lo);check(w.lo==widths[i][u].lo&&w.hi==widths[i][u].hi,"width");
  }
 }
}
int main(int argc,char**argv)try {
 int n=prepare(5,argv,true);check(argc==8,"chart rows residual early resolution depth jobsfile");
 int res=stoi(argv[5]),lim=stoi(argv[6]);check(res>=16&&res<=64&&lim>=8&&lim<=16,"params");
 refine(res);depth=lim;local_proof=nullptr;duty.clear();hybrid_toplevel=getenv("DIRECT_HYBRID")!=nullptr;if(auto p=getenv("PROTECT_CUTOFF"))cutoff=stoi(p);
 ifstream jobs(argv[7]);check(bool(jobs),"jobs");int r,j;long long total=0,passed=0,atoms=0,goodatoms=0;
 while(jobs>>r>>j){
  check(0<=r&&r<int(table.size())&&1<=j&&j<=20,"row/rank");
  int g=r/W,k=r%W-W;isrc=g/(2*N);jsrc=g/2%N;rank0=j;
  bool mon=digit(isrc)||digit(jsrc);check(mon ? j<=19 : j==20,"rank envelope");
  Query q{isrc,jsrc,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
  int count=0;for(auto [a,b]:table[r])for(int z=a;z<b;z++) {
   if(mon&&R[r][z]!=j) continue;
   // Unconditional-deletion cells can never be used as donors, so their
   // parent obligation is unnecessary. This is an exact exclusion.
   bool banned=false;for(auto &v:flags[r])if(v.z==z&&v.rest.empty())banned=true;
   if(banned)continue;
   if(q.need.empty()||q.need.back().hi<z*Q)q.need.push_back({z*Q,(z+1)*Q});else q.need.back().hi=(z+1)*Q;
   ++count;
  }
  check(count>0,"empty query");
  offers.clear();checked.clear();bool ok=q.proof(0);total++;passed+=ok;atoms+=count;goodatoms+=ok?count:0;
  cout<<r<<" "<<j<<" "<<count<<" "<<ok<<"\n";
  if(total%1000==0)cerr<<"processed "<<total<<" passed "<<passed<<" atoms "<<atoms<<" good "<<goodatoms<<"\n";
 }
 check(jobs.eof(),"job parse");cerr<<"FINAL "<<n<<" flags "<<total<<" rows "<<passed<<" accepted "<<atoms<<" atoms "<<goodatoms<<" covered\n";
 return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
