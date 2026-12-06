// Largest subfamily closed under the recorded successful one-step witnesses.
// Not a new checker of those witnesses. A nonempty output needs independent replay.
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/stat.h>
using U=uint64_t;
void need(bool b,const char* m){if(!b)throw std::runtime_error(m);}
int main(int arg,char**v){
 try{
  need(arg==4,"usage checkpoint closed.bin max-sweeps");
  int fd=open(v[1],O_RDONLY);need(fd>=0,"open");
  struct stat st{};need(fstat(fd,&st)==0&&st.st_size>0,"stat");
  U bytes=st.st_size;
  auto p=static_cast<const U*>(mmap(nullptr,bytes,PROT_READ,MAP_PRIVATE,fd,0));
  need(p!=MAP_FAILED,"mmap");madvise(const_cast<U*>(p),bytes,MADV_SEQUENTIAL);
  auto Q=p;
  need(*Q++==0x53434f5045303031ull,"format");
  U n=*Q++,t=*Q++;need(n%t==0&&n<=UINT32_MAX,"shape or ID width");
  auto activep=reinterpret_cast<const unsigned char*>(Q)+2*n;
  std::vector<unsigned char> active(activep,activep+n);
  Q+=3*n/8;need((3*n)%8==0,"bad alignment");
  U rr=*Q++;std::vector<U> roots(Q,Q+rr);Q+=rr;
  const U* stats=Q;Q+=4;U q=*Q++;Q+=q;
  U count=*Q++;std::vector<const U*> E;E.reserve(count);
  U current=0;
  for(U i=0;i<count;i++){
   auto a=*Q,d=Q[1];need(a<n&&d>0&&d<n&&active[a],"bad recorded dependency");E.push_back(Q);Q+=d+2;
   ++current;
  }
  need(8*U(Q-p)==bytes,"unexpected checkpoint bytes");
  std::cout<<"{\"stage\":\"start\",\"cells\":"<<stats[0]<<",\"checked_atoms\":"<<stats[1]<<",\"recorded_survivors\":"<<current<<"}"<<std::endl;
  bool closed=false;int limit=std::stoi(v[3]);
  for(int k=0;k<limit;++k){
   U losses=0;
   auto visit=[&](const U* a){
    if(!active[a[0]])return;
    for(U j=0;j<a[1];++j){U z=a[2+j];need(z<n,"dependency index");if(!active[z]){active[a[0]]=0;++losses;break;}}
   };
   if(k%2)for(auto i=E.rbegin();i!=E.rend();++i)visit(*i);
   else for(auto a:E)visit(a);
   need(losses<=current,"count");
   current-=losses;U activeRoots=0;
   for(auto a:roots)if(active[a])++activeRoots;
   std::cout<<"{\"sweep\":"<<k+1<<",\"dropped\":"<<losses<<",\"remaining\":"<<current<<",\"roots_remaining\":"<<activeRoots<<"}"<<std::endl;
   if(!losses||!current){closed=true;break;}
  }
  if(!closed)return 3;
  if(current){std::ofstream o(v[2],std::ios::binary);o.write(reinterpret_cast<const char*>(active.data()),n);need(bool(o),"write");}
  return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
