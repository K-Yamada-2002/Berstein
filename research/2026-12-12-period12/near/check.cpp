// Check the generated word stream with integer enclosures, independently of
// all candidate positions, ordering heuristics and floating-point scores.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#ifdef NDEBUG
#error Assertions are part of the verification
#endif

using namespace std;
using Int = int64_t;
using Wide = __int128_t;
constexpr Int S = Int(1)<<60;
struct Range { Int lo, hi; };

Int floor_div(Wide x, Int y) {
    assert(x>=0 && y>0 && x/y<=INT64_MAX);
    return Int(x/y);
}
Int ceil_div(Wide x,Int y) {return floor_div(x+y-1,y);}

Range prepend(int digit,Range tail) {
    return {floor_div(Wide(S)*S,digit*S+tail.hi),ceil_div(Wide(S)*S,digit*S+tail.lo)};
}

Range tail2;
Range read_arm(uint64_t code,int example,bool right) {
    assert(code && !(code>>62));
    string word;
    Range t=tail2;
    while(code) {
        int d=int(code&3);
        assert(d>=1 && d<=3);
        t=prepend(d,t);
        word.push_back(char('0'+d));
        code>>=2;
    }
    reverse(word.begin(),word.end());
    assert(word.substr(0,2)==(right && example==2 ? "12" : "11"));
    assert(word.find("131")==string::npos);
    if(example==0) {
        assert(word.find("32313")==string::npos);
        assert(word.find("31323")==string::npos);
    }
    // No ban ends in 2. Binary insertions in the proof preserve legality.
    return t;
}

int main(int argc,char **argv) {
    assert(argc==5);
    int example=stoi(argv[1]);
    assert(0<=example && example<=2);
    Int bound=stoll(argv[2]);
    assert(bound==10000 || bound==100000);
    // p = -c_n/d_n is in [p0/S,p1/S].
    Int p0=stoll(argv[3]),p1=stoll(argv[4]);
    assert(0<=p0 && p0<=p1 && p1<=S/2);
    int num[]={6,5,9},den[]={5,4,7};
    Range offset={floor_div(Wide(num[example])*S,den[example]),
                  ceil_div(Wide(num[example])*S,den[example])};
    tail2={0,S};
    for(int i=0;i<40;i++) tail2=prepend(2,tail2);
    auto factor=[&](Range x) {
        assert(0<x.lo && x.lo<=x.hi && x.hi<S);
        return Range{S-ceil_div(Wide(p1)*x.hi,S),S-floor_div(Wide(p0)*x.lo,S)};
    };
    int sign=0;
    Int count[2]={},worst=0;
    Range prev{};
    uint64_t w,u;
    while(cin.read(reinterpret_cast<char*>(&w),8)) {
        cin.read(reinterpret_cast<char*>(&u),8);
        assert(cin);
        Range x=read_arm(w,example,false), y=read_arm(u,example,true);
        Range z{offset.lo-y.hi,offset.hi-y.lo};
        Range a=factor(x),b=factor(z);
        Range distance{x.lo-z.hi,x.hi-z.lo};
        if(distance.hi<0) {
            if(sign==0) {
                assert(count[0]>0 && Wide(prev.lo)*1000>S);
                sign=1;
            }
            distance={-distance.hi,-distance.lo};
        } else assert(sign==0);
        assert(distance.lo>0);
        Range cur{floor_div(Wide(floor_div(Wide(distance.lo)*S,a.hi))*S,b.hi),
                  ceil_div(Wide(ceil_div(Wide(distance.hi)*S,a.lo))*S,b.lo)};
        assert(0<cur.lo && cur.lo<=cur.hi && Wide(cur.hi)*10000<11*Wide(S));
        if(count[sign]++) {
            assert(prev.hi<cur.lo);
            assert(Wide(cur.hi-prev.lo)*bound<prev.lo);
            worst=max(worst,ceil_div(Wide(cur.hi-prev.lo)*1000000000000LL,prev.lo));
        } else assert(Wide(cur.hi)*1000000<S);
        prev=cur;
    }
    assert(cin.eof() && cin.gcount()==0 && count[1]>0 && Wide(prev.lo)*1000>S);
    cout << "{\"positive\":" << count[0] << ",\"negative\":" << count[1]
         << ",\"relative_step_upper_e12\":" << worst << "}\n";
}
