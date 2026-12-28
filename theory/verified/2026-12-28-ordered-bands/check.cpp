// Threshold bands on which every nontrivial component can be connected to all 2s.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;
using Int = int64_t;
using Wide = __int128;
constexpr Int Q=1000000000000000000LL, unit=Q/1000000000000LL;
constexpr Wide B=Wide(Q)*Q;
constexpr Int stop=414213562373095048LL;
constexpr int R=32,H=128,K=16;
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
bool best(State u,Int t,bool minimum,string &w){
    if(w.size()==H)return true;
    for(int j=1;j<=3;++j){
        int d=minimum?4-j:j;
        State v=u;
        if(!v.step(d,t))continue;
        w.push_back(char('0'+d));
        if(best(v,t,!minimum,w))return true;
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
// The start, interior periods and exit are enclosed separately.
bool padding(const string &a,const string &p,Interval x,Int l,int &end) {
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
        end=i;
        return true;
    }
    return false;
}
struct Stats {
    long long leaves=0,banned=0;
    size_t maxpast=0,maxperiod=0,maxstem=0;
};
bool recipes=false;
struct Band {
    Int l,t;
    int m;
    Stats stats;
    string data;
    bool single(State u,int k,bool minimum){
        auto x=u.past;
        string w(1,char('0'+k));
        if(!u.step(k,t)||!best(u,t,!minimum,w)){
            if(recipes)data+="N"+to_string(k)+"\n";
            ++stats.banned;
            return true;
        }
        for(int n=2;n<=H/3;n+=2) {
            if(w.compare(H-2*n,n,w,H-n,n))continue;
            int i=H-2*n;
            while(i>0&&w[i-1]==w[i-1+n])--i;
            if(H-i<max(n*3,R+n))continue;
            string a=w.substr(0,i),p=w.substr(i,n);
            int end;
            if(!padding(a,p,x,l,end)||!cyclic(p,t,minimum^(i%2)))return false;
            if(recipes)data+="Y"+to_string(k)+" "+(a.empty()?"-":a)+" "+p+" "+to_string(end)+"\n";
            stats.maxperiod=max(stats.maxperiod,p.size());
            stats.maxstem=max(stats.maxstem,a.size());
            return true;
        }
        return false;
    }
    // A bounded past, extended at the left if neither side works.
    bool context(const string &s,int d){
        State u;
        bool ok=true;
        for(char c:s)if(!u.step(c-'0',t)){ok=false;break;}
        if(!ok||single(u,d,true)||single(u,d+1,false)){
            stats.maxpast=max(stats.maxpast,s.size());
            ++stats.leaves;
            if(!ok){
                if(recipes)data+="N0\n";
                ++stats.banned;
            }
            return true;
        }
        if(int(s.size())>=m)return false;
        if(recipes)data+="S\n";
        return context('3'+s,d)&&context('2'+s,d)&&context('1'+s,d);
    }
};

constexpr Int min_t=4127328000000LL, max_t=4216371000000LL;
constexpr Int grain=125000;
struct Replay {
    int parts=0;
    Stats totals;
    void cover(Int a,Int b,int d) {
        Band band{a*unit,b*unit+1,12,{},""};
        if(band.context("",d)){
            if(recipes)cout<<a<<" "<<b<<" "<<d<<"\n"<<band.data;
            ++parts;
            auto &s=band.stats;
            totals.leaves+=s.leaves;
            totals.banned+=s.banned;
            totals.maxpast=max(totals.maxpast,s.maxpast);
            totals.maxperiod=max(totals.maxperiod,s.maxperiod);
            totals.maxstem=max(totals.maxstem,s.maxstem);
            return;
        }
        if(b-a<=grain){
            cerr<<"unresolved "<<a<<" "<<b<<" "<<d<<"\n";
            throw runtime_error("replay failed");
        }
        // Split at the coarsest grid line in the interior.
        Int x=(a-min_t)/grain,y=(b-min_t)/grain;
        Int step=1;
        while((x/(2*step)+1)*(2*step)<y)step*=2;
        Int mid=min_t+(x/step+1)*step*grain;
        if(!(a<mid&&mid<b))throw runtime_error("subdivision");
        cover(a,mid,d);
        cover(mid,b,d);
    }
};
int main(int argc,char** argv) try {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    recipes=argc==2&&string(argv[1])=="--recipes";
    if(argc!=1&&!recipes)throw runtime_error("usage: check [--recipes] < bands.txt");
    int n=0;
    if(!(cin>>n)||n<1||n>100000) throw runtime_error("range count");
    Replay tests[2];
    Int length=0,last=min_t,maxmiss=0,longest=0,start=0;
    for(int i=0;i<n;++i){
        Int a=0,b=0;
        if(!(cin>>a>>b)||a<min_t||b>max_t||a>=b||a<last||(i&&a==last)
            ||(a-min_t)%grain||(b-min_t)%grain)throw runtime_error("range");
        for(int d:{1,2})tests[d-1].cover(a,b,d);
        length+=b-a;
        if(longest<b-a){longest=b-a;start=a;}
        maxmiss=max(maxmiss,a-last);
        last=b;
    }
    string rest;
    if(cin>>rest)throw runtime_error("trailing data");
    maxmiss=max(maxmiss,max_t-last);
    if(recipes)return 0;
    cout<<"bands "<<n<<" length "<<length<<" remaining "<<max_t-min_t-length
        <<" maximum_remaining "<<maxmiss<<"\n"
        <<"longest "<<start<<" "<<start+longest<<"\n";
    for(int d:{1,2}){
        auto &x=tests[d-1];
        auto &s=x.totals;
        cout<<"split "<<d<<" "<<d+1<<" parts "<<x.parts<<" leaves "<<s.leaves
            <<" exclusions "<<s.banned<<" past "<<s.maxpast<<" period "<<s.maxperiod
            <<" stem "<<s.maxstem<<"\n";
    }
    return 0;
} catch(const exception &e) {
    cerr<<e.what()<<"\n";
    return 1;
}
