// Escape from a prescribed periodic past. The order test adapts ../2026-12-28-bands/check.cpp.
#include <algorithm>
#include "automaton.hpp"
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;
using Int = int64_t;
using Wide = __int128;
constexpr Int Q=1152921504606846976LL;
constexpr Wide B=Wide(Q)*Q;
constexpr Int stop=477555723559750800LL;
constexpr int R=40,H0=144,K=24;
struct Interval { Int l,h; };
constexpr Interval J{303218355711600754LL,913113831648622805LL};
constexpr Interval tail2{stop,stop+1};
constexpr Int low(Int x) {return Int(B/x);}
constexpr Int high(Int x){return Int((B-1)/x)+1;}
constexpr Interval image_of(Interval a,int d){return {low(Q*d+a.h),high(Q*d+a.l)};}
static_assert(Wide(Q+stop)*(Q+stop)<2*B&&2*B<Wide(Q+stop+1)*(Q+stop+1));
static_assert(J.l<=image_of(J,3).l&&image_of(J,3).h<image_of(J,2).l&&
              image_of(J,2).h<image_of(J,1).l&&image_of(J,1).h<=J.h);
struct State {
    Interval past=J, allowed=J;
    // Retain every continuation at height <= t/Q.
    bool step(int k,Int t){
        auto z=allowed;
        allowed.l=max(J.l,low(z.h)-k*Q);
        allowed.h=min({J.h,high(z.l)-k*Q,t-k*Q-past.l});
        if(allowed.l>allowed.h)return false;
        past=image_of(past,k);
        return true;
    }
};
bool possible(State u,Int t,int n){
    if(n==0)return true;
    for(int d=1;d<=3;++d){
        State v=u;
        if(v.step(d,t)&&possible(v,t,n-1))return true;
    }
    return false;
}
// The first feasible prefix in alternating order.
bool best(State u,Int t,bool minimum,string &w,int H){
    if(int(w.size())==H+24)return true;
    for(int j=1;j<=3;++j){
        int d=minimum?4-j:j;
        State v=u;
        if(!v.step(d,t))continue;
        w.push_back(char('0'+d));
        if(best(v,t,!minimum,w,H))return true;
        w.pop_back();
    }
    return false;
}
// Rule out all later improvements using only the last R periodic digits
// at the beginning of a complete period, checking the phases together.
bool cyclic(const string& p,Int t,bool minimum){
    const int n=int(p.size());
    State u;
    for(int i=-R;i<0;++i)
        if(!u.step(p[(i%n+n)%n]-'0',t))return true;
    for(char c:p){
        int d=c-'0';
        for(int j=1;j<=3;++j){
            if(minimum?j<=d:j>=d)continue;
            State v=u;
            if(v.step(j,t)&&possible(v,t,K))return false;
        }
        if(!u.step(d,t))return true;
        minimum=!minimum;
    }
    return true;
}
Int height(const string &w, Interval x, Interval y){
    vector<Int> rights(w.size());
    for(int i=int(w.size())-1;i>=0;--i){
        rights[i]=y.h;
        y=image_of(y,w[i]-'0');
    }
    Int h=2*Q+2*J.h;
    for(size_t i=0;i<w.size();++i){
        int d=w[i]-'0';
        if(d==3)h=max(h,d*Q+x.h+rights[i]);
        x=image_of(x,d);
    }
    return h;
}
bool finish(State a,Int t,int depth,int& visits);
bool adv(State &u,int d,Int t);
// The start, interior periods and exit are enclosed separately.
bool padding(const string &a,const string &p,Interval x,Int l) {
    string b;
    while(b.size()<R)b+=p;
    Interval s=J,r=J;
    for(size_t i=0;i<b.size();++i){
        s=image_of(s,b[i]-'0');
        r=image_of(r,b[b.size()-1-i]-'0');
    }
    if(height(a+b,x,r)>=l||height(p,s,r)>=l)return false;
    // Any prefix of the same period followed by 2s can serve as the ending.
    for(int i=0;i<int(p.size());++i)if(height(b+p.substr(0,i),s,tail2)<l){
        return true;
    }
    State u{s,J};
    for(char c:b)if(!adv(u,c-'0',l))return false;
    int visits=900;
    return finish(u,l,54,visits);
}
struct Band {
    Int l,t;
    bool single(State u,int k,bool minimum,int H=H0){
        auto x=u.past;
        string w(1,char('0'+k));
        if(!u.step(k,t)||!best(u,t,!minimum,w,H))return true;
        w.resize(H);
        for(int n=2;n<=H/2;n+=2){
            if(w.compare(H-2*n,n,w,H-n,n))continue;
            int i=H-2*n;
            while(i>0&&w[i-1]==w[i-1+n])--i;
            if(H-i<R+n)continue;
            string a=w.substr(0,i),p=w.substr(i,n);
            return padding(a,p,x,l)&&cyclic(p,t,minimum^(i%2));
        }
        return false;
    }
};
struct Old{
    Interval past;
    string w;
    bool apply(State &u,Int t,bool inner) const {
        u={past,J};
        for(char c:w){
            int d=c-'0';
            if(!(inner ? adv(u,d,t) : u.step(d,t)))return false;
        }
        return true;
    }
};
bool adv(State &u,int d,Int t){
    Interval z=u.allowed;
    u.allowed={max(J.l,high(z.h)-d*Q),min({J.h,low(z.l)-d*Q,t-d*Q-u.past.h})};
    if(u.allowed.l>u.allowed.h)return false;
    u.past=image_of(u.past,d);
    return true;
}
bool finish(State a,Int t,int depth,int& visits){
    if(a.allowed.l<=tail2.l&&a.allowed.h>=tail2.h)return true;
    if(depth==0||--visits<0)return false;
    for(int d:{2,3,1}){
        State v=a;
        if(adv(v,d,t)&&finish(v,t,depth-1,visits))return true;
    }
    return false;
}
constexpr Int lo=4758485207765968515LL,hi=4861144797300675992LL;
constexpr Int lower=4726978168888072602LL,upper=4971397527864724161LL;
struct Log{
    Int total=0,single=0,both=0,shortcut=0,tests=0,fine=0;
    Int calls=0,empty=0,passed=0,direct=0;
    int dep=0;
    void print(int n){
        cout<<"length "<<n<<" primitive "<<total<<" single "<<single<<" both "<<both
            <<" immediate "<<shortcut<<" tests "<<tests<<" finer "<<fine
            <<" calls "<<calls<<" no_adjacent "<<empty<<" covered "<<passed
            <<" direct "<<direct<<" max_depth "<<dep<<endl;
    }
};
Log stats;
bool simple(const vector<Old>& v,Int l){
    for(auto &x:v){
        State u;
        if(!x.apply(u,l,true))continue;
        int visits=120;
        if(finish(u,l,34,visits))return true;
    }
    return false;
}
bool split(const vector<Old>& v,Int a,Int b,int depth){
    stats.calls++;
    stats.dep=max(stats.dep,depth);
    if(simple(v,a)){
        stats.direct++;
        return true;
    }
    Band f{a,b+1};
    int count=0;
    for(auto &x:v){
        State u;
        if(!x.apply(u,b+1,false))continue;
        int k=x.w[0]-'0';
        for(int j=1;j<=3;j++){
            if(abs(k-j)!=1)continue;
            State y=u;
            if(!y.step(j,b+1)||!possible(y,b+1,12))continue;
            count++;
            if(f.single(u,j,j<k)||f.single(u,k,k<j))continue;
            if(b-a<=1||depth>=62){
                if(f.single(u,j,j<k,1440))continue;
                return false;
            }
            Int c=a+(b-a)/2;
            return split(v,a,c,depth+1)&&split(v,c,b,depth+1);
        }
    }
    if(count==0)stats.empty++;else stats.passed++;
    return true;
}
Interval suffix(const string& w){
    Interval r=J;
    for(int j=0;j<52;j+=int(w.size()))for(char c:w)r=image_of(r,c-'0');
    return r;
}

// Exact rotation formula and deterministic Lyndon enumeration with necessary
// suffix bans. Unlike the original threshold classification, we restrict to
// periodic maxima <= hi: short-past separators already cover t outside [lo,hi].
struct Product {
  Int a=1,b=0,c=0,d=1;
  void append(int k){Int x=a*k+b,y=c*k+d;b=a;d=c;a=x;c=y;}
  void rotate(int k){Int x=c*k+d,y=c,z=a*k+b-k*x,w=a-k*c;
    a=x;b=y;c=z;d=w;}
};
Int accepted=0, exactPeriod=0, singleParity=0, descentOK=0, countOnly=0;
void examine(const string& w){
    stats.total++;
    int n=int(w.size());
    for(int i=1;i<n;i++){
        int cmp=w.compare(0,n-i,w,i,n-i);
        if(cmp>0||(cmp==0&&w.compare(n-i,i,w,0,i)>=0))
            throw runtime_error("not strict Lyndon representative");
    }
    if(countOnly)return;
    if(w.find('3')==string::npos)return;
    Product P;
    for(char c:w)P.append(c-'0');
    Int tr=P.a+P.d;
    Wide disc=Wide(tr)*tr+(n%2?4:-4);
    Int q=Q;
    int parity=0;
    Product C=P;
    for(int i=0;i<n;i++){
        Int x=C.c;
        if(x<q){q=x;parity=0;}
        if(x==q)parity|=1<<(i%2);
        C.rotate(w[i]-'0');
    }
    if(C.a!=P.a||C.b!=P.b||C.c!=P.c||C.d!=P.d||q<1)
        throw runtime_error("exact rotation consistency");
    if(disc*Wide(1000000)*1000000>Wide(4216371)*4216371*q*q)return;
    exactPeriod++;
    if(n%2)parity=3;
    if(parity!=3)singleParity++;
    vector<Old> v;
    v.reserve(n);
    auto r=suffix(w);
    string rev=w; reverse(rev.begin(),rev.end());
    auto z=suffix(rev);
    Int low=0;
    for(int i=0;i<n;i++){
        if(w[i]=='3'){
            Interval y=z;
            for(int j=n-1;j>i;j--)y=image_of(y,w[j]-'0');
            low=max(low,3*Q+r.l+y.l);
        }
        auto u=w.substr(i)+w.substr(0,i);
        v.push_back({r,n%2?u+u:u});
        r=image_of(r,w[i]-'0');
    }
    if(parity!=3 && low>=lower && simple(v,low-1)){
        descentOK++; return;
    }
    Int start=max(low,lo);
    if(start>hi)throw runtime_error("exact cap vs enclosure");
    if(simple(v,start)){
        stats.shortcut++;
        return;
    }
    stats.tests++;
    Int b=min(hi,start+30000);
    while(b<hi&&!simple(v,b))b=min(hi,start+Int(min(Wide(hi-start),Wide(b-start)*10000)));
    if(!split(v,start,b,0)){
        stats.fine++;
        cout<<"defer "<<w<<endl;
    }
}
void generate2(int n,string &w,int i,int period,int state){
    if(i==n){
        if(period!=n)return;
        int c=state;
        // Check all crossings of the cyclic boundary (also for n<MAXPREFIX).
        for(int k=0;k<MAXPREFIX && c>=0;k++) c=NEXT[c][w[k%n]-'1'];
        if(c<0)return;
        examine(w);
        return;
    }
    char x=w[i-period];
    for(char d=x;d<='3';d++){
        int s=NEXT[state][d-'1'];
        if(s<0)continue;
        w[i]=d;
        generate2(n,w,i+1,d==x?period:i+1,s);
    }
}
int main(int argc,char**argv){
    if(argc<3||argc>4)throw runtime_error("usage extended first last [count]");
    int first=stoi(argv[1]),last=stoi(argv[2]);
    if(first<1||last>23||first>last)throw runtime_error("range");
    countOnly=argc==4;
    for(int n=first;n<=last;n++){
        stats={}; exactPeriod=singleParity=descentOK=0;
        string w(n,'1');
        for(char d='1';d<='3';d++){
            w[0]=d;
            int s=NEXT[0][d-'1'];
            if(s>=0)generate2(n,w,1,1,s);
        }
        if(stats.total!=PRIM[n])throw runtime_error("independent cyclic trace count disagreement");
        stats.print(n);
        cout<<"exact "<<n<<" admissible "<<exactPeriod<<" same-parity "<<singleParity<<" strict-descent "<<descentOK<<endl;
    }
}
