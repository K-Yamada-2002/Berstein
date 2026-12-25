// Discovery-only incremental graft of already transported local captures.
// Accept only newly demanded target atoms, and cap the number of new donor
// obligations by their gain. No claim of closed proof until full replay.
#include <bits/stdc++.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace std;using U=uint32_t;using LL=uint64_t;
void check(bool ok,const char*s){if(!ok)throw runtime_error(s);}
struct File{
 int fd;size_t n;const U*p;
 File(const char*path){fd=open(path,O_RDONLY);check(fd>=0,"open");struct stat s{};check(fstat(fd,&s)==0&&s.st_size>=28&&s.st_size%4==0,"size");n=s.st_size/4;p=(const U*)mmap(nullptr,s.st_size,PROT_READ,MAP_PRIVATE,fd,0);check(p!=MAP_FAILED,"mmap");}
 ~File(){munmap((void*)p,n*4);close(fd);}
};
struct Bits{
 array<LL,4>b{};
 static LL mask(U a,U h,U i){U l=max(a,64*i)-64*i,r=min(h,64*(i+1))-64*i;return (r==64?~LL(0):(LL(1)<<r)-1)&(~LL(0)<<l);}
 U get(U a,U h)const{U n=0;for(U i=a/64;i<=(h-1)/64;i++)n+=__builtin_popcountll(b[i]&mask(a,h,i));return n;}
 bool has(U i)const{return (b[i/64]>>(i%64))&1;}
 void add(U a,U h){for(U i=a/64;i<=(h-1)/64;i++)b[i]|=mask(a,h,i);}
 U count()const{U n=0;for(auto x:b)n+=__builtin_popcountll(x);return n;}
};
int main(int argc,char**argv)try{
 check(argc==9,"seed pool deletions result root lo hi passes");
 File seed(argv[1]),pool(argv[2]);
 for(int i=0;i<6;i++)check(seed.p[i]==pool.p[i],"binding");
 U N=seed.p[1],W=seed.p[2],D=seed.p[3],R=2*N*N*W;check(D<=256&&seed.p[0]==0x48475a31,"format");
 U rr=stoul(argv[5]),ra=stoul(argv[6]),rb=stoul(argv[7]),passes=stoul(argv[8]);
 check(rr<R&&ra<rb&&rb<=D,"root");
 vector<Bits>wanted(R),proved(R);unordered_map<U,Bits>del;
 {ifstream f(argv[3]);check(bool(f),"deletion list");U r,a;while(f>>r>>a){check(r<R&&a<D,"deletion");del[r].add(a,a+1);}check(f.eof(),"format deletion");}
 auto bad=[&](U r,U a,U b){auto it=del.find(r);return it!=del.end()&&it->second.get(a,b)>0;};
 check(!bad(rr,ra,rb),"root deleted");
 ofstream out(argv[4],ios::binary);check(bool(out),"output");for(U i=0;i<6;i++)out.write((char*)(seed.p+i),4);U cnt=0;out.write((char*)&cnt,4);
 auto put=[&](U x){out.write((char*)&x,4);};
 auto range=[&](U r,U a,U b){check(r<R&&a<b&&b<=D,"block range");};
 LL want=0,proof=0,removedseed=0,accepted=0,extraTargets=0,extraDemands=0;
 auto request=[&](U r,U a,U b){want+=b-a-wanted[r].get(a,b);wanted[r].add(a,b);};
 auto addproof=[&](U r,U a,U b){range(r,a,b);check(!proved[r].get(a,b),"overlap");proved[r].add(a,b);proof+=b-a;request(r,a,b);};
 request(rr,ra,rb);
 size_t at=7;
 for(U z=0;z<seed.p[6];z++){
  check(at+3<=seed.n,"seed header");const U*p=seed.p+at;U r=p[0],nt=p[1],nd=p[2];size_t len=3+2*nt+3ULL*nd;check(at+len<=seed.n,"seed size");at+=len;
  bool ok=true;
  for(U t=0;t<nt;t++){U a=p[3+2*t],b=p[4+2*t];range(r,a,b);if(bad(r,a,b))ok=false;}
  auto u=p+3+2*nt;for(U t=0;t<nd;t++,u+=3){range(u[0],u[1],u[2]);if(bad(u[0],u[1],u[2]))ok=false;}
  if(!ok){removedseed++;continue;}
  for(U t=0;t<nt;t++)addproof(r,p[3+2*t],p[4+2*t]);
  u=p+3+2*nt;for(U t=0;t<nd;t++,u+=3)request(u[0],u[1],u[2]);
  out.write((char*)p,4*len);cnt++;
 }
 check(at==seed.n,"seed trailing");
 cout<<"SEED accepted "<<cnt<<" invalid "<<removedseed<<" wanted "<<want<<" proved "<<proof<<" missing "<<want-proof<<endl;
 for(U pass=0;pass<passes;pass++){
  LL oldwant=want,oldproof=proof,blocks=0,rejected_cost=0,rejected_del=0;at=7;
  for(U z=0;z<pool.p[6];z++){
   check(at+3<=pool.n,"pool header");const U*p=pool.p+at;U r=p[0],nt=p[1],nd=p[2];size_t len=3+2*nt+3ULL*nd;check(at+len<=pool.n,"pool size");at+=len;
   vector<pair<U,U>>target;U gain=0;
   for(U t=0;t<nt;t++){
    U a=p[3+2*t],b=p[4+2*t];range(r,a,b);
    if(wanted[r].get(a,b)<=proved[r].get(a,b))continue;
    for(U k=a;k<b;k++)if(wanted[r].has(k)&&!proved[r].has(k)&&!bad(r,k,k+1)){gain++;if(!target.empty()&&target.back().second==k)target.back().second++;else target.push_back({k,k+1});}
   }
   if(!gain)continue;
   LL cost=0;bool ok=true;
   auto u=p+3+2*nt;
   for(U t=0;t<nd;t++,u+=3){range(u[0],u[1],u[2]);if(bad(u[0],u[1],u[2])){rejected_del++;ok=false;break;}cost+=u[2]-u[1]-wanted[u[0]].get(u[1],u[2]);}
   if(!ok)continue;
   // First complete a no-new-demand saturation, then allow at most
   // half as many new atoms as the proven target gain.
   if((pass<2&&cost>0)||(pass>=2&&2*cost>gain)){rejected_cost++;continue;}
   put(r);put(target.size());put(nd);
   for(auto [a,b]:target){put(a);put(b);addproof(r,a,b);}
   u=p+3+2*nt;
   for(U t=0;t<nd;t++,u+=3){put(u[0]);put(u[1]);put(u[2]);request(u[0],u[1],u[2]);}
   blocks++;cnt++;accepted++;extraTargets+=gain;extraDemands+=cost;
  }
  check(at==pool.n,"pool trailing");
  cout<<"PASS "<<pass<<" blocks "<<blocks<<" gain "<<proof-oldproof<<" new "<<want-oldwant<<" missing "<<oldwant-oldproof<<" -> "<<want-proof<<" skipped_cost "<<rejected_cost<<" skipped_deleted "<<rejected_del<<endl;
  if(!blocks&&pass>=2)break;
 }
 out.seekp(24);put(cnt);out.close();check(bool(out),"write");
 cout<<"FINAL seed_invalid "<<removedseed<<" imported "<<accepted<<" imported_target "<<extraTargets<<" imported_new_demands "<<extraDemands<<" wanted "<<want<<" proven "<<proof<<" missing "<<want-proof<<" blocks "<<cnt<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
