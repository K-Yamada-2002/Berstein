// Independent greatest-rotation check of the exact-height filter.
// Uses direct continuants, not matrix conjugation between phases.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include "automaton.hpp"
using Z=std::int64_t; using W=__int128;
Z words=0, admissible=0, oneparity=0, nonbinary=0, inrange=0, singleinrange=0;
std::array<int,64> digits{};
Z Q(int start,int len){
    Z x=0,y=1;
    for(int j=0;j<len;j++){Z z=x+digits[start+j]*y;x=y;y=z;}
    return y;
}
void examine(int n){
    ++words;
    bool has3=false;
    for(int j=0;j<n;j++)if(digits[j]==3)has3=true;
    if(!has3)return;
    ++nonbinary;
    for(int j=0;j<n;j++)digits[n+j]=digits[j];
    // Lexicographically greatest primitive rotation, checked independently
    // for every actual representative.
    for(int j=1;j<n;j++){
        int k=0;while(k<n&&digits[k]==digits[j+k])++k;
        if(k==n||digits[k]<digits[j+k])throw std::runtime_error("not greatest primitive");
    }
    Z trace=Q(0,n)+(n==1?0:Q(1,n-2));
    Z den[2]={INT64_MAX,INT64_MAX};
    for(int j=0;j<n;j++)den[j%2]=std::min(den[j%2],Q(j+1,n-1));
    Z m=std::min(den[0],den[1]);
    W disc=W(trace)*trace+(n%2?4:-4);
    if(disc*1000000000000LL>W(4216371)*4216371*m*m)return;
    ++admissible;
    if(n%2==0&&den[0]!=den[1])++oneparity;
    if(disc*100>=W(1681)*m*m){++inrange;if(n%2==0&&den[0]!=den[1])++singleinrange;}
}
void dfs(int n,int i,int p,int state){
    if(i==n){
        if(p!=n)return;
        int z=state;
        for(int j=0;j<MAXPREFIX&&z>=0;j++)z=NEXT[z][digits[j%n]-1];
        if(z>=0)examine(n);
        return;
    }
    const int x=digits[i-p];
    for(int d=x;d>=1;d--){
        int s=NEXT[state][d-1];if(s<0)continue;
        digits[i]=d;
        dfs(n,i+1,d==x?p:i+1,s);
    }
}
int main(){
    for(int n:{17,18}){
        words=admissible=oneparity=nonbinary=inrange=singleinrange=0;
        for(int d=3;d>=1;d--){
            digits[0]=d;
            int s=NEXT[0][d-1];if(s>=0)dfs(n,1,1,s);
        }
        assert(words==PRIM[n]);
        std::cout<<n<<" "<<words<<" "<<nonbinary<<" "<<admissible<<" "<<oneparity<<" "<<inrange<<" "<<singleinrange<<"\n";
    }
}
