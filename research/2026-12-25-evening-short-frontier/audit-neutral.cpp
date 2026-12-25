// Independent exact bitset audit: imported captures are disjoint and
// fill only already-demanded, unproved atoms; all donor atoms were
// previously demanded. This checks combinatorics, not geometry.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using M=array<uint64_t,4>;
void check(bool b,const char*s){if(!b)throw runtime_error(s);}
M mask(int a,int b){M x{};for(int k=a;k<b;k++)x[k/64]|=1ull<<(k%64);return x;}
bool subset(const M&a,const M&b){for(int i=0;i<4;i++)if(a[i]&~b[i])return false;return true;}
bool disjoint(const M&a,const M&b){for(int i=0;i<4;i++)if(a[i]&b[i])return false;return true;}
void add(M&a,const M&b){for(int i=0;i<4;i++)a[i]|=b[i];}
long long count(const M&a){long long n=0;for(auto x:a)n+=__builtin_popcountll(x);return n;}
int main(int argc,char**argv)try{
 check(argc==3,"seed pool");array<int,6>head{};vector<M>wanted,proved,newtarget;
 long long gain=0,donor_atoms=0,baseline_proven=0,baseline_wanted=0;int blocks=0;
 for(int s=1;s<3;s++){
   ifstream f(argv[s],ios::binary);auto get=[&](){uint32_t x;f.read((char*)&x,4);check(bool(f),"record");return int(x);};
   array<int,6>h;for(auto &x:h)x=get();
   if(s==1){head=h;check(h[0]==0x48475a31&&h[3]<=256,"head");int R=2*h[1]*h[1]*h[2];wanted.resize(R);proved.resize(R);newtarget.resize(R);}else check(h==head,"binding");
   int n=get();if(s==2)blocks=n;
   for(int k=0;k<n;k++){
    int r=get(),nt=get(),nd=get();check(r>=0&&r<int(wanted.size())&&nt>0&&nd>=0,"header");
    for(int j=0;j<nt;j++){
     int a=get(),b=get();check(0<=a&&a<b&&b<=h[3],"target");M x=mask(a,b);
     if(s==1){check(disjoint(proved[r],x),"seed target overlap");add(proved[r],x);add(wanted[r],x);}
     else{check(subset(x,wanted[r])&&disjoint(x,proved[r])&&disjoint(x,newtarget[r]),"target not pending");add(newtarget[r],x);gain+=b-a;}
    }
    for(int j=0;j<nd;j++){
     int i=get(),a=get(),b=get();check(0<=i&&i<int(wanted.size())&&0<=a&&a<b&&b<=h[3],"donor");
     M x=mask(a,b);if(s==1)add(wanted[i],x);else {check(subset(x,wanted[i]),"new donor demand");donor_atoms+=b-a;}
    }
   }
   check(f.peek()==EOF,"trailing");
 }
 for(size_t i=0;i<wanted.size();i++){baseline_proven+=count(proved[i]);baseline_wanted+=count(wanted[i]);}
 cout<<"{\"blocks\":"<<blocks<<",\"gain\":"<<gain<<",\"donor_atoms\":"<<donor_atoms<<",\"new_demands\":0,\"baseline_wanted\":"<<baseline_wanted<<",\"baseline_proven\":"<<baseline_proven<<",\"missing_before\":"<<baseline_wanted-baseline_proven<<",\"missing_after\":"<<baseline_wanted-baseline_proven-gain<<"}"<<endl;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
