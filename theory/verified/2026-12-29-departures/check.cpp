// Escape from a prescribed periodic past. The order test adapts ../2026-12-28-bands/check.cpp.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;
using Int = int64_t;
using Wide = __int128;
constexpr Int Q=1000000000000000000LL;
constexpr Wide B=Wide(Q)*Q;
constexpr Int stop=414213562373095048LL;
constexpr int R=40,H0=144,K=24;
struct Interval { Int l,h; };
constexpr Interval J{263*(Q/1000),792*(Q/1000)};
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
constexpr Int lo=4127328*(Q/1000000),hi=4216371*(Q/1000000);
constexpr Int lower=41*(Q/10),upper=4312*(Q/1000);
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
// For each maximal height, identify the parity by the exact continuant
// of the other n-1 digits. Verify that every generated word is primitive
// and is strictly smallest among its nontrivial rotations.
void test(const string& w){
    stats.total++;
    int n=int(w.size());
    for(int i=1;i<n;i++){
        int cmp=w.compare(0,n-i,w,i,n-i);
        if(cmp>0||(cmp==0&&w.compare(n-i,i,w,0,i)>=0))
            throw runtime_error("not a strict representative");
    }
    if(w.find('3')==string::npos)return;
    auto r=suffix(w);
    auto rev=w;
    reverse(rev.begin(),rev.end());
    auto s=suffix(rev);
    Int m=0,M=0,least=Q;
    int parity=0;
    for(int i=0;i<n;i++){
        if(w[i]=='3'){
            Interval q=s;
            for(int j=n-1;j>i;j--)q=image_of(q,w[j]-'0');
            m=max(m,3*Q+r.l+q.l);
            M=max(M,3*Q+r.h+q.h);
            if(m>upper)return;
            Int a=0,b=1;
            for(int j=1;j<n;j++){
                Int t=a+b*(w[(i+j)%n]-'0');
                a=b;
                b=t;
            }
            if(b<least){
                least=b;
                parity=0;
            }
            if(b==least)parity|=1<<(i%2);
        }
        r=image_of(r,w[i]-'0');
    }
    if((m<lower&&M>=lower)||M>upper)throw runtime_error("height boundary");
    if(n%2)parity=3;
    if(m>=lower){
        if(parity==3)stats.both++;
        else stats.single++;
    }
    bool needDescent=m>=lower&&parity!=3;
    if(!needDescent&&m>hi)return;
    vector<Old> v;
    v.reserve(n);
    for(int i=0;i<n;i++){
        auto u=w.substr(i)+w.substr(0,i);
        v.push_back({r,n%2?u+u:u});
        r=image_of(r,w[i]-'0');
    }
    if(needDescent){
        if(!simple(v,m-1))throw runtime_error("no strict descent "+w);
        return;
    }
    Int start=max(m,lo);
    if(simple(v,start)){
        stats.shortcut++;
        return;
    }
    // Below b use mismatch tests. At b<hi a direct departure
    // works on the entire remaining band.
    stats.tests++;
    Int b=min(hi,start+30000);
    while(b<hi&&!simple(v,b))b=min(hi,start+Int(min(Wide(hi-start),Wide(b-start)*10000)));
    if(!split(v,start,b,0)){
        stats.fine++;
        cout<<"defer "<<w<<'\n';
    }
}
void generate(int n,string& w,int i,int period){
    if(i>=n){
        if(period==n)test(w);
        return;
    }
    w[i]=w[i-period];
    generate(n,w,i+1,period);
    while(w[i]<'3'){
        w[i]++;
        generate(n,w,i+1,i+1);
    }
}
int main(){
    Int counts[17]={};
    Int full=1;
    for(int n=1;n<=16;n++){
        stats={};
        string w(n,'1');
        for(char d='1';d<='3';d++){
            w[0]=d;
            generate(n,w,1,1);
        }
        full*=3;
        counts[n]=stats.total;
        Int sum=0;
        for(int d=1;d<=n;d++)if(n%d==0)sum+=d*counts[d];
        if(sum!=full)throw runtime_error("incomplete enumeration");
        stats.print(n);
    }
}
