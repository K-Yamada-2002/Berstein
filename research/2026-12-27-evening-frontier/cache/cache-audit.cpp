// Independent donor-only coverage replay of every row in a small cache.
// Different geometry implementation from trim-cache.cpp; restrict the
// donor table to the captured spans, and the parent demand to retained atoms.
#define main independent_main
#include "verify-independent.cpp"
#undef main
#include <filesystem>
#include <map>
#include <set>
using namespace std;
int main(int argc,char**argv)try{
 check(argc==7,"chart frozen rows delta cache-dir S depth");S=stoi(argv[5]);depth=stoi(argv[6]);check(1<=S&&S<=128&&1<=depth&&depth<=16,"params");
 G=1;load(argv[1],argv[2]);load_shape_mask();tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 vector<Row> original;table.swap(original);table.resize(original.size());
 map<int,vector<int>> del;ifstream d(argv[3]);int r,n;while(d>>r>>n){check(0<=r&&r<int(table.size())&&n>=0,"delta");vector<int> v;int z,prev=-1;for(int i=0;i<n;i++){check(bool(d>>z)&&prev<z&&z<D,"atom");v.push_back(z);prev=z;}check(del.emplace(r,v).second,"duplicate delta");}check(d.eof(),"delta parse");
 vector<string> paths;for(auto p:filesystem::directory_iterator(argv[4]))if(p.path().filename().string().starts_with("dep."))paths.push_back(p.path());sort(paths.begin(),paths.end());
 set<int> seen;long long tested=0,passed=0,atoms=0,spans=0;
 for(auto path:paths){ifstream f(path,ios::binary);check(bool(f),"cache");while(f.read((char*)&r,4)){
  check(bool(f.read((char*)&n,4))&&0<=r&&r<int(table.size())&&n>=0&&seen.insert(r).second,"header");
  vector<int> touched;
  int prev=-1,hi=-1;
  for(int i=0;i<n;i++){int x,a,b;check(bool(f.read((char*)&x,4).read((char*)&a,4).read((char*)&b,4))&&0<=x&&x<int(table.size())&&0<=a&&a<b&&b<=D,"span");check(prev<x||(prev==x&&hi<a),"order");
   for(int z=a;z<b;z++)check(any_of(original[x].begin(),original[x].end(),[&](auto u){return u.a<=z&&z<u.b;}),"absent original donor");
   if(x!=prev)touched.push_back(x);table[x].push_back({a,b});prev=x;hi=b;spans++;
  }
  vector<unsigned char> live(D);for(auto[a,b]:original[r])for(int z=a;z<b;z++)live[z]=1;
  if(auto p=del.find(r);p!=del.end())for(int z:p->second){check(live[z],"delta absent");live[z]=0;}
  int count=0,g=r/W,b=r%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{b*T,(b+1)*T}},0,0,{}};
  for(int z=0;z<D;){if(!live[z]){z++;continue;}int a=z;while(z<D&&live[z])z++;q.need.push_back({a*Q,z*Q});count+=z-a;}
  bool ok=q.need.empty()||q.proof(0);tested++;passed+=ok;atoms+=count;cout<<r<<" "<<count<<" "<<n<<" "<<ok<<"\n";
  for(int x:touched)table[x].clear();
 }check(f.eof()&&f.gcount()==0,"cache EOF");}
 cerr<<"tested "<<tested<<" passed "<<passed<<" atoms "<<atoms<<" spans "<<spans<<"\n";return tested==passed?0:2;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
