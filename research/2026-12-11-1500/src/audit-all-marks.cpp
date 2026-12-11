// No alphabet, automaton, or guard code is shared with the sampler.
// Replay strict bin membership and the unique maximum of each 2-padded word.
#include <algorithm>
#include <gmpxx.h>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using I=mpz_class;
const I D("1000000000000000000000000000000");
const I Z=D*D;
struct B {I l,h;};
B lift(B x,int n){return {Z/(n*D+x.h),(Z+n*D+x.l-1)/(n*D+x.l)};}
I dec(std::string s){
  I a=0,p=1; bool pt=false;
  for(char c:s){if(c=='.'){assert(!pt);pt=true;continue;}
    assert(c>='0'&&c<='9');a=10*a+c-'0';if(pt)p*=10;
  }
  assert(D%p==0);return a*(D/p);
}
int main(int n,char** v){
  assert(n==4);
  std::ifstream f(v[1]);assert(bool(f));I a=dec(v[2]),b=dec(v[3]);int K;f>>K;
  assert(a<b&&K>0);
  I l=1*D,h=2*D;
  while(h-l>1){I m=(h+l)/2;if(m*m<=2*Z)l=m;else h=m;}
  assert(l*l<2*Z&&h*h>2*Z);
  const B pad{l-D,h-D};
  int idx,last=-1;std::string left,right;std::uint64_t rows=0,other=0;
  while(f>>idx>>left>>right){
    assert(idx>last&&idx<K);last=idx;
    std::string W=left;std::reverse(W.begin(),W.end());size_t center=W.size();W+="3"+right;
    std::vector<B> before(W.size()),after(W.size());
    auto t=pad;
    for(size_t i=0;i<W.size();i++){
      assert(W[i]>='1'&&W[i]<='3');
      before[i]=t;t=lift(t,W[i]-'0');
    }
    t=pad;
    for(size_t i=W.size();i-->0;){after[i]=t;t=lift(t,W[i]-'0');}
    I lo=3*D+before[center].l+after[center].l,hi=3*D+before[center].h+after[center].h;
    assert(5*lo>18*D); // every site with digit 1 or 2 is below the marked value
    assert(K*(lo-a)>I(idx)*(b-a)&&K*(hi-a)<I(idx+1)*(b-a));
    for(size_t i=0;i<W.size();i++) if(i!=center&&W[i]=='3'){
      assert(3*D+before[i].h+after[i].h<lo);
      other++;
    }
    rows++;
  }
  assert(f.eof());
  std::cout<<"{\"passed\":true,\"rows\":"<<rows<<",\"other_marked_positions\":"<<other<<",\"bins\":"<<K<<"}\n";
}
