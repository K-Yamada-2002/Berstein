// Direct selected-cover diagnostic: never accept a donor which fires a flag.
// Based on existing exact steer verifier, no inverse search. Only an exact
// exhaustive row/rank partition and global path argument could prove closure.
#define STEER_AS_LIBRARY
#include "steer-leaf.cpp"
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
 int n=prepare(5,argv,true);check(argc==6,"chart rows bres lowres mode");string mode=argv[5];
 isrc=22;jsrc=3;rank0=1;depth=8;S=16;hybrid_toplevel=(mode=="hybrid"||mode=="keep-hybrid");cutoff=4;local_proof=nullptr;duty.clear();
 if(mode=="old")for(auto&v:flags)v.clear();
 if(mode=="drop"||mode=="keep"||mode=="keep-hybrid"){
  int matched=0;for(int id=0;id<int(flags.size());id++) {
   auto& v=flags[id];v.erase(remove_if(v.begin(),v.end(),[&](auto f){bool hit=id==120479&&f.z==31&&f.side==1&&f.count==0&&f.rest=="1131211231";matched+=hit;return mode=="drop"?hit:!hit;}),v.end());
  }check(matched==1,"isolated flag identity");
 }
 for(int src:{isrc,jsrc})for(int u=0;u<int(tree[src].size());u++)cout<<"PATH "<<src<<" "<<u<<" "<<word[src][u]<<" "<<tree[src][u].state<<" "<<tails[src][u]<<"\n";
 Query q{22,3,0,{{2,3},{0,1},{-6208,-6207}},0,0,{{49831961136242,49832004302591}}};bool ok=q.proof(0);
 cerr<<"MODE "<<mode<<" RESULT "<<ok<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
