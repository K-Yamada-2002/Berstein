#include <map>
#include <set>
#define main unused_scope
#include "../research/2026-12-02-conditioned-guard/restartable-deps.cpp"
#undef main
int main(int argc,char**argv){
 try{
 audit::require(argc==4,"graph mask demanded-ids.txt");
 audit::Verifier v(argv[1],argv[2]);const int B=v.data.bins(),T=v.data.types;
 const size_t N=v.alive.size();v.parents.assign(N,0);
 std::ifstream in(argv[3]);audit::require(bool(in),"input demanded IDs");
 std::map<size_t,std::set<int>> work;
 size_t a;
 while(in>>a){audit::require(a<N&&v.alive[a],"bad atom");work[a/T].insert(a%T);}
 for(auto &[c,l]:work){
   for(auto t:l)v.parents[c*T+t]=1;
   v.verify_cell(c/B,c%B,std::cerr);
   for(auto t:l){
    v.parents[c*T+t]=0;
    const auto &d=v.per_atom[t];
    if(d.empty()){std::cout<<c*T+t<<" fail\n";continue;}
    std::set<size_t> z(d.begin(),d.end());
    std::cout<<c*T+t<<" pass";
    for(auto k:z)std::cout<<' '<<k;
    std::cout<<'\n';
   }
 }
 }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}
