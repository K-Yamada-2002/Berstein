#define WIDTH_AS_LIBRARY
#include "recur.hpp"
#include <chrono>
#include <map>
#include <tuple>
using Key=array<int,10>;
map<Key,bool> memo;
unordered_map<int,vector<Key>> pos,neg;
int domhit=0,negativehit=0;
bool contains(const Key& a,const Key& b){if(a[0]!=b[0])return false;for(int j=1;j<=7;j+=2)if(a[j]>b[j]||a[j+1]<b[j+1])return false;return true;}
int ncheck=0,hits=0,cap,seconds;
int remaining=0;
chrono::steady_clock::time_point t0;
array<int,20> passed{},rejected{};
bool expired(){return ncheck>=cap||chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-t0).count()>=seconds;}
bool solve(Key key){
  auto it=memo.find(key);if(it!=memo.end()){hits++;return it->second;}
  auto &p=pos[key[0]];
  for(const auto& k:p)if(k[9]>=key[9]&&contains(k,key)){domhit++;return true;}
  // Rejections are not geometric nonexistence; only cache exact queries. 
  if(expired())throw runtime_error("budget exhausted");
  auto [id,xl,xh,yl,yh,kl,kh,hl,hh,L]=key;
  if(L==0)return true;
  int g=id/W,k=id%W-W;
  Query q{g/2/N,g/2%N,g%2,{{xl,xh},{yl,yh},{kl,kh}},0,0,{{hl*(Q/16),hh*(Q/16)}}};
  int saved=remaining;remaining=L-1;ncheck++;
  bool ok=q.proof(0);remaining=saved;
  memo.emplace(key,ok);if(ok)pos[key[0]].push_back(key);(ok?passed:rejected)[L]++;
  return ok;
}
bool subproof(const vector<Capture>& children){
 if(remaining==0)return true;
 int L=remaining;
 for(auto z:children)for(int j=z.lo;j<z.hi;j++){
    Int lo=max(z.hl,Int(j)*Q),hi=min(z.hh,Int(j+1)*Q);
    if(lo>=hi)continue;
    if(!solve({z.row,z.xl,z.xh,z.yl,z.yh,z.kl,z.kh,int(lo/(Q/16)),int(ceil_q(hi,Q/16)),L}))return false;
 }
 return true;
}
int main(int argc,char**argv) try{
 check(argc==9,"chart rows S layers cap seconds deadfile clipSplits");
 S=stoi(argv[3]);G=8;R=8;depth=7;min_digits=1;load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int layers=stoi(argv[4]);cap=stoi(argv[5]);seconds=stoi(argv[6]);clip_splits=stoi(argv[8]);
 ifstream fin(argv[7]);check(bool(fin),"dead file");string ln;
 while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);int i,x,y,r,a;f>>i>>x>>y>>r>>a;check(erase_atom(i,x,y,r,a),"dead");}
 int a,b;cin>>a>>b;check(0<=a&&a<b&&b<=16*D,"height");
 capture=true;t0=chrono::steady_clock::now();bool ok=false;
 try{ok=solve({55991,S/8,S/4,S/8,S/4,-5,0,a,b,layers});}
 catch(const std::exception&e){cerr<<e.what()<<"\n";if(string(e.what())!="budget exhausted")return 1;}
 cout<<"accepted "<<ok<<" checked "<<ncheck<<" cached "<<memo.size()<<" hits "<<hits<<" dominance "<<domhit<<" boxes "<<calls<<" tested "<<tested<<" donors "<<offered<<"\n";
 for(int i=1;i<=layers;i++)cout<<"remaining "<<i<<" passed "<<passed[i]<<" rejected "<<rejected[i]<<"\n";
 if(ok){ofstream f("recursive-dom-success.tsv");for(auto [k,v]:memo)if(v){for(int x:k)f<<x<<" ";f<<"\n";}}
 return ok?0:2;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
