// Projective interval test on an entire cut-free subtree.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;
using Int = int64_t;
using Wide = __int128;
constexpr Int Q=1000000000000000000LL, unit=Q/1000000000LL;
constexpr Wide B=Wide(Q)*Q;
constexpr Int stop=414213562373095048LL;
struct Interval {Int l,h;};
constexpr Interval J{263*(Q/1000),792*(Q/1000)};
constexpr Interval tail2{stop,stop+1};
constexpr Int low(Int x) {return Int(B/x);}
constexpr Int high(Int x){return Int((B-1)/x)+1;}
constexpr Interval image_of(Interval a,int d){return {low(Q*d+a.h),high(Q*d+a.l)};}
static_assert(Wide(Q+stop)*(Q+stop)<2*B &&
              Wide(Q+stop+1)*(Q+stop+1)>2*B);
static_assert(low(3*Q+J.h)>=J.l && high(Q+J.l)<=J.h);

// "past" is always outer. "allowed" is inner only when testing a bridge.
struct State{
    Interval past=J,allowed=J;
    bool append(int k,Int cap,bool inner=false){
        Int d=k*Q;
        if(inner){
            allowed={max(J.l,high(allowed.h)-d),
                     min({J.h,low(allowed.l)-d,cap-d-past.h})};
        }else{
            allowed={max(J.l,low(allowed.h)-d),
                     min({J.h,high(allowed.l)-d,cap-d-past.l})};
        }
        if(allowed.l>allowed.h)return false;
        past=image_of(past,k);
        return true;
    }
    bool neutral()const{return allowed.l<=stop&&allowed.h>stop;}
};

constexpr Int GRID=10000, SCALE=1000000000;
Int values[GRID*4];
// At grid point i/GRID certify (i/GRID)^2 * (v/SCALE)^25 >= 1.
void powers(){
    for(Int i=GRID;i<4*GRID;i++){
        auto test=[&](Int v){
            Wide m=Wide(i*i)<<60;
            for(int j=0;j<25;j++)m=m*v/SCALE;
            return m>=(Wide(GRID*GRID)<<60);
        };
        Int l=0,h=SCALE;
        while(l+1<h){Int m=(l+h)/2;if(test(m))h=m;else l=m;}
        if(!test(h))throw runtime_error("power");
        values[i]=h;
    }
}
struct Ratio{
    Int w;
    Ratio child(int k,const State &s){
        return {(w*values[k*GRID+s.past.l/(Q/GRID)]+SCALE-1)/SCALE};
    }
};
constexpr int H=30, D=22, extra=6, look=10, cap=500;
constexpr int limit=40, maxPast=22, halves=42;
struct Counts{
    Int nodes=0,bridges=0,opened=0,leaves=0,seen=0,worst=0;
    int past=0,part=0,depth=0;
};
Counts record;
struct Band{
    Int l,h;
    int budget=0,rem=0,level=0;

    bool possible(State a,int t){
        if(!t||a.neutral())return true;
        for(int k=1;k<=3;k++){
            State b=a;
            if(b.append(k,h)&&possible(b,t-1))return true;
        }
        return false;
    }
    // Select the bridge with minimal (if small) or maximal fractional value.
    bool find(State s,int n,bool small,Interval& y){
        record.bridges++;
        if(--rem<0)return false;
        bool found=s.neutral();
        if(found&&n>=D){y=tail2;return true;}
        if(n<D+extra){
            for(int j=1;j<=3;j++){
                int k=small?4-j:j;
                State t=s;
                if(t.append(k,l,true)&&find(t,n+1,!small,y)){
                    y=image_of(y,k);
                    return true;
                }
            }
        }
        if(found)y=tail2;
        return found;
    }
    Interval bound(State a,int d,bool small){
        a.allowed=J;
        Interval y;
        if(!a.append(d,l,true))return J;
        rem=cap;
        if(!find(a,1,!small,y))return J;
        return image_of(y,d);
    }
    // A split with both children present. Propagate the two bounds
    // from bridges at this split as well as all inherited bounds.
    Int paircost(State a,int d,Ratio r,int t){
        record.opened++;
        State u=a;
        Interval left=bound(a,d,true),right=bound(a,d+1,false);
        a.allowed.l=max(a.allowed.l,right.l);
        a.allowed.h=min(a.allowed.h,left.h);
        State b=a;
        if(a.allowed.l>a.allowed.h||!a.append(d,h)||!b.append(d+1,h))return 0;
        if(!possible(a,look)||!possible(b,look))return 0;
        auto x=cut(a,r.child(d,u),t+1);if(x==0)return 0;
        auto y=cut(b,r.child(d+1,u),t+1);if(y==0)return 0;
        return x+y;
    }
    // An upper bound on a stopping cost for a nonempty extension.
    // Exhausting the budget stops at this word.
    Int cut(State a,Ratio r,int t){
        record.nodes++;
        Int c=r.w;
        if(t>=H||budget<0)return c;
        int bits=0;
        State v[4];
        for(int k=1;k<=3;k++){
            v[k]=a;
            if(v[k].append(k,h))bits|=1<<k;
        }
        if(bits&(bits-1)){
            if(t>=level||--budget<0)return c;
        }
        Int sum=0;
        for(int k=1;k<=2;k++){
            if((bits>>k&3)!=3)continue;
            sum=max(sum,paircost(a,k,r,t));
            if(sum>=c)return c;
        }
        for(int k=1;k<=3;k++){
            if((bits&(1<<k))&&r.child(k,a).w>sum){
                sum=max(sum,cut(v[k],r.child(k,a),t+1));
            }
        }
        return min(c,sum);
    }
    bool run(const string& p,int d,int step,Interval &r){
        State u;
        for(char c:p)if(!u.append(c-'0',h))return true;
        r=u.past;
        Ratio base{SCALE};
        for(int a=0;;a+=4){
            budget=limit;
            level=min(a,step);
            Int v=paircost(u,d,base,0);
            if(v<SCALE){
                record.worst=max(record.worst,v);
                record.depth=max(record.depth,level);
                return true;
            }
            // A miss here only asks for a finer parameter cover.
            if(level==step||budget<=0||(!level&&step<14&&v>1400000000LL))
                return false;
        }
    }
};
bool solve(int d,const string& p,Int a,Int b,int z){
    record.seen++;
    Interval r;
    if(Band{a,b+1}.run(p,d,min(H,8+z/4+int(p.size())),r)){
        record.leaves++;
        record.past=max(record.past,int(p.size()));
        record.part=max(record.part,z);
        return true;
    }
    if((z>=halves||b-a<=1)&&int(p.size())>=maxPast){
        cerr<<"incomplete "<<d<<" "<<p<<" "<<a<<" "<<b<<endl;
        return false;
    }
    if(int(p.size())<maxPast&&(z>=halves||b-a<=1||Wide(1000)*(b-a)<Wide(460)*(r.h-r.l))){
        for(char i: string("321"))if(!solve(d,i+p,a,b,z))return false;
        return true;
    }
    auto m=a+(b-a)/2;
    return solve(d,p,a,m,z+1)&&solve(d,p,m,b,z+1);
}
int main(){
    powers();
    constexpr Int start=4127328000LL,endPoint=4216371000LL,step=10000000;
    for(int d=1;d<=2;d++){
        record={};
        for(Int a=start;a<endPoint;a+=step){
            Int b=min(a+step,endPoint);
            if(!solve(d,"",a*unit,b*unit,0))return 1;
            const auto& v=record;
            cout<<"split "<<d<<" "<<a<<" "<<b<<" leaves "<<v.leaves<<" visits "<<v.seen
                <<" depth "<<v.past<<" "<<v.part<<" "<<v.depth
                <<" cost "<<v.worst<<" nodes "<<v.nodes<<" forks "<<v.opened
                <<" bridges "<<v.bridges<<endl;
        }
    }
}
