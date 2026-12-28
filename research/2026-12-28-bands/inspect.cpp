// Read a subdivision of the specified bands into trees of cuts.  This checker
// has its own arithmetic, visits all improving digits and verifies sufficient
// conditions by pulling the tail constraint forward with inward rounding.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
using namespace std;
using I=int64_t;
using W=__int128;
constexpr I D=2000000000000000000LL, rate=2000000;
constexpr W square=W(D)*D;
constexpr I tiny=2637*(D/10000), large=7914*(D/10000);
constexpr I t2=828427124746190097LL;
static_assert(W(t2+D)*(t2+D)<2*square && 2*square<W(t2+D+1)*(t2+D+1));
static_assert(W(large)*(D+tiny)>=square&&W(tiny)*(3*D+large)<=square);
static_assert(tiny>0&&large<D);
void require(bool x,const string &message){
    if(!x) throw runtime_error(message);
}
I down(I a){return I(square/a);}
I up(I a){return I((square+a-1)/a);}
struct Range {
    I first=tiny,last=large;
    void shift(char c){
        I b=(c-'0')*D;
        *this={down(b+last),up(b+first)};
    }
    bool contains(Range v) const{return first<=v.first&&v.last<=last;}
};
struct Bounds {
    Range prior,remaining;
    bool read(char c,I cap,bool inner=false){
        I a=(c-'0')*D,b=remaining.first,h=remaining.last;
        if(inner) {
            remaining={max(tiny,up(h)-a),min({large,down(b)-a,cap-a-prior.last})};
        }else{
            remaining={max(tiny,down(h)-a),min({large,up(b)-a,cap-a-prior.first})};
        }
        prior.shift(c);
        return remaining.first<=remaining.last;
    }
};
bool excluded(Bounds b,I ceiling,int n){
    if(n==0)return false;
    for(char c='3';c>='1';--c){
        Bounds z=b;
        if(z.read(c,ceiling)&&!excluded(z,ceiling,n-1))return false;
    }
    return true;
}
// The three pieces of a padded insertion, with the far end tested by
// inclusion of a whole interval of tails.
void safe(Range left,const string &w,Range target,I cap){
    Bounds b{left,{}};
    for(char c:w)require(b.read(c,cap,true),"no room to insert");
    require(b.remaining.contains(target),"unsafe ending");
}
bool valid(const string &s){return s.find_first_not_of("123")==string::npos;}
struct Proof {
    I lower,upper;
    char low_digit;
    long long &nodes,&excluded_count,&trials;

    void improvements(Bounds b,bool minimum,const string& s,int start,bool later){
        for(int j=start;j<int(s.size());++j){
            if(later||j){
                bool prefer_large=minimum^(j%2);
                for(char c='1';c<='3';++c)if(prefer_large?c>s[j]:c<s[j]){
                    ++trials;
                    Bounds v=b;
                    if(v.read(c,upper))
                        require(excluded(v,upper,later?16:127-j),"possible improvement");
                }
            }
            if(!b.read(s[j],upper))return;
        }
    }
    void inspect(const string &past){
        string cmd;
        require(bool(cin>>cmd),"missing command");
        if(cmd=="S"){
            require(past.size()<12,"tree too deep");
            for(char c='3';c>='1';--c)inspect(c+past);
            return;
        }
        ++nodes;
        require(cmd.size()==2,"syntax");
        Bounds b;
        bool live=true;
        for(char c:past){
            if(!b.read(c,upper)){live=false;break;}
        }
        char k=cmd[1];
        if(cmd=="N0"){
            require(!live,"past not excluded");
            ++excluded_count;
            return;
        }
        require(k==low_digit||k==low_digit+1,"wrong child");
        if(cmd[0]=='N'){
            require(!live||!b.read(k,upper)||excluded(b,upper,127),"child not excluded");
            ++excluded_count;
            return;
        }
        string a,p;
        int end=0;
        require(cmd[0]=='Y'&&bool(cin>>a>>p>>end),"bad separator");
        if(a=="-")a.clear();
        require(valid(a)&&valid(p)&&!p.empty()&&p.size()%2==0&&p.size()<=42&&
            a.size()+32+p.size()<=128&&end>=0&&end<int(p.size()),"bad word");
        string seq=a;
        while(seq.size()<128)seq+=p;
        require(seq.front()==k,"initial digit");
        if(!live)return;
        bool minimum=(k==low_digit);
        improvements(b,minimum,seq.substr(0,128),0,false);
        // Ignore the previous constraints at the beginning of the last
        // 32 digits before a later period. Its phase is fixed.
        string many=p;
        while(many.size()<32)many+=p;
        string prior=many.substr(many.size()-32);
        Bounds u;
        bool possible=true;
        for(char c:prior)if(!u.read(c,upper)){possible=false;break;}
        if(possible)improvements(u,minimum^(a.size()%2),p,0,true);
        Range left,right;
        for(char c:many)left.shift(c);
        for(auto it=many.rbegin();it!=many.rend();++it)right.shift(*it);
        safe(b.prior,a+many,right,lower);
        safe(left,p,right,lower);
        safe(left,many+p.substr(0,end),{t2,t2+1},lower);
    }
};

int main(int argc,char **argv) try {
    ios::sync_with_stdio(false);cin.tie(nullptr);
    require(argc==2,"usage: inspect bands.txt < recipes");
    ifstream bands(argv[1]);
    int n=0;
    require(bool(bands>>n)&&n>=1&&n<=100000,"count");
    I boundary=4127328000000LL,total=0;
    long long tests=0,leaves=0,bans=0,digits=0;
    for(int j=0;j<n;++j){
        I x=0,y=0;
        require(bool(bands>>x>>y)&&x>=boundary&&x<y&&y<=4216371000000LL,"band");
        for(char first: {'1','2'}){
            I now=x;
            while(now<y){
                I a=0,b=0;
                char d;
                require(bool(cin>>a>>b>>d)&&d==first&&a==now&&a<b&&b<=y,"bad cover");
                Proof pr{rate*a-1,rate*b+1,d,leaves,bans,digits};
                pr.inspect("");
                now=b;
                ++tests;
            }
        }
        boundary=y;
        total+=y-x;
    }
    string extra;
    require(!(cin>>extra)&&!(bands>>extra),"trailing input");
    cout<<"bands "<<n<<" length "<<total<<" pieces "<<tests<<" contexts "<<leaves
        <<" exclusions "<<bans<<" better_digits "<<digits<<"\n";
    return 0;
} catch(const exception& e){
    cerr<<e.what()<<"\n";
    return 1;
}
