#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
int main() {
    constexpr int N=281;
    std::mt19937_64 rng(20261207);
    long checks=0;
    for(int sample=0;sample<64;++sample) {
        std::array<int,N+1> count{};
        std::array<std::uint64_t,(N+63)/64> bits{};
        for(int i=0;i<N;++i) {
            bool missing=sample==0?false:sample==1?true:(rng()%((sample%13)+2)==0);
            count[i+1]=count[i]+missing;
            if(missing) bits[i/64]|=std::uint64_t(1)<<(i%64);
        }
        auto packed=[&](int first,int last) {
            const int f=first/64,l=last/64;
            const std::uint64_t keepLeft=~std::uint64_t(0)<<(first%64);
            const std::uint64_t keepRight=~std::uint64_t(0)>>(63-(last%64));
            if(f==l) return (bits[f] & keepLeft & keepRight)==0;
            if((bits[f] & keepLeft)!=0 || (bits[l] & keepRight)!=0) return false;
            for(int j=f+1;j<l;++j) if(bits[j]!=0) return false;
            return true;
        };
        for(int i=0;i<N;++i) for(int j=i;j<N;++j) {
            assert(packed(i,j)==(count[i]==count[j+1]));
            ++checks;
        }
    }
    std::cout << checks << " inclusive ranges across all-empty, all-full and randomized 281-bin lines matched the prefix-count test\n";
}
