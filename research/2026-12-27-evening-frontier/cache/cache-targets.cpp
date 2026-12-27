// A conservative invalidation scan for exact-local-cover dependency records.
// Newest directories first. Every retained mask is a subset of the earlier
// certified parent mask; if its stored donor atoms all persist, its proof
// still works. No claim of closure unless every nonempty row has a proof.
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
struct Bits { array<uint64_t,4> a{}; };
static void ck(bool b,const char* p){if(!b)throw runtime_error(p);}
static bool has(Bits const& b,int x,int y){
 for(int i=x/64;i<=(y-1)/64;i++){
  int lo=max(x,i*64)-i*64,hi=min(y,(i+1)*64)-i*64;
  uint64_t m=(~uint64_t(0)<<lo)&(~uint64_t(0)>>(64-hi));
  if((b.a[i]&m)!=m)return false;
 }return true;
}
static bool empty(Bits const& b){return !(b.a[0]|b.a[1]|b.a[2]|b.a[3]);}
int main(int argc,char**argv)try{
 ck(argc>=4,"rows D cache-dir...");int D=stoi(argv[2]);ck(1<=D&&D<=256,"D");
 ifstream f(argv[1]);ck(bool(f),"mask");vector<Bits> rows;string line;
 while(getline(f,line)){Bits b;istringstream s(line);int a,z,prev=0;while(s>>a){ck(bool(s>>z)&&prev<=a&&a<z&&z<=D,"row runs");prev=z;for(int k=a;k<z;k++)b.a[k/64]|=uint64_t(1)<<(k%64);}ck(s.eof(),"row syntax");rows.push_back(b);}
 ck(f.eof()&&!rows.empty(),"table read");int n=rows.size();vector<unsigned char> seen(n),invalid(n);
 long long records=0,spans=0,reused=0,invalidated=0,unseen=0,emptyrows=0;
 for(int d=3;d<argc;d++){
  vector<unsigned char> thisround(n);vector<string> paths;
  for(auto &p:filesystem::directory_iterator(argv[d]))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep."))paths.push_back(p.path());
  ck(!paths.empty(),"empty cache");sort(paths.begin(),paths.end());long long entries=0,used=0;
  for(auto &p:paths){ifstream in(p,ios::binary);ck(bool(in),"cache open");int r,num;
   while(in.read((char*)&r,4)){
    ck(bool(in.read((char*)&num,4))&&0<=r&&r<n&&0<=num&&num<=10000000,"cache header");ck(!thisround[r],"duplicate cache row");thisround[r]=1;entries++;records++;
    bool fail=false;
    for(int j=0;j<num;j++){int x,l,h;ck(bool(in.read((char*)&x,4).read((char*)&l,4).read((char*)&h,4))&&0<=x&&x<n&&0<=l&&l<h&&h<=D,"cache span");spans++;if(!seen[r]&&!has(rows[x],l,h))fail=true;}
    if(!seen[r]){seen[r]=1;used++;invalid[r]=fail||(!empty(rows[r])&&num==0);}
   }ck(in.eof()&&in.gcount()==0,"cache trailing");
  }cerr<<"cache "<<d-3<<" entries "<<entries<<" latest "<<used<<"\n";
 }
 for(int r=0;r<n;r++){if(empty(rows[r]))emptyrows++;else if(!seen[r]){unseen++;cout<<r<<" 0 0\n";}else if(invalid[r]){invalidated++;cout<<r<<" 0 0\n";}else reused++;}
 ck(reused+invalidated+unseen+emptyrows==n,"partition");
 cerr<<"rows "<<n<<" empty "<<emptyrows<<" reused "<<reused<<" invalidated "<<invalidated<<" unseen "<<unseen<<" records "<<records<<" spans "<<spans<<"\n";return 0;
}catch(exception& e){cerr<<e.what()<<"\n";return 1;}
