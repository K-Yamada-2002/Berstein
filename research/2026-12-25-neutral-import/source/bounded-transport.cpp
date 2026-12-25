// Discovery-only checkpoint transport. Preserve old physical geometry,
// and conservatively request every reachable clone of every recorded donor
// atom. Clone support has been checked separately to lie inside old
// supported shapes. Subsequent full fixed-table replay is mandatory.
#include <bits/stdc++.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace std;
using U=uint32_t; using LL=uint64_t;
struct Band{U a,b;};struct Dep{U r,a,b;};
struct Bits {array<LL,4> s{};bool put(U a,U b){bool ch=0;for(U i=a;i<b;i++){auto&x=s[i/64];LL m=LL(1)<<(i%64);if(!(x&m)){x|=m;ch=1;}}return ch;}bool overlap(U a,U b)const{for(U i=a;i<b;i++)if((s[i/64]>>(i%64))&1)return 1;return 0;}U count()const{U n=0;for(auto x:s)n+=__builtin_popcountll(x);return n;}};
void check(bool a,const char*m){if(!a)throw runtime_error(m);}
int main(int ac,char**av)try{
 check(ac==8,"config old-checkpoint new-checkpoint rootrow a b maxblocks");
 ifstream cfg(av[1]);U N,K,W,D;cfg>>N>>K>>W>>D;check(cfg&&D<=256&&K<=100,"config");
 vector<U>mp(K),pos(K);vector<vector<U>>cl(N);
 for(U i=0;i<K;i++){cfg>>mp[i];check(mp[i]<N,"projection");pos[i]=cl[mp[i]].size();cl[mp[i]].push_back(i);}
 vector<array<int,4>>nx(K);for(auto&r:nx)for(auto&a:r){cfg>>a;check(a>=-1&&a<int(K),"edge");}
 auto decode=[&](U r,U n){U g=r/W;return array<U,4>{g/2/n,g/2%n,g%2,r%W};};
 auto encode=[&](U i,U j,U z,U k,U n){return (2*(i*n+j)+z)*W+k;};
 const U oldrows=2*N*N*W,newrows=2*K*K*W;
 vector<vector<vector<U>>> reach(K,vector<vector<U>>(N));
 for(U i=0;i<K;i++){
  set<U>all,cur{i};for(int d=0;d<=8;d++){
   set<U>next;
   for(U x:cur){all.insert(x);if(nx[x][3]>=0)all.insert(nx[x][3]);for(int k=0;k<3;k++)if(nx[x][k]>=0)next.insert(nx[x][k]);}
   cur.swap(next);
  }
  for(U x:all)reach[i][mp[x]].push_back(x);
 }
 int fd=open(av[2],O_RDONLY);check(fd>=0,"open");struct stat st{};check(fstat(fd,&st)==0&&st.st_size%4==0,"size");
 const U* data=(const U*)mmap(nullptr,st.st_size,PROT_READ,MAP_PRIVATE,fd,0);check(data!=MAP_FAILED,"mmap");
 size_t words=st.st_size/4;check(words>=7&&data[0]==0x48475a31&&data[1]==N&&data[2]==W&&data[3]==D&&data[4]==16&&data[5]==8,"old header");
 U count=data[6];vector<size_t>offset(count);vector<int>head(oldrows,-1),next(count,-1);
 size_t at=7;for(U k=0;k<count;k++){
  check(at+3<=words,"header bounds");offset[k]=at;U r=data[at],nt=data[at+1],nd=data[at+2];check(r<oldrows&&nt>0,"old block");next[k]=head[r];head[r]=k;at+=3+2*nt+3ULL*nd;check(at<=words,"block size");
 }check(at==words,"exact length");
 vector<Bits>wanted(newrows),proved(newrows);vector<unsigned char>queued(newrows);deque<U>todo;
 vector<array<LL,2>>visited(count);
 auto req=[&](U r,U a,U b){check(r<newrows&&a<b&&b<=D,"request");if(wanted[r].put(a,b)&&!queued[r]){queued[r]=1;todo.push_back(r);}};
 U root=stoul(av[4]),a=stoul(av[5]),b=stoul(av[6]);LL cap=stoull(av[7]);req(root,a,b);
 ofstream out(av[3],ios::binary);check(bool(out),"write");
 auto put=[&](U x){out.write((char*)&x,4);};
 for(U x:{0x48475a31u,K,W,D,16u,8u,0u})put(x);
 LL blocks=0,targets=0,donors=0,old_deps=0,rows=0,skipped=0;
 vector<Dep> deps;
 while(!todo.empty()&&blocks<cap){
  U r=todo.front();todo.pop_front();queued[r]=0;rows++;
  auto [x,y,sg,bn]=decode(r,K);U i=mp[x],j=mp[y],oldrow=encode(i,j,sg,bn,N);
  U slot=pos[x]*cl[j].size()+pos[y];check(slot<128,"clone index");
  for(int bi=head[oldrow];bi>=0&&blocks<cap;bi=next[bi]){
   if((visited[bi][slot/64]>>(slot%64))&1)continue;
   const U* p=data+offset[bi];U nt=p[1],nd=p[2];bool needed=0;
   for(U t=0;t<nt;t++)if(wanted[r].overlap(p[3+2*t],p[4+2*t]))needed=1;
   if(!needed)continue;
   visited[bi][slot/64]|=LL(1)<<(slot%64);
   
   deps.clear();auto z=p+3+2*nt;
   for(U t=0;t<nd;t++,z+=3){
    auto [u,v,sign,k]=decode(z[0],N);U l=z[1],h=z[2];check(l<h&&h<=D,"donor range");
    auto add=[&](U aa,U bb){for(U s:reach[aa][u])for(U t:reach[bb][v])deps.push_back({encode(s,t,sign,k,K),l,h});};
    auto n=deps.size();add(x,y);add(y,x);check(deps.size()>n,"missing projected donor move");
   }
   sort(deps.begin(),deps.end(),[](Dep a,Dep b){return tie(a.r,a.a,a.b)<tie(b.r,b.a,b.b);});
   size_t cursor=0;for(auto d:deps){if(cursor&&deps[cursor-1].r==d.r&&d.a<=deps[cursor-1].b)deps[cursor-1].b=max(deps[cursor-1].b,d.b);else deps[cursor++]=d;}deps.resize(cursor);
   // Refuse a large overapproximation rather than manufacturing huge
   // dependency graphs. This leaves that target pending for an exact
   // local recapture in the destination chart.
   if(deps.size()>min(size_t(512),size_t(4)*nd+32)){skipped++;continue;}
   for(U t=0;t<nt;t++){U l=p[3+2*t],h=p[4+2*t];check(l<h&&h<=D,"target range");check(!proved[r].overlap(l,h),"unique ownership");req(r,l,h);proved[r].put(l,h);targets+=h-l;}
   put(r);put(nt);put(deps.size());for(U t=0;t<nt;t++){put(p[3+2*t]);put(p[4+2*t]);}
   for(auto d:deps){put(d.r);put(d.a);put(d.b);req(d.r,d.a,d.b);}
   blocks++;donors+=deps.size();old_deps+=nd;
   if(blocks%100000==0)cout<<"blocks "<<blocks<<" targets "<<targets<<" donor_runs "<<donors<<" queue "<<todo.size()<<endl;
  }
 }
 check(blocks<=UINT32_MAX,"block count");out.seekp(24);put(blocks);out.close();check(bool(out),"write done");
 LL want=0,proof=0;U pending=0;
 for(U r=0;r<newrows;r++){auto w=wanted[r].count(),p=proved[r].count();check(p<=w,"proved subset");want+=w;proof+=p;pending+=w>p;}
 cout<<"RESULT blocks "<<blocks<<" old_donors "<<old_deps<<" new_donors "<<donors<<" wanted "<<want<<" locally_proved "<<proof<<" pending_rows "<<pending<<" unprocessed_queue "<<todo.size()<<" row_pops "<<rows<<" skipped_expensive "<<skipped<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
