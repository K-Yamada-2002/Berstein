#define main verifier_entry
#include "audit-rational.cpp"
#undef main
#include <random>
Z g(V a){U h=a>>64; Z x=h;x<<=64;x+=U(a);return x;}
Z z(Wide x){Z a=0;for(int i=3;i>=0;--i){a<<=64;a+=x.u[i];}return a;}
int main(){
 std::mt19937_64 r(20261210);
 for(unsigned i=0;i<100000;++i){
  V a=(V(r())<<64)|r(),b=(V(r())<<64)|r();
  if(z(product(a,b))!=g(a)*g(b))return 1;
  // Keep ample capacity to test summed/scaled products. V-shifts avoid overflowing their operands.
  a>>=33;b>>=33;V c=(V(r())<<12)|r(),d=(V(r())<<12)|r();U n=r();
  if(z(scale(sum(product(a,b),product(c,d)),n))!=(g(a)*g(b)+g(c)*g(d))*n)return 2;
 }
 std::cout<<"100000 wide products and 100000 scaled sums matched GMP\n";
}
