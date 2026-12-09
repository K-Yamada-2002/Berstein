// Second point-net audit: dyadic continued fractions with an independently derived residual.
#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using I=std::uint64_t;
using W=__uint128_t;
constexpr I D=1ULL<<60, U=1000000000000000ULL;
constexpr W DD=W(D)*D;
void require(bool b){if(!b)throw std::runtime_error("invalid point-net witness or mesh");}
struct Bounds{I lo,hi;};
Bounds push(int digit,Bounds t){
  const W a=digit*W(D)+t.hi,b=digit*W(D)+t.lo;
  return {I(DD/a),I((DD+b-1)/b)};
}
Bounds residual(){
  // Consecutive convergents of [0;2,2,...] bracket its infinite value.
  I pa=0,qa=1,pb=1,qb=2;
  for(int n=1;n<35;++n){
    I p=2*pb+pa,q=2*qb+qa;pa=pb;qa=qb;pb=p;qb=q;
  }
  if(W(pa)*qb>W(pb)*qa){std::swap(pa,pb);std::swap(qa,qb);}
  return {I((W(D)*pa)/qa),I((W(D)*pb+qb-1)/qb)};
}
Bounds marked_peak(const std::string& w,Bounds outside){
  constexpr unsigned MAX=72;
  const unsigned n=w.size();
  require(n>0&&n<=MAX);
  std::array<int,MAX> digits{};
  for(unsigned i=0;i<n;++i){digits[i]=w[i]-'0';require(digits[i]>=1&&digits[i]<=3);}
  std::array<Bounds,MAX+1> upper;
  upper[n]=outside;
  for(unsigned i=n;i>0;--i)upper[i-1]=push(digits[i-1],upper[i]);
  I lo=18*W(D)/5,hi=(18*W(D)+4)/5;
  auto x=outside;
  for(unsigned i=0;i<n;++i){
    if(digits[i]==3){
      lo=std::max(lo,3*D+x.lo+upper[i+1].lo);
      hi=std::max(hi,3*D+x.hi+upper[i+1].hi);
    }
    x=push(digits[i],x);
  }
  require(lo>18*W(D)/5);
  return {lo,hi};
}
I decimal(const std::string& s){
  require(s.size()>=3&&s.size()<=17&&s[1]=='.');
  I t=s[0]-'0';
  for(unsigned j=0;j<15;++j){
    char c=j+2<s.size()?s[j+2]:'0';
    require(c>='0'&&c<='9');t=10*t+(c-'0');
  }
  return t;
}
int main(int argc,char**argv){
  require(argc==5);
  std::ifstream f(argv[1]);
  require(f.is_open());
  I a=decimal(argv[2]),b=decimal(argv[3]),n=std::stoull(argv[4]);
  require(n>0&&n<=100000&&a>18*U/5&&b<22*U/5&&a<b);
  I step=(b-a+n-1)/n,bins=(b-a+step-1)/step;
  std::vector<unsigned char> occupied(bins);
  I count=0;
  const auto c=residual();
  std::string key,w;
  while(f>>key){
    require(bool(f>>w)&&!key.empty()&&key.find_first_not_of("0123456789")==std::string::npos);
    I j=std::stoull(key);
    require(j<bins&&!occupied[j]);
    auto h=marked_peak(w,c);
    I left=a+step*j,right=std::min(b,left+step);
    require(W(h.lo)*U>W(D)*left&&W(h.hi)*U<W(D)*right);
    occupied[j]=1;count++;
  }
  require(f.eof()&&count==bins);
  std::cout<<"independent-dyadic filled "<<count<<" bins with step "<<step<<"/"<<U<<"\n";
}
