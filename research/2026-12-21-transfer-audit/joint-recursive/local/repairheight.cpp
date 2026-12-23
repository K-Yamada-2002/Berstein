#define WIDTH_AS_LIBRARY
#include "height.hpp"
#include <chrono>
#include <deque>
#include <map>
#include <tuple>
using Key=array<int,10>; // row, xlo,xhi,ylo,yhi, ratio, height lo atom, layer
int main(int argc,char**argv) try{
 check(argc==9,"chart rows S layers cap seconds deadfile");
 S=stoi(argv[3]);G=8;R=8;depth=7;min_digits=1;load(argv[1],argv[2]);
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 const int layers=stoi(argv[4]),cap=stoi(argv[5]),seconds=stoi(argv[6]);
 ifstream fin(argv[7]);check(bool(fin),"dead file");string ln;
 while(getline(fin,ln)){replace(ln.begin(),ln.end(),':',' ');istringstream f(ln);int i,x,y,r,a;f>>i>>x>>y>>r>>a;check(erase_atom(i,x,y,r,a),"dead");}
 int a,b;cin>>a>>b;check(0<=a&&a<b&&b<=D,"height");
 const int epochs=stoi(argv[8]); auto global=chrono::steady_clock::now();
 for(int ep=1;ep<=epochs;ep++){
 bool live=true;for(int h=a;h<b;h++){const Row& r=available(55991,1,1,7);live=live&&any_of(r.begin(),r.end(),[&](Band z){return z.a<=h&&h<z.b;});}
 if(!live){cout<<"root removed\n";return 2;}
 map<Key,Key> pred;
 deque<Key> todo;
 auto push=[&](Key k,Key p){if(pred.emplace(k,p).second)todo.push_back(k);};
 for(int h=a;h<b;h++)push({55991,S/8,S/4,S/8,S/4,-5,0,h*16,(h+1)*16,0},{-1});
 auto begin=global;
 int cn=0;capture=true;array<int,20> done{},bad{};Key firstbad{-1},firstpath{};
 while(!todo.empty()&&cn<cap&&chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-begin).count()<seconds){
   Key p=todo.front();todo.pop_front();auto [id,xl,xh,yl,yh,kl,kh,hl,hh,L]=p;
   if(L==layers)continue;
   int g=id/W,k=id%W-W;
   Query q{g/2/N,g/2%N,g%2,{{xl,xh},{yl,yh},{kl,kh}},0,0,{{hl*(Q/16),hh*(Q/16)}}};
   used_rows.clear();cn++;done[L]++;
   if(!q.proof(0)){
     bad[L]++; int x=xl/(S/G),y=yl/(S/G),r=((kl+W*T)%T)/(T/R),h=hl/16; check(xh<=(x+1)*S/G&&yh<=(y+1)*S/G&&hh<=(h+1)*16,"coarse bounds");erase_atom(id,x,y,r,h);if(firstbad[0]<0){firstbad=p;for(Key z=p;z[0]>=0;z=pred.at(z)){cerr<<"FAILPATH ";for(int v:z)cerr<<v<<" ";cerr<<"\n";}}
     continue;
   }
   for(auto z:used_rows)for(int j=z.lo;j<z.hi;j++){
     Int lo=max(z.hl,Int(j)*Q),hi=min(z.hh,Int(j+1)*Q);
     if(lo>=hi)continue;
     push({z.row,z.xl,z.xh,z.yl,z.yh,z.kl,z.kh,int(lo/(Q/16)),int(ceil_q(hi,Q/16)),L+1},p);
   }
 }
 cout<<"epoch "<<ep<<" checked "<<cn<<" reached "<<pred.size()<<" pending "<<todo.size()<<" boxes "<<calls<<" tested "<<tested<<" donors "<<offered<<"\n";
 for(int i=0;i<layers;i++)cout<<"depth "<<i<<" checked "<<done[i]<<" rejected "<<bad[i]<<"\n";
 if(firstbad[0]<0&&todo.empty()&&cn>0){ofstream out("height-pass.tsv"); for(auto [z,_]:pred){for(int v:z)out<<v<<" ";out<<"\n";} cout<<"finite pass\n";return 0;}
 if(!todo.empty()||chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-global).count()>=seconds)break;
 }
 return 2;
}catch(const exception&e){cerr<<e.what()<<"\n";return 1;}
