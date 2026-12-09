#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
static void req(bool p,const char* t){if(!p)throw std::runtime_error(t);}
int main(int argc,char** argv){
 try {
  req(argc==3,"extract-solved-core checkpoint.zst mask-or-dash");
  std::string in=argv[1];req(!in.empty()&&in[0]=='/'&&in.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789/_.+-")==std::string::npos,"bad path");
  auto f=popen(("zstd -qdc -- "+in).c_str(),"r");req(f,"decoder");
  auto get=[&](){uint64_t a;req(fread(&a,8,1,f)==1,"short read");return a;};
  auto skip=[&](uint64_t n){static char tmp[1<<20];while(n){auto s=std::min<uint64_t>(n,sizeof tmp);req(fread(tmp,1,s,f)==s,"short skip");n-=s;}};
  req(get()==0x53434f5045303031ull,"bad checkpoint");
  auto n=get(),T=get();req(n<UINT32_MAX&&T>0,"bad shape");
  skip(3*n);
  std::vector<uint32_t> roots;auto R=get();for(size_t j=0;j<R;j++){auto a=get();req(a<n,"root out of bounds");roots.push_back(a);}
  const auto cells=get();skip(3*8);skip(8*get());
  const auto len=get();req(len<n,"bad witness count");
  std::vector<uint32_t> atom,offs(1,0),children;atom.reserve(len);offs.reserve(len+1);
  for(size_t i=0;i<len;i++){
   const auto a=get(),cnt=get();req(a<n&&cnt>0&&children.size()+cnt<UINT32_MAX,"bad row");
   req(i==0||atom.back()<a,"witnesses out of order");
   atom.push_back(a);
   for(size_t j=0;j<cnt;j++){auto b=get();req(b<n,"child out of bounds");children.push_back(b);}
   offs.push_back(children.size());
  }
  req(fgetc(f)==EOF&&pclose(f)==0,"unexpected tail");
  std::vector<uint64_t> bits((n+63)/64);
  for(uint32_t i:atom)bits[i/64]|=uint64_t(1)<<(i%64);
  std::vector<uint32_t> offsets(bits.size()+1);
  for(size_t i=0;i<bits.size();++i)offsets[i+1]=offsets[i]+std::popcount(bits[i]);
  req(offsets.back()==len,"sparse index count");
  auto ix=[&](uint32_t a)->int32_t{
    const uint64_t x=uint64_t(1)<<(a%64), y=bits[a/64];
    if(!(x&y))return -1;
    return int32_t(offsets[a/64]+std::popcount((x-1)&y));
  };
  std::vector<uint32_t> inv(len+1,0),queue;
  std::vector<bool> valid(len,true);
  for(size_t i=0;i<len;i++)for(size_t j=offs[i];j<offs[i+1];j++){
   auto k=ix(children[j]);
   if(k<0){if(valid[i]){valid[i]=false;queue.push_back(i);}}
   else ++inv[k+1];
  }
  const size_t first=queue.size();
  for(size_t i=1;i<inv.size();i++)inv[i]+=inv[i-1];
  auto pos=inv;std::vector<uint32_t> parents(inv.back());
  for(size_t i=0;i<len;i++)for(size_t j=offs[i];j<offs[i+1];j++){
   auto k=ix(children[j]);if(k>=0)parents[pos[k]++]=i;
  }
  for(size_t q=0;q<queue.size();q++){auto b=queue[q];for(auto j=inv[b];j<inv[b+1];j++){
   auto a=parents[j];if(valid[a]){valid[a]=false;queue.push_back(a);}
  }}
  size_t good_roots=0;for(auto r:roots)if(ix(r)>=0&&valid[ix(r)])good_roots++;
  if(std::string(argv[2])!="-"&&len>queue.size()){
   std::vector<char>A(std::min<uint64_t>(n,1<<20));
   std::ofstream f(argv[2],std::ios::binary);size_t pos=0;
   for(size_t b=0;b<n;b+=A.size()){
    const size_t c=std::min<size_t>(n,b+A.size());
    std::fill(A.begin(),A.end(),0);
    while(pos<len&&atom[pos]<c){if(valid[pos])A[atom[pos]-b]=1;++pos;}
    f.write(A.data(),c-b);
   }
   req(bool(f)&&pos==len,"mask write failed");
  }
  std::cout<<"{\"cells\":"<<cells<<",\"recorded\":"<<len<<",\"directly_open\":"<<first<<",\"removed\":"<<queue.size()<<",\"self_contained_rows\":"<<len-queue.size()<<",\"self_contained_roots\":"<<good_roots<<"}\n";
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
