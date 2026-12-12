// Floating-point search only. The emitted digit strings must pass check.cpp.
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
struct State {
    double a=1,b=0,c=0,d=1;
    uint64_t word=0;
    double low=0, high=1, at=0;
    double f(double t)const { return (a*t+b)/(c*t+d); }
    State add(int digit)const {
        State s{b,a+digit*b,d,c+digit*d,(word<<2)|uint64_t(digit)};
        double x=s.f(.2637), y=s.f(.7914);
        s.low=min(x,y); s.high=max(x,y);
        s.at=s.f(sqrt(2.)-1);
        return s;
    }
};
uint64_t digits(string s) {
    uint64_t x=0;
    for (auto d:s) x=(x<<2)|(d-'0');
    return x;
}
const auto b3=digits("131"), b5=digits("32313"), c5=digits("31323");
int example,visits,peak;
double target,slope,offset,tolerance;
uint64_t xword,yword;
double value(double x,double y) {
    return (x+y-offset)/((1+slope*x)*(1+slope*(offset-y)));
}
bool find_pair(const State& a,const State& b) {
    if (++visits>18000) return false;
    if (value(a.low,b.low)>target+tolerance || value(a.high,b.high)<target-tolerance) return false;
    if (abs(value(a.at,b.at)-target)<tolerance) {
        xword=a.word;yword=b.word;
        return true;
    }
    bool on_left=a.high-a.low>b.high-b.low;
    const auto& z=on_left ? a:b;
    if (z.word>>60) return false;
    State child[3]; double order[3]; int n=0;
    for (int d=1;d<=3;d++) {
        auto u=z.add(d);
        if ((u.word&63)==b3) continue;
        if (example==0 && ((u.word&1023)==b5 || (u.word&1023)==c5)) continue;
        double err=abs((on_left?value(u.at,b.at):value(a.at,u.at))-target);
        int j=n++;
        while (j && order[j-1]>err) {
            child[j]=child[j-1];order[j]=order[j-1];j--;
        }
        child[j]=u;order[j]=err;
    }
    for (int i=0;i<n;i++) {
        if (on_left ? find_pair(child[i],b) : find_pair(a,child[i])) return true;
        if (visits>18000) break;
    }
    return false;
}
int main(int argc,char**argv) {
    if(argc!=5) return 1;
    example=atoi(argv[1]);
    slope=atof(argv[2]);
    double step=atof(argv[3]), precision=atof(argv[4]);
    offset=example==0?1.2:example==1?1.25:9./7;
    auto a=State{}.add(1).add(1),b=State{}.add(1).add(example==2?2:1);
    int total=0,miss=0;
    for(int sign:{1,-1}) {
        for(double d=0.99998e-6;d<.0010002;d*=1+step) {
            target=sign*d;
            tolerance=precision*d;
            visits=0;
            if(!find_pair(a,b)){
                if(++miss<4) cerr << "miss " << target << " visits " << visits << endl;
                if(miss>=20)return 1;
            } else {
                cout.write(reinterpret_cast<const char*>(&xword),8);
                cout.write(reinterpret_cast<const char*>(&yword),8);
                total++;
            }
            peak=max(peak,visits);
        }
    }
    cerr << "pairs " << total << " misses " << miss << " peak " << peak << '\n';
    return miss!=0;
}
