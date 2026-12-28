// Exact conservative merge of per-atom dependency captures after a
// selective replay. No assertion of global closure: all newly selected
// query geometry must have passed the actual checker first.
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int D=208;
struct Bits { array<uint64_t,4>a{}; };
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
bool bit(const Bits&b,int z){return bool(b.a[z/64]&(uint64_t(1)<<(z%64)));}
void put(Bits&b,int z){b.a[z/64]|=uint64_t(1)<<(z%64);}
void set(Bits&b,int a,int h){ck(0<=a&&a<h&&h<=D,"range");for(int z=a;z<h;z++)put(b,z);}
bool has(const Bits&b,int a,int h){for(int z=a;z<h;z++)if(!bit(b,z))return false;return true;}
bool subset(Bits a,Bits b){for(int i=0;i<4;i++)if(a.a[i]&~b.a[i])return false;return true;}
Bits difference_mask(Bits a,Bits b){for(int i=0;i<4;i++)a.a[i]&=~b.a[i];return a;}
int count(Bits a){int s=0;for(auto b:a.a)s+=__builtin_popcountll(b);return s;}
struct Cap{int x,a,b,l,h;};
struct Job{int row;Bits ask,erased,old,now,seenOld,seenNew;bool receipt=false,newFile=false,oldFile=false;vector<Cap> caps;};
int main(int argc,char**argv)try{
 ck(argc>=7,"rows targets delta new_cache output_file prior_atom_cache... (newest first)");
 vector<Bits> rows; string line;
 {ifstream f(argv[1]);ck(bool(f),"mask");while(getline(f,line)){Bits m;istringstream s(line);int a,b,old=-1;
  while(s>>a){ck(bool(s>>b)&&old<a&&a<b&&b<=D,"row syntax");set(m,a,b);old=b;}
  ck(s.eof(),"row EOF");rows.push_back(m);}ck(f.eof(),"mask EOF");}
 const int N=rows.size();vector<int> idx(N,-1);vector<Job> jobs;
 long long demands=0,reused=0;
 {ifstream f(argv[2]);ck(bool(f),"targets");int prev=-1;while(getline(f,line)){
  istringstream s(line);int r,n;ck(bool(s>>r>>n)&&prev<r&&r<N&&0<n&&n<=D,"target");prev=r;
  Job j{};j.row=r;int zprev=-1;
  for(int k=0;k<n;k++){int z;ck(bool(s>>z)&&zprev<z&&z<D&&bit(rows[r],z),"invalid target atom");put(j.ask,z);zprev=z;}
  ck((s>>ws).eof(),"target trailing");j.old=difference_mask(rows[r],j.ask);idx[r]=jobs.size();demands+=n;reused+=count(j.old);jobs.push_back(move(j));
 }ck(f.eof(),"targets EOF");}
 long long removed=0;
 {ifstream f(argv[3]);ck(bool(f),"delta");while(getline(f,line)){
  istringstream s(line);int r,n;ck(bool(s>>r>>n)&&0<=r&&r<N&&idx[r]>=0&&0<=n&&n<=D,"delta row");auto& j=jobs[idx[r]];ck(!j.receipt,"duplicate delta");j.receipt=true;int prev=-1;
  for(int k=0;k<n;k++){int z;ck(bool(s>>z)&&prev<z&&z<D&&bit(j.ask,z),"deletion not targeted");put(j.erased,z);prev=z;}
  ck((s>>ws).eof(),"delta trailing");removed+=n;j.now=difference_mask(j.ask,j.erased);
 }ck(f.eof(),"delta EOF");}
 for(auto&j:jobs)ck(j.receipt,"incomplete replay");
 long long spans=0,oldspans=0,newspans=0;
 auto read=[&](const string& path,bool newfile){
  vector<bool> seen(N);
  for(auto p:filesystem::directory_iterator(path))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep.")){
   ifstream in(p.path(),ios::binary);ck(bool(in),"cache");int r,n;
   while(in.read((char*)&r,4)){
    ck(bool(in.read((char*)&n,4))&&0<=r&&r<N&&0<=n&&n<=10000000&&!seen[r],"cache header");seen[r]=true;
    int k=idx[r];Job* j=k>=0?&jobs[k]:nullptr;
    if(newfile)ck(j!=nullptr,"unexpected new row");
    if(j){auto& f=newfile?j->newFile:j->oldFile;if(f){ck(!newfile,"duplicate new row");j=nullptr;}else f=true;}
    for(int i=0;i<n;i++){
     Cap c;ck(bool(in.read((char*)&c,sizeof(Cap)))&&0<=c.x&&c.x<N&&0<=c.a&&c.a<c.b&&c.b<=D&&0<=c.l&&c.l<c.h&&c.h<=D,"capture");
     spans++;if(!j)continue;
     const Bits& keep=newfile?j->now:j->old;
     auto &touched=newfile?j->seenNew:j->seenOld;
     // Only the retained parent atoms must keep their recorded dependencies.
     for(int z=c.l;z<c.h;){
      if(!bit(keep,z)){z++;continue;}int e=z+1;while(e<c.h&&bit(keep,e))++e;
      ck(has(rows[c.x],c.a,c.b),newfile?"new capture missing donor":"old retained capture missing donor");
      j->caps.push_back({c.x,c.a,c.b,z,e});set(touched,z,e);if(newfile)++newspans;else ++oldspans;z=e;
     }
    }
   }ck(in.eof()&&in.gcount()==0,"cache EOF");
  }
 };
 read(argv[4],true);for(int i=6;i<argc;i++)read(argv[i],false);
 ofstream out(argv[5],ios::binary);ck(bool(out),"output");long long merged=0,empty=0,new_uncovered=0;int partial=0;
 for(auto &j:jobs){
  ck(j.newFile&&(!count(j.old)||j.oldFile),"missing cache for retained parent");
  ck(subset(j.old,j.seenOld),"unaffected atoms without old dependency"); // target selector demands missing-touch atoms
  new_uncovered+=count(difference_mask(j.now,j.seenNew));partial+=count(j.old)>0;
  auto& c=j.caps;sort(c.begin(),c.end(),[](Cap a,Cap b){return tie(a.l,a.h,a.x,a.a,a.b)<tie(b.l,b.h,b.x,b.a,b.b);});
  size_t n=0;for(auto z:c){if(n&&c[n-1].x==z.x&&c[n-1].l==z.l&&c[n-1].h==z.h&&z.a<=c[n-1].b)c[n-1].b=max(c[n-1].b,z.b);else c[n++]=z;}
  int size=int(n);out.write((char*)&j.row,4);out.write((char*)&size,4);out.write((char*)c.data(),size*sizeof(Cap));ck(bool(out),"write");
  merged+=size;empty+=size==0;
 }
 cerr<<"rows "<<N<<" tasks "<<jobs.size()<<" demanded "<<demands<<" removed "<<removed<<" rechecked_retained "<<demands-removed<<" reused "<<reused<<" partial "<<partial<<" scanned "<<spans<<" old_clipped "<<oldspans<<" new_clipped "<<newspans<<" merged "<<merged<<" empty "<<empty<<" new_uncovered "<<new_uncovered<<"\n";
 return 0;
}catch(exception& e){cerr<<e.what()<<"\n";return 1;}
