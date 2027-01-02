#include <map>
#include <sys/mman.h>
// Extract a transitive closure with alternate recorded local covers.
// Each demanded atom selects one valid record; all its dependencies are
// required. An atom with no valid record is marked for new exact repair.
// Original algorithm extracted closure under the recorded
// sufficient local-cover proofs. Retained donor dependencies are all checked.
// This is only an accelerator: independent exact arithmetic replay is final.
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
#include <deque>
#include <algorithm>
#include <chrono>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace std;
struct Bits{array<uint64_t,4>a{};};
void check(bool b,const char*s){if(!b)throw runtime_error(s);}
uint64_t mask(int a,int b){return (~uint64_t(0)<<a)&(~uint64_t(0)>>(64-b));}
int count(const Bits&b){int n=0;for(auto x:b.a)n+=__builtin_popcountll(x);return n;}
bool has(const Bits&b,int a,int h){for(int k=a/64;k<=(h-1)/64;k++){auto x=mask(max(a,k*64)-k*64,min(h,(k+1)*64)-k*64);if((b.a[k]&x)!=x)return false;}return true;}
void setR(Bits&b,int a,int h){for(int k=a/64;k<=(h-1)/64;k++)b.a[k]|=mask(max(a,k*64)-k*64,min(h,(k+1)*64)-k*64);}
bool intersect(const Bits&b,int a,int h){for(int k=a/64;k<=(h-1)/64;k++)if(b.a[k]&mask(max(a,k*64)-k*64,min(h,(k+1)*64)-k*64))return true;return false;}
bool subset(const Bits&a,const Bits&b){for(int k=0;k<4;k++)if(a.a[k]&~b.a[k])return false;return true;}
Bits difference_bits(const Bits&a,const Bits&b){Bits c;for(int k=0;k<4;k++)c.a[k]=a.a[k]&~b.a[k];return c;}
int main(int ac,char**av)try{
 check(ac>=7,"candidate-mask D roots output-wanted output-repair cache-dir... newest first");int D=stoi(av[2]);check(1<=D&&D<=256,"D");ifstream f(av[1]);vector<Bits> live;string l;
 while(getline(f,l)){Bits b;istringstream s(l);int a,h,prev=-1;while(s>>a){check(bool(s>>h)&&prev<a&&a<h&&h<=D,"runs");setR(b,a,h);prev=h;}check(s.eof(),"input");live.push_back(b);}
 int N=live.size();struct Loc{int fd=-1,n=0;uint64_t off=0;};vector<vector<Loc>> choices(N);vector<int>fds;map<int,pair<const int*,uint64_t>> mapped;
 auto rd=[&](int fd,void*p,size_t n,uint64_t off){auto*b=(char*)p;while(n){ssize_t k=pread(fd,b,n,off);check(k>0,"pread");b+=k;n-=k;off+=k;}};
 for(int k=6;k<ac;k++){
  vector<unsigned char> seen(N);
  for(auto path:filesystem::directory_iterator(av[k]))if(path.is_regular_file()&&path.path().filename().string().starts_with("dep.")){
   int fd=open(path.path().c_str(),O_RDONLY);check(fd>=0,"cache open");struct stat st;check(fstat(fd,&st)==0&&st.st_size%4==0,"size");if(!st.st_size){close(fd);continue;}fds.push_back(fd);
   uint64_t off=0,end=st.st_size;
   const int* raw=(const int*)mmap(nullptr,end,PROT_READ,MAP_PRIVATE,fd,0);
   check(raw!=MAP_FAILED,"cache mmap");mapped.emplace(fd,make_pair(raw,end));madvise((void*)raw,end,MADV_SEQUENTIAL);
   while(off<end){check(end-off>=8,"header");const int* h=raw+off/4;off+=8;int r=h[0],n=h[1];check(0<=r&&r<N&&0<=n&&end-off>=20ULL*n&&!seen[r],"record");seen[r]=1;choices[r].push_back({fd,n,off});off+=20ULL*n;}
   check(off==end,"cache trailing");
  }
 }
 vector<vector<unsigned char>> memo(N);long long memo_rows=0;
 vector<int> buffer;
 vector<Bits> want(N),done(N),repair(N);vector<unsigned char> queued(N);vector<int> queue;
 long long added=0,visited=0,queries=0;
 auto add=[&](int r,int a,int h){check(0<=r&&r<N&&0<=a&&a<h&&h<=D&&has(live[r],a,h),"donor not in stable candidate");int prev=count(want[r]);setR(want[r],a,h);int diff=count(want[r])-prev;if(diff){added+=diff;if(!queued[r]){queue.push_back(r);queued[r]=1;}}};
 {ifstream f(av[3]);int r,a,h;while(f>>r>>a>>h)add(r,a,h);check(f.eof(),"root input");}
 while(!queue.empty()){
  vector<int> current;current.swap(queue);sort(current.begin(),current.end(),[&](int a,int b){auto x=choices[a].empty()?Loc{}:choices[a].front(),y=choices[b].empty()?Loc{}:choices[b].front();return tie(x.fd,x.off,a)<tie(y.fd,y.off,b);});
  for(int r:current){queued[r]=0;Bits todo=difference_bits(want[r],done[r]);if(!count(todo))continue;

  // Cache the EXACT newest-first winning record for every live atom
  // of a row the first time it is demanded. Validity is independent
  // of demand; record ordering and donor span traversal are preserved.
  auto& win=memo[r];
  if(win.empty()){
   check(choices[r].size()<255,"too many alternatives");win.assign(D,255);memo_rows++;
   Bits remaining_all=live[r];
   for(int h0=0;h0<int(choices[r].size());h0++){
    if(!count(remaining_all))break;
    auto loc=choices[r][h0];int n=loc.n;auto raw=mapped.at(loc.fd);
    check(loc.off+20ULL*n<=raw.second,"mapped proof record");
    const int*p=raw.first+loc.off/4;Bits touched,bad;queries++;
    for(int k=0;k<n;k++,p+=5){int i=p[0],a=p[1],h=p[2],l=p[3],u=p[4];
     check(0<=i&&i<N&&0<=a&&a<h&&h<=D&&0<=l&&l<u&&u<=D,"capture");
     if(intersect(remaining_all,l,u)){setR(touched,l,u);if(!has(live[i],a,h))setR(bad,l,u);}
    }
    Bits valid;for(int k=0;k<4;k++)valid.a[k]=remaining_all.a[k]&touched.a[k]&~bad.a[k];
    for(int z=0;z<D;z++)if(has(valid,z,z+1))win[z]=h0;
    remaining_all=difference_bits(remaining_all,valid);
   }
  }
  Bits remaining=todo;vector<Bits> chosen(choices[r].size());
  for(int z=0;z<D;z++)if(has(todo,z,z+1)&&win[z]!=255){setR(chosen[win[z]],z,z+1);remaining.a[z/64]&=~(uint64_t(1)<<(z%64));}
  for(int h0=0;h0<int(chosen.size());h0++)if(count(chosen[h0])){
   auto loc=choices[r][h0];auto raw=mapped.at(loc.fd);auto p=raw.first+loc.off/4;
   for(int k=0;k<loc.n;k++,p+=5)if(intersect(chosen[h0],p[3],p[4]))add(p[0],p[1],p[2]);
  }
  for(int k=0;k<4;k++){repair[r].a[k]|=remaining.a[k];done[r].a[k]|=todo.a[k];}
  if(queries%10000==0)cerr<<"queries "<<queries<<" demanded atoms "<<added<<" queue "<<queue.size()<<endl;
  }
  cerr<<"BATCH memo "<<memo_rows<<" queries "<<queries<<" demanded atoms "<<added<<" next "<<queue.size()<<endl;
 }
 ofstream out(av[4]);long long retained=0;
 for(int i=0;i<N;i++){auto b=want[i];check(subset(b,done[i]),"unfinished");int n=count(b);if(n)visited++;retained+=n;int a=-1;for(int z=0;z<=D;z++){bool in=z<D&&has(b,z,z+1);if(in&&a<0)a=z;else if(!in&&a>=0){out<<a<<" "<<z<<" ";a=-1;}}out<<"\n";}
 check(added==retained&&bool(out),"write");ofstream rf(av[5]);long long targets=0,atoms=0;
 for(int r=0;r<N;r++){int n=count(repair[r]);if(!n)continue;rf<<r<<" "<<n;for(int z=0;z<D;z++)if(has(repair[r],z,z+1))rf<<" "<<z;rf<<"\n";targets++;atoms+=n;}
 check(bool(rf),"repair output");cerr<<"repair rows "<<targets<<" atoms "<<atoms<<endl;
 cerr<<"FINAL rows "<<N<<" active "<<visited<<" atoms "<<retained<<" queries "<<queries<<endl;
 for(int fd:fds){auto r=mapped.at(fd);munmap((void*)r.first,r.second);close(fd);}
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
