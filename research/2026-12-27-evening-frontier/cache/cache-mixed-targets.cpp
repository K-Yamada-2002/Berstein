// Conservative exact next-demand selection from mixed atom/row caches,
// newest cache directories first. A: dir = parent-labelled five-int
// captures. R: dir = previous three-int whole-row captures.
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
struct Bits{array<uint64_t,4>a{};};
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
uint64_t bitmask(int lo,int hi){return (~uint64_t(0)<<lo)&(~uint64_t(0)>>(64-hi));}
void setrange(Bits&b,int x,int y){for(int i=x/64;i<=(y-1)/64;i++)b.a[i]|=bitmask(max(x,i*64)-i*64,min(y,(i+1)*64)-i*64);}
bool has(Bits const&b,int x,int y){for(int i=x/64;i<=(y-1)/64;i++){auto m=bitmask(max(x,i*64)-i*64,min(y,(i+1)*64)-i*64);if((b.a[i]&m)!=m)return false;}return true;}
int count(Bits const&b){int n=0;for(auto x:b.a)n+=__builtin_popcountll(x);return n;}
int main(int argc,char**argv)try{
 ck(argc>=4,"rows D A:dir R:dir ...");int D=stoi(argv[2]);ck(1<=D&&D<=256,"D");
 ifstream f(argv[1]);ck(bool(f),"rows");vector<Bits> rows;string l;
 while(getline(f,l)){Bits b;istringstream s(l);int a,z,prev=0;while(s>>a){ck(bool(s>>z)&&prev<=a&&a<z&&z<=D,"runs");prev=z;setrange(b,a,z);}ck(s.eof(),"syntax");rows.push_back(b);}ck(f.eof(),"EOF");
 int N=rows.size();vector<unsigned char> seen(N);vector<Bits> invalid(N);
 long long fullA=0,fullR=0,atomRows=0,rowRows=0,atomAffected=0,atomAffectedFull=0,rowAffected=0,spanCount=0,unseen=0;
 for(int k=3;k<argc;k++){
  string arg=argv[k];ck(arg.size()>2&&arg[1]==':'&&(arg[0]=='A'||arg[0]=='R'),"cache type");bool atom=arg[0]=='A';vector<unsigned char> thisround(N);long long selected=0;
  for(auto p:filesystem::directory_iterator(arg.substr(2)))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep.")){
   ifstream in(p.path(),ios::binary);ck(bool(in),"cache");int r,n;
   while(in.read((char*)&r,4)){
    ck(bool(in.read((char*)&n,4))&&0<=r&&r<N&&0<=n&&n<=10000000&&!thisround[r],"header");thisround[r]=1;bool use=!seen[r];seen[r]=1;if(use)selected++;
    Bits touched,bad;bool missing=false;
    for(int i=0;i<n;i++){
     int x,a,b,l=0,h=D;
     ck(bool(in.read((char*)&x,4).read((char*)&a,4).read((char*)&b,4))&&0<=x&&x<N&&0<=a&&a<b&&b<=D,"span");
     if(atom)ck(bool(in.read((char*)&l,4).read((char*)&h,4))&&0<=l&&l<h&&h<=D,"parent span");
     spanCount++;if(use){setrange(touched,l,h);if(!has(rows[x],a,b)){setrange(bad,l,h);missing=true;}}
    }
    if(use){
     int total=count(rows[r]);if(atom){atomRows++;fullA+=total;for(int i=0;i<4;i++)invalid[r].a[i]=rows[r].a[i]&(bad.a[i]|~touched.a[i]);int n=count(invalid[r]);atomAffected+=n;if(n)atomAffectedFull+=total;}
     else{rowRows++;fullR+=total;if(missing||(!n&&total))invalid[r]=rows[r];rowAffected+=count(invalid[r]);}
    }
   }ck(in.eof()&&in.gcount()==0,"cache EOF");
  }
  cerr<<"cache "<<arg[0]<<" selected "<<selected<<"\n";
 }
 long long affectedRows=0,affectedAtoms=0;
 for(int r=0;r<N;r++){
  if(!seen[r]){invalid[r]=rows[r];unseen++;}
  int n=count(invalid[r]);if(n){affectedRows++;affectedAtoms+=n;cout<<r<<" "<<n;for(int z=0;z<D;z++)if(invalid[r].a[z/64]&(uint64_t(1)<<(z%64)))cout<<" "<<z;cout<<"\n";}
 }
 cerr<<"rows "<<N<<" atom_rows "<<atomRows<<" row_rows "<<rowRows<<" unseen "<<unseen<<" spans "<<spanCount<<" affected_rows "<<affectedRows<<" affected_atoms "<<affectedAtoms<<" atom_affected "<<atomAffected<<" atom_affected_whole "<<atomAffectedFull<<" atom_spared "<<atomAffectedFull-atomAffected<<" row_affected "<<rowAffected<<"\n";
 return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
