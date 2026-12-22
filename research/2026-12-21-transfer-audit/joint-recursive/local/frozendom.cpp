#define WIDTH_AS_LIBRARY
#include "recur.hpp"
#include <set>
#include <array>
using Key=array<int,10>;
set<Key> frozen_set;
unordered_map<int,vector<Key>> byrow;
bool has(Key z){
 if(frozen_set.count(z))return true;
 for(const Key& k:byrow[z[0]])if(k[9]>=z[9]){
    bool ok=true;for(int i=1;i<=7;i+=2)if(k[i]>z[i]||k[i+1]<z[i+1]){ok=false;break;}
    if(ok)return true;
 }
 return false;
}
int remaining=0;
bool subproof(const vector<Capture>& children){
 if(remaining==0)return true;
 for(auto z:children)for(int j=z.lo;j<z.hi;j++){
   Int lo=max(z.hl,Int(j)*Q),hi=min(z.hh,Int(j+1)*Q);
   if(lo>=hi)continue;
   if(!has({z.row,z.xl,z.xh,z.yl,z.yh,z.kl,z.kh,int(lo/(Q/16)),int(ceil_q(hi,Q/16)),remaining}))return false;
 }
 return true;
}
int main(int argc,char**argv) try{
 check(argc==8,"chart rows S layers deadfile clipSplits frozen_set");
 S=stoi(argv[3]);G=8;R=8;depth=7;min_digits=1;load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int layers=stoi(argv[4]);clip_splits=stoi(argv[6]);
 ifstream fin(argv[5]);check(bool(fin),"dead file");string ln;
 while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);int i,x,y,r,a;f>>i>>x>>y>>r>>a;check(erase_atom(i,x,y,r,a),"dead");}
 ifstream in(argv[7]);check(bool(in),"frozen_set file");
 Key k;while(in>>k[0]){for(int i=1;i<10;i++)check(bool(in>>k[i]),"truncated key");
    auto [id,xl,xh,yl,yh,kl,kh,hl,hh,L]=k;
    check(0<=id&&id<int(table.size())&&0<=xl&&xl<xh&&xh<=S&&0<=yl&&yl<yh&&yh<=S&&-W*T<=kl&&kl<kh&&kh<=0&&0<=hl&&hl<hh&&hh<=D*16&&1<=L&&L<=layers,"invalid key");
    check((id%W-W)*T<=kl&&kh<=(id%W-W+1)*T,"row ratio mismatch");
    check(frozen_set.insert(k).second,"duplicate key");byrow[k[0]].push_back(k);
 }
 int a,b;cin>>a>>b;
 check(frozen_set.count({55991,S/8,S/4,S/8,S/4,-5,0,a,b,layers}),"missing root");
 capture=true;
 int checked=0;
 for(int L=1;L<=layers;L++){
    int count=0;remaining=L-1;
    for(const auto& z:frozen_set)if(z[9]==L){
       auto [id,xl,xh,yl,yh,kl,kh,hl,hh,_]=z;int g=id/W;
       Query q{g/2/N,g/2%N,g%2,{{xl,xh},{yl,yh},{kl,kh}},0,0,{{hl*(Q/16),hh*(Q/16)}}};
       check(q.proof(0),"uncovered frozen_set row");count++;
    }
    checked+=count;cout<<"remaining "<<L<<" verified "<<count<<"\n";
 }
 cout<<"finite table accepted "<<checked<<" keys; no infinite closure\n";
 return 0;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
