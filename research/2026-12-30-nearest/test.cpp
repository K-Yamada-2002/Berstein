// Optional accelerator. Integer power iteration proposes polynomials.
// Confirm strict upper bounds in normalized coordinates by signed integer sums.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error "Keep the range and input checks active."
#endif

using I=std::int64_t;
using W=__int128_t;
constexpr I S=I(1)<<51;
constexpr int K=11;
using Ray=std::array<I,K>;
using Trial=std::array<W,K>;

struct Digit {
    std::array<Ray,K> a;
    Ray error;
    void read(){
        for(int i=0;i<K;i++){
            for(int j=0;j<K;j++){
                I x; std::cin>>x;
                assert(std::cin && -S<=x && x<=S);
                a[i][j]=x;
            }
            std::cin>>error[i];
            assert(std::cin && 0<=error[i] && error[i]<=S);
        }
    }
};
struct Arc {int i,j,d;};

W mag(W x){return x<0?-x:x;}

bool check(int n,const std::vector<Arc>& edges,const std::array<Digit,5>& mats) {
    std::vector<Trial> a(n),b(n);
    for(auto& row:a)row[0]=S;
    for(int step=0;step<36;step++){
        std::fill(b.begin(),b.end(),Trial{});
        for(auto [i,j,d]:edges){
            auto& z=b[j];
            for(int k=0;k<K;k++){
                I x=I(a[i][k]);
                for(int l=0;l<K;l++)z[l]+=W(x)*mats[d].a[k][l];
            }
        }
        for(auto& row:b)for(auto& x:row){
            x/=S;
            if(x<=-512*S || x>=512*S)return false;
        }
        a.swap(b);
    }
    std::vector<int> degree(n);
    for(auto e:edges)degree[e.j]++;
    const int fan=*std::max_element(degree.begin(),degree.end());
    const W cap=(W(1)<<126)/(W(S)*(1+K*(K+1)*fan));
    std::vector<Ray> r(n);
    std::vector<std::array<W,K>> v(n);
    std::vector<W> error(n);
    for(int i=0;i<n;i++){
        for(int k=0;k<K;k++){
            I x=I(a[i][k]);
            if(mag(x)>=cap)return false;
            r[i][k]=x;
            v[i][k]=W(x)*S;
        }
        W t=r[i][0];
        for(int k=1;k<K;k++)t-=mag(r[i][k]);
        if(t<=0)return false;
    }
    for(auto [i,j,d]:edges){
        for(int k=0;k<K;k++){
            I x=r[i][k];
            error[j]+=mag(x)*mats[d].error[k];
            for(int l=0;l<K;l++)v[j][l]-=W(x)*mats[d].a[k][l];
        }
    }
    for(int i=0;i<n;i++){
        W t=v[i][0]-error[i];
        for(int k=1;k<K;k++)t-=mag(v[i][k]);
        if(t<=0)return false;
    }
    return true;
}
int main(){
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::array<Digit,5> mats;
    for(auto& m:mats)m.read();
    int n=-1;
    while(std::cin>>n && n){
        assert(0<n&&n<=1000);
        std::vector<Arc> edges;
        for(int i=0;i<n;i++)for(int d=0;d<5;d++){
            int j;std::cin>>j;
            assert(std::cin && j>=-1 && j<n);
            if(j>=0)edges.push_back({i,j,d});
        }
        std::cout<<check(n,edges,mats)<<std::endl;
    }
    assert(n==0 && std::cin);
}
