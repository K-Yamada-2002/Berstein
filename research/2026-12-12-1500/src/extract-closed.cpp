#include <cstdio>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <cstdlib>
#include <cassert>
#include <iostream>
#include <fstream>
#include <array>
using U=uint32_t;
uint64_t get(){uint64_t v;assert(fread(&v,8,1,stdin)==1);return v;}
const uint64_t m=0x53434f5045303031ull;
int main(int argc,char** argv){
 assert(argc==3);
 assert(get()==m);uint64_t N=get(),T=get(),checks,atoms,loss,reopened;
 assert(N<UINT32_MAX&&T==32);
 std::vector<bool> live(N),pending(N),done(N),seen(N);
 std::array<unsigned char,32768> b;
 for(auto* A:{&live,&pending,&done}){
  for(uint64_t i=0;i<N;i+=b.size()){
   auto k=std::min<uint64_t>(b.size(),N-i);assert(fread(b.data(),1,k,stdin)==k);
   for(U j=0;j<k;j++){assert(b[j]<=1);(*A)[i+j]=b[j];}
  }
 }
 auto nroot=get();assert(nroot>0&&nroot<=1024);
 std::vector<U> todo;
 std::ifstream demand(argv[1],std::ios::binary);assert(demand);
 std::vector<U> expected;
 for(U i=0;i<N;i+=b.size()){
  auto k=std::min<uint64_t>(b.size(),N-i);demand.read(reinterpret_cast<char*>(b.data()),k);
  assert(demand.gcount()==k);
  for(U j=0;j<k;j++){assert(b[j]<=1);if(b[j])expected.push_back(i+j);}
 }
 assert(demand.peek()==EOF);
 while(nroot--){U v=get();assert(v<N&&live[v]&&done[v]&&!seen[v]);seen[v]=1;todo.push_back(v);}
 assert(expected==todo);
 checks=get();atoms=get();loss=get();reopened=get();
 assert(get()==0);
 auto w=get();assert(w==std::count(done.begin(),done.end(),true)&&w>0);
 std::vector<U> keys,offsets,deps;
 keys.reserve(w);offsets.reserve(w+1);deps.reserve(w*12);
 for(auto j=0ull;j<w;j++){
  U a=get();assert(a<N&&live[a]&&done[a]&&(keys.empty()||a>keys.back()));
  keys.push_back(a);assert(deps.size()<UINT32_MAX);offsets.push_back(deps.size());
  auto d=get();assert(d>0&&d<=N);
  U p=0;
  for(auto i=0ull;i<d;i++){auto v=get();assert(v<N&&live[v]&&(i==0||v>p));deps.push_back(v);p=v;}
 }
 offsets.push_back(deps.size());assert(fgetc(stdin)==EOF&&!ferror(stdin));
 for(size_t j=0;j<todo.size();j++){
  U a=todo[j];assert(live[a]&&done[a]);
  auto f=std::lower_bound(keys.begin(),keys.end(),a);assert(f!=keys.end()&&*f==a);
  auto k=f-keys.begin();
  for(U t=offsets[k];t<offsets[k+1];t++){auto v=deps[t];if(!seen[v]){seen[v]=1;todo.push_back(v);}}
 }
 std::ofstream o(argv[2],std::ios::binary);assert(o);
 for(U i=0;i<N;i+=b.size()){
  auto k=std::min<uint64_t>(b.size(),N-i);for(U j=0;j<k;j++)b[j]=seen[i+j];
  o.write(reinterpret_cast<const char*>(b.data()),k);
 }o.close();assert(o);
 std::cout<<"{\"cells\":"<<checks<<",\"atoms\":"<<atoms<<",\"lost\":"<<loss<<",\"reopened\":"<<reopened<<",\"witnesses\":"<<w<<",\"dependencies\":"<<deps.size()<<",\"reachable\":"<<todo.size()<<",\"unset\":0,\"size\":"<<N<<"}\n";
}
