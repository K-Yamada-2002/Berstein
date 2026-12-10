// Independent verifier: exact rational residual endpoints, no stepwise rounding.
// It does not use the finder, its chosen mark, or the old dyadic verifier.
#include <array>
#include <gmpxx.h>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint64_t;
using V=__uint128_t;
using Z=mpz_class;
struct Wide{std::array<U,4> u;};
Wide product(V a,V b){
 V p=V(U(a))*U(b),q=V(U(a))*(b>>64),r=(a>>64)*U(b),s=(a>>64)*(b>>64);
 V m=(p>>64)+U(q)+U(r),n=(q>>64)+(r>>64)+U(s)+(m>>64);
 return {{U(p),U(m),U(n),U((s>>64)+(n>>64))}};
}
Wide sum(Wide a,Wide b){
 V carry=0;
 for(int i=0;i!=4;++i){auto x=V(a.u[i])+b.u[i]+carry;a.u[i]=U(x);carry=x>>64;}
 if(carry)throw std::runtime_error("sum overflow");
 return a;
}
Wide scale(Wide a,U q){
 V carry=0;
 for(int i=0;i!=4;++i){auto x=V(a.u[i])*q+carry;a.u[i]=U(x);carry=x>>64;}
 if(carry)throw std::runtime_error("scale overflow");
 return a;
}
int cmp(Wide a,Wide b){for(int i=3;i>=0;--i)if(a.u[i]!=b.u[i])return a.u[i]<b.u[i]?-1:1;return 0;}
constexpr U S=1000000000000000ULL;
constexpr U Q=10000000000000000000ULL, P=4142135623730950488ULL;
static_assert((V(P)+Q)*(V(P)+Q)<2*V(Q)*Q);
static_assert((V(P)+Q+1)*(V(P)+Q+1)>2*V(Q)*Q);
void test(bool x,const char*m){if(!x)throw std::runtime_error(m);}
U decimal(const std::string&s){
 test(s.size()>=3&&s.size()<=17&&s[1]=='.'&&(s[0]=='4'),"decimal");
 U a=4;
 for(size_t k=2;k<17;k++){char c=k<s.size()?s[k]:'0';test(c>='0'&&c<='9',"decimal digit");a=10*a+c-'0';}
 return a;
}
template<class T> struct Box{T p=P,q=Q,r=P+1,s=Q;};
template<class T> Box<T> add(int d,const Box<T>&b){
 return {b.s,d*b.s+b.r,b.q,d*b.q+b.p};
}
int sign(V p,V q,V r,V s,U x){
 const auto A=scale(sum(product(p,s),product(r,q)),S);
 const auto B=scale(product(q,s),x);
 return cmp(A,B);
}
int sign(const Z& p,const Z& q,const Z& r,const Z& s,U x){
 Z A=(p*s+r*q)*S,B=(q*s)*x;
 return mpz_cmp(A.get_mpz_t(),B.get_mpz_t());
}
template<class T> void prove(const std::string&w,U L,U H){
 Box<T> left;
 std::array<Box<T>,73> right;
 const auto n=w.size();right[n]=Box<T>{};
 for(size_t j=n;j>0;--j)right[j-1]=add(w[j-1]-'0',right[j]);
 bool valid_lower=false;
 const U a=L-3*S,b=H-3*S;
 for(size_t j=0;j<n;++j){
  const auto d=w[j]-'0';
  if(d==3){
   const auto& z=right[j+1];
   test(sign(left.r,left.s,z.r,z.s,b)<0,"upper misses witness bin");
   if(!valid_lower)
    valid_lower=sign(left.p,left.q,z.p,z.q,a)>0;
  }
  left=add(d,left);
 }
 test(valid_lower,"lower misses witness bin");
}
int main(int argc,char**argv) try {
 test(argc==5,"usage: audit-rational witness lo hi nominal-bins");
 std::ifstream f(argv[1]);test(f.is_open(),"witness file");
 const U a=decimal(argv[2]),b=decimal(argv[3]), n=std::stoull(argv[4]);
 test(a>=4*S&&a<b&&b<=44*S/10&&0<n&&n<=100000,"range");
 const U step=(b-a+n-1)/n,m=(b-a+step-1)/step;
 std::vector<unsigned char> used(m); U cnt=0;
 for(std::string k,w;f>>k;){
  test(bool(f>>w)&&!k.empty()&&k.find_first_not_of("0123456789")==k.npos,"line");
  U i=std::stoull(k); test(i<m&&!used[i],"index");
  test(!w.empty()&&w.size()<=71&&w.find_first_not_of("123")==w.npos,"digits");
  U l=a+i*step,h=std::min(b,l+step);
  // Every q is at most (Q+1)*4^length. Products of the two
  // denominators involve disjoint arms of total length at most n-1.
  if(w.size()<=31)prove<V>(w,l,h);
  else prove<Z>(w,l,h);
  used[i]=1;++cnt;
 }
 test(f.eof()&&cnt==m,"missing bin");
 std::cout<<"exact-rational filled "<<cnt<<" bins with step "<<step<<"/"<<S<<"\n";
 return 0;
} catch(const std::exception&e) {std::cerr<<e.what()<<"\n";return 1;}
