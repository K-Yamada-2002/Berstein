// Merge *search caches* for the same pinned graph. Not a verifier.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
void req(bool b,const char* why){if(!b)throw std::runtime_error(why);}
using u64=std::uint64_t;using u32=std::uint32_t;using u8=std::uint8_t;
struct Mapped{
  int fd;std::size_t size;const u8* p;
  explicit Mapped(const char* name):fd(open(name,O_RDONLY)){
    req(fd>=0,"open");struct stat st{};
    req(fstat(fd,&st)==0&&st.st_size>0,"stat");
    size=st.st_size;p=static_cast<const u8*>(mmap(nullptr,size,PROT_READ,MAP_PRIVATE,fd,0));
    req(p!=MAP_FAILED,"mmap");
  }
  ~Mapped(){munmap(const_cast<u8*>(p),size);close(fd);}
};
struct Scope{
  Mapped map;
  const u64* words;
  const u8 *alive,*pending,*done;
  u64 N,T,ptr,end,nroot;
  std::array<u64,4> sum;
  std::vector<u32> offset;
  Scope(const char* p):map(p),words(reinterpret_cast<const u64*>(map.p)){
    req(map.size%8==0&&map.size>24,"file alignment");
    end=map.size/8;req(words[0]==0x53434f5045303031ull,"magic");
    N=words[1];T=words[2];req(T==32&&N%T==0&&N<UINT32_MAX&&3*N+24<map.size,"shape");
    alive=map.p+24;pending=alive+N;done=pending+N;ptr=(24+3*N)/8;
    nroot=get();req(nroot<=N&&ptr+nroot<end,"root count");ptr+=nroot;
    for(auto& v:sum)v=get();
    auto count=get();req(count<=N/T&&ptr+count<end,"queue");ptr+=count;
  }
  u64 get(){req(ptr<end,"truncated checkpoint");return words[ptr++];}
  void load(const std::vector<u8>& live){
    offset.assign(N,0);
    u64 rows=get();req(rows<=N,"witness count");
    for(u64 j=0;j<rows;j++){
      auto a=get(),pos=ptr,n=get();req(a<N&&done[a]==1&&n&&n<=N&&ptr+n<=end&&pos<=UINT32_MAX,"witness header");
      bool ok=live[a];u64 prev=0;
      for(u64 i=0;i<n;i++){auto b=get();req(b<N&&alive[b]==1&&(!i||prev<b),"witness children");ok=ok&&live[b];prev=b;}
      if(ok){req(!offset[a],"duplicate");offset[a]=static_cast<u32>(pos);}
    }
    req(ptr==end,"trailing bytes");
  }
};
int main(int argc,char** argv){
 try{
  req(argc==5,"usage: combine-scopes first.state second.state new-demand.bin out.state");
  Scope A(argv[1]),B(argv[2]);Mapped D(argv[3]);
  req(A.N==B.N&&A.T==B.T&&D.size==A.N,"dimension disagreement");
  auto N=A.N,T=A.T;
  std::vector<u8> live(N),pending(N),done(N),seen(N),queued(N/T);
  std::vector<u32> roots,queue,visit,sw;
  for(u64 i=0;i<N;i++){
    req(A.alive[i]<=1&&B.alive[i]<=1&&D.p[i]<=1,"non-Boolean state");
    live[i]=A.alive[i]&&(std::getenv("KEEP_PRIMARY")||B.alive[i]);
    if(D.p[i]){req(live[i],"a proposed root was eliminated in an input");roots.push_back(i);seen[i]=1;visit.push_back(i);}
  }
  req(!roots.empty(),"empty roots");
  A.load(live);B.load(live);
  auto cost=[&](const Scope& s,u32 p){
    auto n=s.words[p];u64 misses=0;
    for(u64 j=1;j<=n;j++){auto a=s.words[p+j];misses+=!A.offset[a]&&!B.offset[a];}
    return std::pair<u64,u64>{misses,n};
  };
  std::vector<u32> adopted;
  for(u64 i=0;i<visit.size();i++){
    auto a=visit[i],x=A.offset[a],y=B.offset[a];
    if(x||y){
      bool fromB=(!x||(y&&cost(B,y)<cost(A,x)));const Scope& C=fromB?B:A;
      auto p=fromB?y:x;auto n=C.words[p];
      for(u64 j=1;j<=n;j++){auto b=C.words[p+j];if(!seen[b]){seen[b]=1;visit.push_back(b);}}
      adopted.push_back(a);sw.push_back(fromB);done[a]=1;
    }else{pending[a]=1;auto c=a/T;if(!queued[c]){queued[c]=1;queue.push_back(c);}}
  }
  if(std::string(argv[4])!="-"){
  std::ofstream out(std::string(argv[4])+".tmp",std::ios::binary);
  auto put=[&](u64 x){out.write(reinterpret_cast<const char*>(&x),8);};
  put(0x53434f5045303031ull);put(N);put(T);
  for(const auto* x:{&live,&pending,&done})out.write(reinterpret_cast<const char*>(x->data()),N);
  put(roots.size());for(auto r:roots)put(r);
  bool same=std::string(argv[1])==argv[2];
  for(u64 i=0;i<4;i++)put(A.sum[i]+(same?0:B.sum[i]));
  put(queue.size());for(auto c:queue)put(c);
  put(adopted.size());
  for(u64 i=0;i<adopted.size();i++){
    auto a=adopted[i];const Scope& C=sw[i]?B:A;auto p=C.offset[a];auto n=C.words[p];
    put(a);out.write(reinterpret_cast<const char*>(C.words+p),8*(n+1));
  }
  out.close();req(bool(out),"bad write");
  req(std::rename((std::string(argv[4])+".tmp").c_str(),argv[4])==0,"rename");
  }
  std::cout<<"{\"new_reachable\":"<<visit.size()<<",\"cached_witnesses\":"<<adopted.size()
           <<",\"unsettled\":"<<visit.size()-adopted.size()<<",\"queued_cells\":"<<queue.size()
           <<",\"from_second\":"<<std::count(sw.begin(),sw.end(),1)<<",\"roots\":"<<roots.size()<<"}\n";
  return 0;
 }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
