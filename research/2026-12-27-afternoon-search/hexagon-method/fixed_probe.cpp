#define WIDTH_AS_LIBRARY
#include "shape_product.cpp"
#include "run-mask.hpp"
#include <chrono>
#include <cstdlib>
int main(int argc,char**argv)try{
 check(argc==9,"chart rows G S depth deletes samples mode");
 G=stoi(argv[3]);S=stoi(argv[4]);depth=stoi(argv[5]);
 axis_mode=stoi(argv[8]);load(argv[1],argv[2]);load_shape_mask();
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 if(string(argv[6])!="-") {
  ifstream file(argv[6]);int r,a,b;while(file>>r>>a>>b){
   auto it=virtual_table.find(r);
   if(it==virtual_table.end())it=virtual_table.emplace(r,raw_virtual_rows(r)).first;
   row_subtract(it->second,a,b);
  }
  check(file.eof(),"deletions");
 }
 ifstream file(argv[7]);int r,a,h,ct=0,pass0=0,pass1=0,rescue=0,lost=0;
 auto test=[&](int r,int a,int h,bool clip) {
   if(clip)setenv("CLIPPED_CORNERS","1",1);else unsetenv("CLIPPED_CORNERS");
   int base=r/(G*G),sx=r/G%G,sy=r%G,g=base/W,k=base%W-W;
   int gx=partL(base),gy=partR(base);
   check(sx<gx&&sy<gy,"sample grid");
   Query q{g/2/N,g/2%N,g%2,{{sx*S/gx,(sx+1)*S/gx},{sy*S/gy,(sy+1)*S/gy},{k*T,(k+1)*T}},0,0,{{a*Q,h*Q}}};
   used_rows.clear();failure_need.clear();move_order=0;return q.proof(0);
 };
 while(file>>r>>a>>h){
  bool x=test(r,a,h,false),y=test(r,a,h,true);ct++;pass0+=x;pass1+=y;rescue+=!x&&y;lost+=x&&!y;
  cout<<r<<" "<<a<<" "<<h<<" "<<x<<" "<<y<<"\n";
 }
 check(file.eof(),"sample file");
 cout<<"TOTAL "<<ct<<" baseline "<<pass0<<" clip "<<pass1<<" rescued "<<rescue<<" lost "<<lost<<"\n";
 return lost!=0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
