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
  auto P=strikes(x,y,t);set<string>A,B;
  for(auto &[w,z]:P){if(!(t<seed_bound(w)))throw runtime_error("unsafe strike");A.insert(w);}
  for(int i=0;i<=nx;i++)for(int j=0;j<=ny;j++){
   F h=F(3)+lo(x.substr(0,i))+lo(y.substr(0,j));if(!(t<h))continue;
   if(i>0&&t<F(3)+lo(x.substr(0,i-1))+lo(y.substr(0,j)))continue;
   if(j>0&&t<F(3)+lo(x.substr(0,i))+lo(y.substr(0,j-1)))continue;
   string a=x.substr(0,i);reverse(a.begin(),a.end());B.insert(a+"3"+y.substr(0,j));
  }
  if(A!=B)throw runtime_error("wrong Pareto set");
  ntest++;
 }
 cout<<ntest<<" exhaustive Pareto checks passed\n";
}
