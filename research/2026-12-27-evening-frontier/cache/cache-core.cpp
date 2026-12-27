// A sufficient core of accepted whole-row subproofs. A row is live only
// when every recorded donor atom survives, AND each referenced donor row
// itself has a live proof. This is conservative (whole-row dependencies).
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
#include <queue>
using namespace std;
struct Bits { array<uint64_t,4> a{}; };
void ck(bool b,const char*p){if(!b)throw runtime_error(p);}
bool has(Bits const& b,int x,int y){
 for(int i=x/64;i<=(y-1)/64;i++){int lo=max(x,i*64)-i*64,hi=min(y,(i+1)*64)-i*64;uint64_t m=(~uint64_t(0)<<lo)&(~uint64_t(0)>>(64-hi));if((b.a[i]&m)!=m)return false;}return true;
}
bool empty(Bits const& b){return !(b.a[0]|b.a[1]|b.a[2]|b.a[3]);}
int main(int argc,char**argv)try{
 ck(argc>=5,"rows D root cache-dir...");int D=stoi(argv[2]),root=stoi(argv[3]);ck(1<=D&&D<=256,"D");
 ifstream f(argv[1]);ck(bool(f),"mask");vector<Bits> rows;string line;
 while(getline(f,line)){Bits b;istringstream s(line);int a,z,prev=0;while(s>>a){ck(bool(s>>z)&&prev<=a&&a<z&&z<=D,"row runs");prev=z;for(int k=a;k<z;k++)b.a[k/64]|=uint64_t(1)<<(k%64);}ck(s.eof(),"row syntax");rows.push_back(b);}ck(f.eof(),"table read");
 int n=rows.size();ck(0<=root&&root<n,"root");vector<unsigned char> seen(n);vector<int> dist(n,-1),degree(n);queue<int> todo;long long edges=0,initial=0,missing=0;
 auto bad=[&](int r,int d){if(dist[r]<0){dist[r]=d;todo.push(r);}};
 auto scan=[&](auto act){
 fill(seen.begin(),seen.end(),0);
 for(int d=4;d<argc;d++){
  vector<unsigned char> thisround(n);vector<string> paths;
  for(auto &p:filesystem::directory_iterator(argv[d]))if(p.is_regular_file()&&p.path().filename().string().starts_with("dep."))paths.push_back(p.path());
  ck(!paths.empty(),"empty cache");sort(paths.begin(),paths.end());
  for(auto &p:paths){ifstream in(p,ios::binary);ck(bool(in),"cache file");int r,num;
   while(in.read((char*)&r,4)){
    ck(bool(in.read((char*)&num,4))&&0<=r&&r<n&&0<=num&&num<=10000000&&!thisround[r],"cache header/order");thisround[r]=1;
    bool use=!seen[r]&&!empty(rows[r]);seen[r]=1;vector<int> deps;bool fail=false;int prev=-1,oldhi=-1;
    for(int j=0;j<num;j++){int x,l,h;ck(bool(in.read((char*)&x,4).read((char*)&l,4).read((char*)&h,4))&&0<=x&&x<n&&0<=l&&l<h&&h<=D,"cache span");ck(prev<x||(prev==x&&oldhi<l),"dep sorted merged");if(use){if(!has(rows[x],l,h))fail=true;if(x!=prev)deps.push_back(x);}prev=x;oldhi=h;}
    if(use)act(r,deps,fail||num==0);
   }ck(in.eof()&&in.gcount()==0,"cache trailing bytes");
  }
 }
 };
 scan([&](int r,vector<int> const& deps,bool fail){if(fail){bad(r,0);initial++;return;}for(int x:deps){degree[x]++;edges++;}});
 for(int r=0;r<n;r++)if(!empty(rows[r])&&!seen[r]){bad(r,0);missing++;}
 vector<size_t> off(n+1);for(int r=0;r<n;r++)off[r+1]=off[r]+degree[r];ck(off[n]==size_t(edges),"degree count");
 vector<int> rev(off[n]);fill(degree.begin(),degree.end(),0);
 scan([&](int r,vector<int> const& deps,bool fail){if(fail)return;for(int x:deps){auto i=off[x]+degree[x]++;ck(i<off[x+1],"degree overflow");rev[i]=r;}});
 for(int r=0;r<n;r++)ck(off[r]+degree[r]==off[r+1],"degree fill");
 while(!todo.empty()){int r=todo.front();todo.pop();for(size_t i=off[r];i<off[r+1];i++)bad(rev[i],dist[r]+1);}
 long long core=0,atoms=0,tainted=0;f.clear();f.seekg(0);
 for(int r=0;r<n;r++){ck(bool(getline(f,line)),"reread");if(!empty(rows[r])&&dist[r]<0){core++;for(auto x:rows[r].a)atoms+=__builtin_popcountll(x);cout<<line<<"\n";}else{if(!empty(rows[r]))tainted++;cout<<"\n";}}
 ck(!getline(f,line),"extra rows");
 cerr<<"initial invalid "<<initial<<" missing "<<missing<<" reverse edges "<<edges<<" tainted "<<tainted<<" core rows "<<core<<" core atoms "<<atoms<<" root distance "<<dist[root]<<" root live "<<(!empty(rows[root])&&dist[root]<0)<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
