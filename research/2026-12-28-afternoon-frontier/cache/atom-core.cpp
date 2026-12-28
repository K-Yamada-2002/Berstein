// Greatest surviving subtable for these fixed, selected captures only.
// A recent atom cache takes precedence over older row caches. This is a
// conservative closure screen, not proof of geometric impossibility.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstring>
#include <fcntl.h>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <vector>
using namespace std;
constexpr int D=208;
struct Bits { array<uint64_t,4>a{}; };
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
uint64_t mask(int l,int h){return (~0ULL<<l)&(~0ULL>>(64-h));}
void set(Bits&b,int l,int h){for(int i=l/64;i<=(h-1)/64;i++)b.a[i]|=mask(max(l,i*64)-i*64,min(h,(i+1)*64)-i*64);}
bool has(const Bits&b,int l,int h){for(int i=l/64;i<=(h-1)/64;i++){auto m=mask(max(l,i*64)-i*64,min(h,(i+1)*64)-i*64);if((b.a[i]&m)!=m)return false;}return true;}
int count(const Bits&b){int n=0;for(auto a:b.a)n+=__builtin_popcountll(a);return n;}
bool bit(const Bits&b,int z){return (b.a[z/64]>>(z%64))&1;}
struct File {string path;bool fine;int fd;size_t size;const unsigned char* p;};
struct Rec {int row,n;uint64_t offset;};
int read(const unsigned char *p){int x;memcpy(&x,p,4);return x;}
int main(int argc,char**argv)try{
 ck(argc>=6,"rows max_rounds root output_rows A:cache R:cache ...");
 int rounds=stoi(argv[2]),root=stoi(argv[3]);ck(1<=rounds&&rounds<=100,"rounds");
 vector<Bits> rows;string l;ifstream f(argv[1]);ck(bool(f),"rows");
 while(getline(f,l)){Bits m;istringstream s(l);int a,b,prev=-1;while(s>>a){ck(bool(s>>b)&&prev<a&&a<b&&b<=D,"row");set(m,a,b);prev=b;}ck(s.eof(),"row syntax");rows.push_back(m);}
 ck(f.eof(),"row EOF");int N=rows.size();ck(0<=root&&root<N,"root");
 vector<int> owner(N,-1);vector<File> files;vector<vector<Rec>> records;
 long long allspans=0,selectedspans=0;
 for(int d=5;d<argc;d++){
  string dir=argv[d];ck(dir.size()>2&&dir[1]==':'&&(dir[0]=='A'||dir[0]=='R'),"cache type");bool at=dir[0]=='A';int step=at?20:12;
  vector<unsigned char> seen(N);vector<string> paths;
  for(auto p:filesystem::directory_iterator(dir.substr(2)))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep."))paths.push_back(p.path());
  sort(paths.begin(),paths.end());long long selected=0;
  for(auto path:paths){
   int fd=open(path.c_str(),O_RDONLY);ck(fd>=0,"open");size_t bytes=filesystem::file_size(path);auto p=(const unsigned char*)mmap(nullptr,bytes,PROT_READ,MAP_PRIVATE,fd,0);ck(p!=MAP_FAILED,"mmap");madvise((void*)p,bytes,MADV_SEQUENTIAL);
   int fi=files.size();files.push_back(File{path,at,fd,bytes,p});records.emplace_back();uint64_t pos=0;
   while(pos<bytes){ck(pos+8<=bytes,"header length");int r=read(p+pos),n=read(p+pos+4);pos+=8;ck(0<=r&&r<N&&0<=n&&n<=10000000&&!seen[r],"header");seen[r]=1;ck(pos+uint64_t(step)*n<=bytes,"record length");
    allspans+=n;if(owner[r]<0){owner[r]=fi;records.back().push_back({r,n,pos});selected++;selectedspans+=n;}pos+=uint64_t(step)*n;
   }
  }cerr<<dir<<" selected "<<selected<<"\n";
 }
 cerr<<"all spans "<<allspans<<" selected spans "<<selectedspans<<"\n";
 auto total=[](const vector<Bits>& rows){long long n=0;for(auto m:rows)n+=count(m);return n;};
 for(int r=0;r<N;r++)if(owner[r]<0)rows[r]={};
 long long old=total(rows);bool closed=false;
 cout<<"initial "<<old<<" root "<<count(rows[root])<<"\n"<<flush;
 for(int k=1;k<=rounds;k++){
  vector<Bits> next=rows;long long removed=0,scanned=0;
  for(int fi=0;fi<int(files.size());fi++){
   const auto&file=files[fi];int step=file.fine?20:12;
   for(auto rec:records[fi]){
    const Bits alive=rows[rec.row];if(!count(alive))continue;
    Bits covered,bad;bool missing=false;auto p=file.p+rec.offset;
    for(int i=0;i<rec.n;i++,p+=step){
     int r=read(p),a=read(p+4),b=read(p+8);ck(0<=r&&r<N&&0<=a&&a<b&&b<=D,"span");
     int l=0,h=D;if(file.fine){l=read(p+12);h=read(p+16);ck(0<=l&&l<h&&h<=D,"parent span");}
     scanned++;set(covered,l,h);if(!has(rows[r],a,b)){set(bad,l,h);missing=true;if(!file.fine)break;}
    }
    auto& m=next[rec.row];if(!file.fine){if(missing||!rec.n)m={};}
    else for(int z=0;z<4;z++)m.a[z]&=covered.a[z]&~bad.a[z];
    removed+=count(alive)-count(m);
   }
  }
  long long now=total(next);ck(old-now==removed,"exact deletion partition");rows.swap(next);old=now;
  cout<<"round "<<k<<" atoms "<<now<<" removed "<<removed<<" root "<<count(rows[root])<<" scanned "<<scanned<<" root_atoms";
  for(int z=0;z<D;z++)if(bit(rows[root],z))cout<<" "<<z;cout<<"\n"<<flush;
  if(!removed){closed=true;break;}
  if(!now)break;
 }
 ofstream out(argv[4]);ck(bool(out),"output");
 for(auto m:rows){for(int z=0;z<D;){if(!bit(m,z)){z++;continue;}int e=z+1;while(e<D&&bit(m,e))e++;out<<z<<" "<<e<<" ";z=e;}out<<"\n";}
 cout<<"closed "<<closed<<" atoms "<<old<<" root "<<count(rows[root])<<"\n";
 for(auto file:files){munmap((void*)file.p,file.size);close(file.fd);}return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
