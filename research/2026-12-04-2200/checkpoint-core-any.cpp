#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fcntl.h>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <vector>
int main(int argc,char** argv) {
 try {
  if(argc!=3)throw std::runtime_error("usage: checkpoint-core input.state output.bits");
  int fd=open(argv[1],O_RDONLY);struct stat st{};
  if(fd<0||fstat(fd,&st))throw std::runtime_error("open");
  auto p=(const unsigned char*)mmap(nullptr,st.st_size,PROT_READ,MAP_PRIVATE,fd,0);close(fd);
  if(p==(void*)-1)throw std::runtime_error("mmap");
  uint64_t at=0,S=st.st_size;
  auto r=[&](){if(at+8>S)throw std::runtime_error("truncated");uint64_t v;std::memcpy(&v,p+at,8);at+=8;return v;};
  if(r()!=0x53434f5045303031ull)throw std::runtime_error("magic");
  auto N=r(),T=r();if(T==0||T>64||N>=UINT32_MAX||24+3*N>S)throw std::runtime_error("shape");
  auto alive=p+at,done=alive+2*N;
  at+=3*N;
  std::vector<uint32_t> roots;
  auto nr=r();for(uint64_t i=0;i<nr;i++){auto a=r();if(a>=N)throw std::runtime_error("invalid root");roots.push_back(a);}
  auto cells=r();r();r();r();
  auto nq=r();at+=nq*8;
  auto m=r(),start=at;
  if(m>N||m>=UINT32_MAX)throw std::runtime_error("invalid witness count");
  std::vector<uint32_t> rank(N),key(m),degree(m),queue;
  for(uint32_t i=0;i<m;++i){
   auto a=r(),d=r();
   if(a>=N||!alive[a]||!done[a]||rank[a]||d==0||d>N)throw std::runtime_error("bad parent entry");
   rank[a]=i+1;key[i]=a;
   at+=d*8;
  }
  if(at!=S)throw std::runtime_error("bad length");
  std::vector<unsigned char> failed(m);
  at=start;
  for(uint32_t i=0;i<m;i++){
   auto a=r(),d=r();
   if(a!=key[i])throw std::runtime_error("parent changed");
   uint64_t last=0;
   while(d--){
    auto b=r();
    if(b>=N||!alive[b]||(last&&last>b))throw std::runtime_error("bad child entry");
    last=b+1;
    auto j=rank[b];
    if(j){if(degree[j-1]==UINT32_MAX)throw std::runtime_error("excess degree");degree[j-1]++;}
    else if(!failed[i]){queue.push_back(i);failed[i]=1;}
   }
  }
  auto direct_bad=queue.size();
  std::vector<uint64_t> cut(m+1);
  for(uint32_t i=0;i<m;i++)cut[i+1]=cut[i]+degree[i];
  if(cut.back()>800000000)throw std::runtime_error("edge resource cap");
  std::vector<uint32_t> reverse(cut.back());
  std::fill(degree.begin(),degree.end(),0);
  at=start;
  for(uint32_t i=0;i<m;i++){
   r();auto d=r();
   while(d--){auto b=r();auto j=rank[b];if(j)reverse[cut[j-1]+degree[j-1]++]=i;}
  }
  for(size_t w=0;w<queue.size();++w){
   auto z=queue[w];
   for(auto k=cut[z];k<cut[z+1];++k){auto a=reverse[k];if(!failed[a]){failed[a]=1;queue.push_back(a);}}
  }
  std::vector<unsigned char> bits(N);
  for(uint32_t a=0;a<m;a++)if(!failed[a])bits[key[a]]=1;
  for(auto a:roots)if(bits[a]&&(!done[a]||!alive[a]))throw std::runtime_error("bad output root");
  auto retained=std::count(bits.begin(),bits.end(),1);
  std::cout<<"{\"cells\":"<<cells<<",\"checked_rows\":"<<m<<",\"known_edges\":"<<cut.back()
     <<",\"directly_open\":"<<direct_bad<<",\"closed_rows\":"<<retained<<",\"closed_roots\":[";
  bool first=true;
  for(auto a:roots)if(bits[a]){if(!first)std::cout<<',';std::cout<<a;first=false;}
  std::cout<<"]}\n";
  if(retained){std::ofstream f(argv[2],std::ios::binary);f.write((char*)bits.data(),N);if(!f)throw std::runtime_error("write");}
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
