#define main old_main
#include "compressed-opt.cpp"
#undef main
int main(){
 mt19937 rng(20261227);int ntest=0;
 for(int it=0;it<5000;it++){
  string x,y;int nx=1+rng()%20,ny=1+rng()%20;
  for(int i=0;i<nx;i++)x+='1'+rng()%3;
  for(int i=0;i<ny;i++)y+='1'+rng()%3;
  F t(Z(4000000+rng()%400000),1000000);
  if(F(3)+lo(x)+lo(y)<=t)continue;
  auto [w,z]=strike(x,y,t);int len=w.size();F cap;
  for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++){F h=F(3)+lo(x.substr(0,i))+lo(y.substr(0,j));if(t<h){if(i+j+1<len)throw runtime_error("not shortest");if(i+j+1==len&&cap<h)cap=h;}}
  if(!(z<=cap&&cap<=z))throw runtime_error("not maximal cap");
  if(!(t<seed_bound(w)))throw runtime_error("unsafe strike");
  ntest++;
 }
 cout<<ntest<<" exhaustive shortest/tie checks passed\n";
}
