// Sweep the whole table. Floating point nominates deletions.
// reject.h checks each deletion against *all* allowed words.
#ifdef NDEBUG
#error Build with assertions enabled
#endif
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I = int64_t;
struct Map {
    I a,b,c,d;
    Map operator*(Map r) const {
        return {a*r.a+b*r.c,a*r.b+b*r.d,c*r.a+d*r.c,c*r.b+d*r.d};
    }
    Map invert() const { return {d,-b,-c,a}; }
};
struct Segment { double l,h; };
struct Side { Map m; int next[3],rad; };
struct Word { double x,v,h; int i,sign,n; };
struct Offer { Word l,r; };
struct Bin {
    double low, high, cap;
    int base;
};
struct Chart {
    vector<Offer> menu;
    vector<Bin> bins;
};
using Runs = vector<Segment>;
int N,W,D,K,R,M;

vector<Side> sides;
vector<Chart> charts;
vector<Runs> tab;
void words(vector<Word>& out,int i,int j,int n,Map w) {
    Map m=sides[i].m*w*sides[j].m.invert();
    assert(m.d!=0);
    double x=double(m.b)/m.d;
    double sign=(n%2?-1:1), h=sign*m.c/m.d;
    out.push_back({x,sign*m.a/m.d-h*x,h,j,int(sign),n});
    if(n<M)for(int k=1;k<=3;++k){
        int e=sides[j].next[k-1];
        if(e>=0)words(out,i,e,n+1,w*Map{0,1,1,k});
    }
}
int index_of(int i,int j,int sign){return 2*(i*N+j)+(sign<0);}
#include "reject.h"
void setup(){
    cin>>N; assert(cin&&N==13); sides.resize(N);
    for(auto& s:sides)cin>>s.m.a>>s.m.b>>s.m.c>>s.m.d>>s.next[0]>>s.next[1]>>s.next[2]>>s.rad;
    int w;cin>>w;assert(cin&&w==W);
    cuts.resize(W+1);for(auto& p:cuts)cin>>p;
    check_input();
    vector<vector<Word>> all(N);
    for(int i=0;i<N;i++)words(all[i],i,i,0,{1,0,0,1});
    charts.resize(2*N*N);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int s:{1,-1}){
        auto& g=charts[index_of(i,j,s)];
        for(auto l:all[i])for(auto r:all[j]){
            if(l.n+r.n==0||l.n+r.n>M)continue;
            r.sign*=s; r.h*=s; r.x*=s;
            g.menu.push_back({l,r});
        }
        sort(g.menu.begin(),g.menu.end(),[](const Offer&a,const Offer&b){
            return a.l.v*a.r.v>b.l.v*b.r.v;
        });
        if(int(g.menu.size())>R)g.menu.resize(R);
        for(int k=0;k<W;k++){
            double lo=double(cuts[k])/scale,hi=double(cuts[k+1])/scale;
            double a=double(cap(i,j,k))/scale;
            g.bins.push_back({lo,hi,a,int(tab.size())});
            for(int h=0;h<D;h++)tab.push_back({{-1,1}});
        }
    }
}
struct Cover {
    Runs intervals;
    bool has(double l,double h) const{
        auto it=lower_bound(intervals.begin(),intervals.end(),l,
            [](Segment a,double x){return a.h<x;});
        return it!=intervals.end()&&it->l<=l&&it->h>=h;
    }
    void add(double l,double h){
        if(l>h)return;
        auto i=lower_bound(intervals.begin(),intervals.end(),l,
            [](Segment a,double x){return a.h<x;});
        if(i==intervals.end()||i->l>h){intervals.insert(i,{l,h});return;}
        i->l=min(l,i->l);i->h=max(h,i->h);
        auto j=i+1;
        while(j!=intervals.end()&&j->l<=i->h){i->h=max(i->h,j->h);++j;}
        intervals.erase(i+1,j);
    }
};
struct Range {
    double l,h;
    // Enforce c + d*z >= 0.
    void clip(double c,double d){
        if(d>0) l=max(l,-c/d);
        else if(d<0) h=min(h,-c/d);
        else if(c<0) h=l-1;
    }
};
Cover cover;
long long tried,donors;
void transfer(const Offer& e, double p,double a) {
    auto x=e.l,y=e.r;
    double u=p*x.x+(1-p)*y.x+a*x.x*y.x;
    double f=x.v*(p+a*y.x),g=y.v*(1-p+a*x.x);
    double v=f+g, w=-x.h-y.h;
    double A=f*y.h+g*x.h+a*x.v*y.v,B=-x.h*y.h;
    // z is the offset from u. New coefficients are f-hx*z, g-hy*z, A+B*z.
    double lo=(-v+A)/(1+w-B),hi=(v+A)/(1-w-B);
    if(cover.has(u+lo,u+hi))return;
    tried++;
    for(int swap=0;swap<2;swap++){
        double t=swap?g:f,d=swap?-y.h:-x.h;
        double l=(t+d*lo)/(v+w*lo),h=(t+d*hi)/(v+w*hi);
        if(l>h)std::swap(l,h);
        if(!isfinite(l)||!isfinite(h)||h<.5)continue;
        int s=swap?y.sign:x.sign;
        auto& child=charts[index_of(swap?y.i:x.i,swap?x.i:y.i,x.sign*y.sign)];
        auto it=lower_bound(child.bins.begin(),child.bins.end(),l,
            [](Bin b,double v){return b.high<v;});
        for(;it!=child.bins.end()&&it->low<=h;++it) {
            Range rg{lo,hi};
            rg.clip(t-it->low*v,d-it->low*w);
            rg.clip(it->high*v-t,it->high*w-d);
            if(!(rg.l<rg.h)) continue;
            double c=s*(A+B*rg.l)/(v+w*rg.l),j=s*(A+B*rg.h)/(v+w*rg.h);
            if(j<c)std::swap(c,j);
            if(!isfinite(c)||!isfinite(j)||c>it->cap||j< -it->cap)continue;
            int start=c<0 ? 0 : int((1+c/it->cap)*D*.5);
            for(int z=start;z<D;z++) {
                double cl=it->cap*(2.*z/D-1),ch=it->cap*(2.*(z+1)/D-1);
                if(cl>j)break;
                Range r=rg;
                r.clip(s*A-cl*v,s*B-cl*w);
                r.clip(ch*v-s*A,ch*w-s*B);
                if(r.l>=r.h)continue;
                auto pos=[&](double b){
                    double b0=s*b;
                    return b0*(v+b0*A)/(1-b0*(w+b0*B));
                };
                const auto& src=tab[it->base+z];
                auto inv=[&](double z){
                    double b=z/(v+w*z);
                    return s*2*b/(1+sqrt(1+4*b*(A+B*z)/(v+w*z)));
                };
                double bot=inv(s==1?r.l:r.h),top=inv(s==1?r.h:r.l);
                auto k=lower_bound(src.begin(),src.end(),bot,[](Segment a,double t){return a.h<t;});
                for(;k!=src.end()&&k->l<=top;k++){
                    double left=s==1?pos(k->l):pos(k->h),right=s==1?pos(k->h):pos(k->l);
                    double start=max(r.l,left),stop=min(r.h,right);
                    if(start<stop){cover.add(u+start-1e-12,u+stop+1e-12);donors++;}
                }
            }
        }
    }
}
bool run(Runs& current, const Chart& g, double p,double a){
    if(current.empty())return false;
    cover.intervals.clear();
    auto pos=[&](double l){return l*(1+a*l);};
    double seq=-1;
    for(auto r:current){
        if(seq<r.l)cover.add(pos(seq)-1e-12,pos(r.l)+1e-12);
        seq=r.h;
    }
    if(seq<1)cover.add(pos(seq)-1e-12,pos(1)+1e-12);
    for(const auto& e:g.menu){
        transfer(e,p,a);
        if(cover.has(-1+a,1+a))return false;
    }
    // Floating point proposes a witness in each uncovered part.
    Runs next;
    int id=int(&current-tab.data()), k=id%W;
    int at=0;
    for(auto r:current){
        int start=int(r.l*256)+256;
        for(int j=start;j<int(r.h*256)+256;j++){
            double l=pos((j-256)/256.), h=pos((j-255)/256.);
            while(at<int(cover.intervals.size())&&cover.intervals[at].h<=l)at++;
            bool drop=false;
            for(int t=at;t<=int(cover.intervals.size())&&l<h;t++){
                double y=t<int(cover.intervals.size())?min(h,cover.intervals[t].l):h;
                if(l<y && isfinite(l) && isfinite(y) && exact.reject(id/W,k,j,int(p*scale),int(a*scale),
                        int(round((l+y)*target*.5)))){
                    drop=true;
                    break;
                }
                if(t==int(cover.intervals.size()))break;
                l=max(l,cover.intervals[t].h);
            }
            if(drop){
                if(start<j)next.push_back({(start-256)/256.,(j-256)/256.});
                start=j+1;
            }
        }
        if(start<int(r.h*256)+256)next.push_back({(start-256)/256.,r.h});
    }
    current.swap(next);
    return true;
}
int main(int argc,char** argv){
    assert(argc==3);
    W=26;D=1;K=512;M=atoi(argv[1]);R=2000;
    int steps=atoi(argv[2]);
    setup();
    for(int step=0;step<steps;step++){
        double phase=fmod((step+1)*.61803398874989,1.);
        double pc=step%4==0?0:step%4==1?1:fmod((step+1)*.2718281828,1.);
        if(step%11==7||step%11==8)phase=step%11==7?0:1;
        long long count=0;
        for(auto& g:charts)for(auto& b:g.bins){
            auto& row=tab[b.base];
            double p=round(scale*(b.low+(b.high-b.low)*phase))/scale;
            double a=round(scale*b.cap*(2*pc-1))/scale;
            run(row,g,p,a);
            double prev=-2;
            for(auto r:row){
                assert(prev<r.l && -1<=r.l && r.l<r.h && r.h<=1);
                assert(r.l*256==int(r.l*256) && r.h*256==int(r.h*256));
                count+=int((r.h-r.l)*K/2);
                prev=r.h;
            }
        }
        assert(count+exact.failed==int(tab.size())*K);
        cout<<step+1<<" "<<count<<" "<<exact.kept<<" "<<exact.nodes<<endl;
        if(!count)return 0;
    }
    return 1;
}
