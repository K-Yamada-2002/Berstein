// Exploratory transfer D208 to D104. Old target intervals are rounded
// inward, donor intervals outward; all enlarged donor cells must be
// present in the coarse candidate mask. Full exact replay is mandatory.
#include <bits/stdc++.h>
using namespace std;using U=uint32_t;using LL=uint64_t;
void check(bool a,const char*m){if(!a)throw runtime_error(m);}
struct Bits{array<LL,2>b{};bool contains(U a,U h)const{for(U i=a;i<h;i++)if(!((b[i/64]>>(i%64))&1))return false;return true;}void add(U a,U h){for(U i=a;i<h;i++)b[i/64]|=1ULL<<(i%64);}};
struct Dep{U r,a,b;};
int main(int argc,char**av)try{
 check(argc==4,"old checkpoint coarse candidate output");
 ifstream in(av[1],ios::binary);auto get=[&](){U u;in.read((char*)&u,4);check(bool(in),"read");return u;};
 U magic=get(),N=get(),W=get(),D=get(),S=get(),depth=get(),number=get();check(magic==0x48475a31&&D==208&&S==16&&depth==8,"header");
 U nr=2*N*N*W;
 vector<Bits>mask(nr);ifstream f(av[2]);string l;
 for(U i=0;i<nr;i++){check(bool(getline(f,l)),"mask rows");istringstream p(l);U a,b;while(p>>a){p>>b;check(p&&a<b&&b<=104,"mask run");mask[i].add(a,b);}check(p.eof(),"mask format");}check(f.peek()==EOF,"trailing mask");
 ofstream out(av[3],ios::binary);auto put=[&](U x){out.write((char*)&x,4);};for(U x:{magic,N,W,104u,S,depth,0u})put(x);
 U kept=0,no_target=0,bad=0;LL atoms=0,donor=0;
 for(U k=0;k<number;k++){
  U r=get(),nt=get(),nd=get();check(r<nr&&nt>0,"block");
  vector<pair<U,U>> target;bool ok=true;
  for(U t=0;t<nt;t++){U a=get(),b=get();check(a<b&&b<=208,"target");a=(a+1)/2;b=b/2;if(a<b){if(!mask[r].contains(a,b))ok=false;target.emplace_back(a,b);}}
  vector<Dep>deps;for(U t=0;t<nd;t++){U i=get(),a=get(),b=get();check(i<nr&&a<b&&b<=208,"donor");a/=2;b=(b+1)/2;if(!mask[i].contains(a,b))ok=false;
   if(!deps.empty()&&deps.back().r==i&&a<=deps.back().b)deps.back().b=max(deps.back().b,b);
   else deps.push_back({i,a,b});
  }
  if(target.empty()){no_target++;continue;}if(!ok){bad++;continue;}
  put(r);put(target.size());put(deps.size());for(auto[a,b]:target){put(a);put(b);atoms+=b-a;}
  for(auto d:deps){put(d.r);put(d.a);put(d.b);donor+=d.b-d.a;}kept++;
 }
 check(in.peek()==EOF,"trailing");out.seekp(24);put(kept);out.close();check(bool(out),"output");
 cout<<"coarsened blocks "<<kept<<"/"<<number<<" no_target "<<no_target<<" bad_donor_or_target "<<bad<<" target_atoms "<<atoms<<" donor_atoms "<<donor<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
