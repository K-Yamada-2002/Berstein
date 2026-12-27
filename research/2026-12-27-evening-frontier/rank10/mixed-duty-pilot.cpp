// Direct selected-cover diagnostic: never accept a donor which fires a flag.
// Based on existing exact steer verifier, no inverse search. Only an exact
// exhaustive row/rank partition and global path argument could prove closure.
#define STEER_AS_LIBRARY
#include "mixed-duty-steer.cpp"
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

int main(int argc,char**argv)try{
 check(argc==9,"chart rows bres lowres S depth cutoff countdown");
 int count=prepare(5,argv,true);int res=stoi(argv[5]),lim=stoi(argv[6]);refine(res);depth=lim;cutoff=stoi(argv[7]);clock_max=stoi(argv[8]);check(clock_max>=0&&cutoff>=0,"budget");
 int r=120479,z=31;List jobs;
 for(auto &f:flags[r])if(f.z==z&&f.side==1&&f.count==0){check(!f.rest.empty(),"deletion");jobs.emplace_back(f.side,f.rest);}
 check(!jobs.empty(),"no duties");cerr<<"flags "<<count<<" cell "<<r<<" "<<z<<" duties";for(auto[d,w]:jobs)cerr<<" "<<d<<":"<<w;cerr<<"\n";
 bool ok=protect(r,z,jobs,clock_max);cerr<<"RESULT "<<ok<<" checked "<<checked.size()<<" good "<<good<<" rank_drop "<<mixed_drop_rank<<" illegal_drop "<<mixed_drop_illegal<<" countdown "<<mixed_countdown<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
