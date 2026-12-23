#define WIDTH_AS_LIBRARY
#include "recur.hpp"
#include <set>
#include <array>
#include <map>
#include <chrono>
using Key=array<int,9>;
set<Key> pool;
unordered_map<int,vector<Key>> byrow;
long long hcalls=0,dhits=0;
bool has(Key z){
 hcalls++;
 if(pool.count(z))return true;
 for(const Key& k:byrow[z[0]]){
    bool ok=true;for(int i=1;i<=7;i+=2)if(k[i]>z[i]||k[i+1]<z[i+1]){ok=false;break;}
    if(ok&&pool.count(k)){dhits++;return true;}
 }
 return false;
}
bool subproof(const vector<Capture>& children){
 for(auto z:children)for(int j=z.lo;j<z.hi;j++){
   Int lo=max(z.hl,Int(j)*Q),hi=min(z.hh,Int(j+1)*Q);
   if(lo>=hi)continue;
   if(!has({z.row,z.xl,z.xh,z.yl,z.yh,z.kl,z.kh,int(lo/(Q/16)),int(ceil_q(hi,Q/16))}))return false;
 }
 return true;
}
int main(int argc,char**argv) try{
 check(argc==9,"chart rows S epochs deadfile clipSplits fixed seconds");
 S=stoi(argv[3]);G=8;R=8;depth=7;min_digits=1;load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int epochs=stoi(argv[4]);clip_splits=stoi(argv[6]);int sec=stoi(argv[8]);
 ifstream fin(argv[5]);check(bool(fin),"dead file");string ln;
 while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);int i,x,y,r,a;f>>i>>x>>y>>r>>a;check(erase_atom(i,x,y,r,a),"dead");}
 ifstream in(argv[7]);check(bool(in),"fixed file"); Key k;
 while(in>>k[0]){for(int i=1;i<9;i++)check(bool(in>>k[i]),"truncated");int L;check(bool(in>>L),"layer");pool.insert(k);}
 int a,b;cin>>a>>b;Key root{55991,S/8,S/4,S/8,S/4,-5,0,a,b};
 check(pool.count(root),"missing root");
 capture=true;auto start=chrono::steady_clock::now();
 for(int ep=1;ep<=epochs;ep++){
    byrow.clear();for(const auto& z:pool)byrow[z[0]].push_back(z);
    int count=0,removed=0;bool expired=false;
    for(auto it=pool.begin();it!=pool.end();){
      if(count%64==0&&chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count()>=sec){expired=true;break;}
      auto z=*it;auto [id,xl,xh,yl,yh,kl,kh,hl,hh]=z;int g=id/W;
      Query q{g/2/N,g/2%N,g%2,{{xl,xh},{yl,yh},{kl,kh}},0,0,{{hl*(Q/16),hh*(Q/16)}}};
      count++;if(!q.proof(0)){it=pool.erase(it);removed++;}else ++it;
    }
    cout<<"epoch "<<ep<<" inspected "<<count<<" removed "<<removed<<" remaining "<<pool.size()<<" root "<<pool.count(root)<<" lookups "<<hcalls<<" dominance "<<dhits<<endl;
    if(expired||!pool.count(root))return 2;
    if(!removed){ofstream f("cyclic.tsv");for(const auto& z:pool){for(int v:z)f<<v<<" ";f<<"\n";}cout<<"candidate closed graph; independent replay required\n";return 0;}
 }
 return 2;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
