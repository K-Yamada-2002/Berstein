#define WIDTH_AS_LIBRARY
#include "height.hpp"
#include <chrono>
#include <deque>
#include <map>
#include <tuple>
using Key=array<int,10>; // row, xlo,xhi,ylo,yhi, ratio, height lo atom, layer
int main(int argc,char**argv) try{
 check(argc==8,"chart rows S layers cap seconds deadfile");
 S=stoi(argv[3]);G=8;R=8;depth=7;min_digits=1;load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 const int layers=stoi(argv[4]),cap=stoi(argv[5]),seconds=stoi(argv[6]);
 ifstream fin(argv[7]);check(bool(fin),"dead file");string ln;
 while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);int i,x,y,r,a;f>>i>>x>>y>>r>>a;check(erase_atom(i,x,y,r,a),"dead");}
 int a,b;cin>>a>>b;check(0<=a&&a<b&&b<=D,"height");
 map<Key,Key> pred;
 deque<Key> todo;
 auto push=[&](Key k,Key p){if(pred.emplace(k,p).second)todo.push_back(k);};
 for(int h=a;h<b;h++)push({55991,S/8,S/4,S/8,S/4,-5,0,h*16,(h+1)*16,0},{-1});
 auto begin=chrono::steady_clock::now();
 int cn=0;capture=true;array<int,20> done{},bad{};Key firstbad{-1},firstpath{};
 while(!todo.empty()&&cn<cap&&chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-begin).count()<seconds){
   Key p=todo.front();todo.pop_front();auto [id,xl,xh,yl,yh,kl,kh,hl,hh,L]=p;
   if(L==layers)continue;
   int g=id/W,k=id%W-W;
   Query q{g/2/N,g/2%N,g%2,{{xl,xh},{yl,yh},{kl,kh}},0,0,{{hl*(Q/16),hh*(Q/16)}}};
   used_rows.clear();cn++;done[L]++;
   if(!q.proof(0)){
     bad[L]++;if(firstbad[0]<0){firstbad=p;for(Key z=p;z[0]>=0;z=pred.at(z)){cerr<<"FAILPATH ";for(int v:z)cerr<<v<<" ";cerr<<"\n";}}
     continue;
   }
   for(auto z:used_rows)for(int j=z.lo;j<z.hi;j++){
     Int lo=max(z.hl,Int(j)*Q),hi=min(z.hh,Int(j+1)*Q);
     if(lo>=hi)continue;
     push({z.row,z.xl,z.xh,z.yl,z.yh,z.kl,z.kh,int(lo/(Q/16)),int(ceil_q(hi,Q/16)),L+1},p);
   }
 }
 cout<<"checked "<<cn<<" reached "<<pred.size()<<" pending "<<todo.size()<<" boxes "<<calls<<" tested "<<tested<<" donors "<<offered<<"\n";
 for(int i=0;i<layers;i++)cout<<"depth "<<i<<" checked "<<done[i]<<" rejected "<<bad[i]<<"\n";
 return 0;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
