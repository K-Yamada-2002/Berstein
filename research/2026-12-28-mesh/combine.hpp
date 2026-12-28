// Finite error propagation with moving endpoints.
// The Python driver constructs the entire input using integers and fractions.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <deque>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace mesh {
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr I U = I(1)<<40, V = I(1)<<58, Z = I(1)<<30;
inline void check(bool ok, const char *why) {
    if (!ok) throw runtime_error(why);
}
// Signed floor/ceil for nonnegative numerator or multiplication by 2^-30.
inline I up(I p) { return (p+Z-1)/Z; }
inline I toward_high(I p) { return p>=0?up(p):p/Z; }

// Raw coordinates are increasing in the two continued fraction tails.
// The nonnegative correction is in units of the larger width.
struct Point { int x,y,e; };
struct Run { Point l,h; };
struct Path {
    int to,len;
    I w0,w1,al,ah,bl,bh,tl,th;
    bool decreasing() const { return bl<al; }
    int transport(int x,bool high) const {
        if (len==0) return x;
        I a=high?ah:al, b=high?bh:bl;
        if (x==0) return int(a);
        if (x==Z) return int(b);
        // Increasing in the two endpoint coordinates.  Monotonicity in
        // the correction depends on the order of the exact endpoints.
        I t=(high!=decreasing())?th:tl;
        I p=Z*(Z-x), q=(Z+t)*x;
        W num=W(p)*a+W(q)*b;
        return int((num+(high?p+q-1:0))/(p+q));
    }
};
struct State {
    array<int,3> edge;
    I s0,s1,m0,m1,M0,M1,eta,slope;
    vector<Path> hand;
    int tag=-1;
    I difference(int x,int y) const {
        // Upper bound for Z(G(x/Z)-G(y/Z)), where G(z)=(1+t)z/(1+tz).
        I d=I(x)-y;
        I f=up(slope*(abs(Z-x-y)+eta));
        return d+up(abs(d)*f);
    }
};
struct Bin {
    int base=0,lo=0,hi=0;
    bool swap=false,flip=false;
};
struct Move {
    const Path *x,*y;
    I scale;
    int step,size=0;
    array<Bin,2> part{};
    Point project(Point p,bool upper,bool sg,bool swapped) const {
        if (swapped) swap(p.x,p.y);
        return {x->transport(p.x,upper), y->transport(p.y,upper!=sg), int(up(p.e*scale))};
    }
};
struct Region {
    const State *a,*b;
    I r0,r1,mid;
    int k;
    bool sg;
    vector<Move> moves;
    Run full() const {
        return sg ? Run{{0,int(Z),0},{int(Z),0,0}}
                  : Run{{0,0,0},{int(Z),int(Z),0}};
    }
    I upper(Point x,Point y) const {
        I u=a->difference(x.x,y.x);
        I v=sg ? b->difference(y.y,x.y):b->difference(x.y,y.y);
        return u+toward_high(v*(v>=0?r1:r0));
    }
    // Nominal positions are used only to choose which true bounds to keep.
    I nominal(Point x,int sign) const {
        return x.x+(sg?Z-x.y:I(x.y))*mid/Z+I(sign)*x.e;
    }
    Point envelope(Point p,Point q,bool left) const {
        int mode=left?1:-1;
        if (mode*(nominal(p,mode)-nominal(q,mode))<0) swap(p,q);
        I penalty=q.e+(left?upper(q,p):upper(p,q));
        if (penalty>p.e) p.e=int(min(Z,penalty));
        return p; // penalty >= Z/2 is discarded by the caller
    }
};
struct Level {
    W max_area;
    vector<I> bridge;
};
struct Stems {string x,y; int i,j;};

struct Slice {
    vector<Run> records;
    vector<int> used;
};
struct Offer { Point l,h; I a,b; };
using List = vector<Offer>;

struct Proof {
    int n=0,N=0,K=0,bits=0,span=0,keep=0,H=0,rows=0,ring=1;
    I B=0;
    vector<I> cut,gain;
    vector<Level> level;
    vector<State> nodes;
    vector<Stems> roots;
    vector<Region> zones;
    vector<Slice> layers;
    List offers,acc,buf,tmp;
    int key(int x,int y,int k,bool sg) const {
        return ((x*N+y)*K+k)*2+int(sg);
    }
    void read(istream& src) {
        I cu,cv,cz;
        src>>n>>K>>bits>>span>>keep>>H>>B>>cu>>cv>>cz;
        check(src && cu==U && cv==V && cz==Z && n>0 && n<=32 && K>0 && K<=512 &&
              bits>0 && bits<=10 && span>=2 && span<=4 && keep>=1 && keep<=72 &&
              H>=12*bits && H<=34*bits && B>=1 && B<=10000000000000000LL,"header");
        cut.resize(K+1);gain.resize(H+1);level.resize(H+1);nodes.resize(n);
        for(I &v:cut) src>>v;
        check(cut.front()==Z && cut.back()==Z/16,"cuts");
        for(int i=0;i<K;i++) check(cut[i]>cut[i+1],"order");
        for(I &v:gain) src>>v;
        for(auto &v:level) {
            I a,b; src>>a>>b;
            check(src && a>=0 && b>=0 && b<(I(1)<<60),"level");
            v.max_area=(W(a)<<60)+b;
            v.bridge.resize(K);
            for(I &t:v.bridge) src>>t;
        }
        for(auto &s:nodes) {
            for(int &d:s.edge) {
                src>>d;
                check(src && -1<=d && d<n,"edge");
            }
            int count;
            src>>s.s0>>s.s1>>s.m0>>s.m1>>s.M0>>s.M1>>s.eta>>s.slope>>count;
            check(src && s.s0>=0 && s.s0<s.s1 && s.s1<=U &&
                  0<s.m0 && s.m0<=s.m1 && s.m1<s.M0 && s.M0<=s.M1 && s.M1<U &&
                  0<=s.eta && s.eta<=Z/20 && 0<=s.slope && s.slope<Z/16 &&
                  count>=0 && count<=16,"state");
            if(count) s.tag=N++;
            s.hand.resize(count);
            for(auto &p:s.hand) {
                src>>p.to>>p.len>>p.w0>>p.w1>>p.al>>p.ah>>p.bl>>p.bh>>p.tl>>p.th;
                check(src && 0<=p.to && p.to<n && 0<=p.len && p.len<=2 &&
                    0<p.w0 && p.w0<=p.w1 && p.w1<=Z &&
                    0<=p.al && p.al<=p.ah && p.ah<=Z &&
                    0<=p.bl && p.bl<=p.bh && p.bh<=Z && (p.ah<p.bl || p.bh<p.al) &&
                    -Z/16<p.tl && p.tl<=p.th && p.th<Z/16,"map");
            }
        }
        int cnt;src>>cnt;check(src && cnt>=1 && cnt<=10000,"entries");
        roots.resize(cnt);
        for(auto &r:roots) {
            src>>r.x>>r.i>>r.y>>r.j;
            check(src && r.i>=0 && r.i<n && r.j>=0 && r.j<n,"entry");
        }
        string extra;
        check(!(src>>extra) && src.eof(),"trailing input");
    }
    // Use all bins covering the given interval, assigning a boundary tie
    // to an incident closed bin.  The supplied ratios are positive.
    Bin bins(I a,I b,I c,I d,int base,bool sw,bool flip) const {
        check(a>0 && b>0 && c>0 && d>0 && a<=b && c<=d &&
              W(a)*d<=W(c)*b && W(a)*Z>=W(b)*cut[K],"range");
        int lo=0,hi=K;
        while(lo+1<hi && W(c)*Z<=W(d)*cut[lo+1]) ++lo;
        while(hi>lo+1 && W(a)*Z>=W(b)*cut[hi-1]) --hi;
        check(lo<hi && W(a)*Z>=W(b)*cut[hi] && W(c)*Z<=W(d)*cut[lo],"bins");
        return {base,lo,hi,sw,flip};
    }
    void setup() {
        rows=N*N*K*2;
        zones.resize(rows);
        for(auto &x:nodes) if(x.tag>=0)
        for(auto &y:nodes) if(y.tag>=0)
        for(int k=0;k<K;k++) for(int sign=0;sign<2;sign++) {
            I l=cut[k+1],h=cut[k];
            auto &s=zones[key(x.tag,y.tag,k,sign)];
            s={&x,&y,l,h,(l+h)/2,k,bool(sign),{}};
            for(auto &u:x.hand) for(auto &v:y.hand) {
                if(! (u.len+v.len) || u.len+v.len>span) continue;
                I a=l*v.w0,b=Z*u.w1,c=h*v.w1,d=Z*u.w0;
                if(W(a)*Z<W(b)*cut[K] || W(d)*Z<W(c)*cut[K]) continue;
                int j=0;
                while(j<H && u.w1*v.w1<=gain[j+1]) ++j;
                if(!j)continue;
                ring=max(ring,j+1);
                Move m{&u,&v,max(u.w1,up(h*v.w1)),j};
                bool p=u.decreasing(),q=v.decreasing()!=bool(sign);
                int i=nodes[u.to].tag,t=nodes[v.to].tag;
                check(i>=0 && t>=0,"forced destination");
                if(a<b || c==d)
                    m.part[m.size++]=bins(a,b,min(c,d),d,key(i,t,0,p!=q),false,p);
                if(c>d)
                    m.part[m.size++]=bins(d,c,min(b,a),a,key(t,i,0,p!=q),true,q);
                check(1<=m.size && m.size<=2,"order");
                s.moves.push_back(m);
            }
        }
        layers.resize(ring);
        for(auto &r:layers) {
            r.records.resize(size_t(rows)*keep);
            r.used.assign(rows,0);
        }
        for(int i=0;i<rows;i++) {
            check(level[0].bridge[zones[i].k]>=Z+zones[i].r1,"base");
            layers[0].records[i*keep]=zones[i].full();
            layers[0].used[i]=1;
        }
    }
    void intersect(const Region &s,I eps) {
        tmp.clear();
        size_t i=0,j=0;
        while(i<acc.size() && j<buf.size()) {
            const auto &v=acc[i], &w=buf[j];
            if(v.a<=w.b+eps && w.a<=v.b+eps) {
                Point p=s.envelope(v.l,w.l,true), q=s.envelope(v.h,w.h,false);
                I l=s.nominal(p,1), h=s.nominal(q,-1);
                if(p.e<Z/2 && q.e<Z/2 && l<=h+eps) tmp.push_back({p,q,l,h});
            }
            if(v.b<w.b) ++i;
            else ++j;
        }
        acc.swap(tmp);
    }
    void extend(const Region &s,int depth,I eps,const Move &m) {
        const auto &prev=layers[max(0,depth-m.step)%ring];
        bool first=true;
        for(int t=0;t<m.size;t++) {
            const Bin &p=m.part[t];
            for(int k=p.lo;k<p.hi;k++) {
                int child=p.base+2*k, count=prev.used[child];
                auto &out=first?acc:buf;
                out.clear();
                for(int j=0;j<count;j++) {
                    const auto &v=prev.records[child*keep+(p.flip?count-1-j:j)];
                    Point x=m.project(p.flip?v.h:v.l,true,s.sg,p.swap);
                    Point y=m.project(p.flip?v.l:v.h,false,s.sg,p.swap);
                    I a=s.nominal(x,1), b=s.nominal(y,-1);
                    if(a<=b+eps) out.push_back({x,y,a,b});
                }
                if(!first) intersect(s,eps);
                first=false;
                if(acc.empty()) return;
            }
        }
        check(!first,"empty intersection");
        offers.insert(offers.end(),acc.begin(),acc.end());
    }
    static bool order(const Offer &a,const Offer &b) {
        if(a.a!=b.a) return a.a<b.a;
        if(a.b!=b.b) return a.b>b.b;
        if(a.l.e!=b.l.e) return a.l.e<b.l.e;
        if(a.h.e!=b.h.e) return a.h.e<b.h.e;
        if(a.l.x!=b.l.x) return a.l.x<b.l.x;
        if(a.h.x!=b.h.x) return a.h.x<b.h.x;
        if(a.l.y!=b.l.y) return a.l.y<b.l.y;
        return a.h.y<b.h.y;
    }
    void combine(int id,int depth) {
        const auto &s=zones[id];
        auto &out=layers[depth%ring];
        I eps=level[depth].bridge[s.k],top=Z+s.mid;
        auto [l,h]=s.full();
        if(eps>=Z+s.r1) {
            out.records[id*keep]={l,h};out.used[id]=1;return;
        }
        offers.clear();
        offers.push_back({l,l,0,0});
        offers.push_back({h,h,top,top});
        for(auto &m:s.moves) extend(s,depth,eps,m);
        sort(offers.begin(),offers.end(),order);
        size_t z=0;
        for(size_t j=1;j<offers.size();j++) {
            auto &v=offers[z], &u=offers[j];
            if(u.b<=v.b) continue;
            if(v.b+eps>=u.a && s.upper(u.l,v.h)+u.l.e+v.h.e<=eps) {
                v.h=u.h;v.b=u.b;
            } else offers[++z]=u;
        }
        offers.resize(z+1);
        if(offers.size()>size_t(keep)) {
            auto longest=[](const Offer &a,const Offer &b) {
                I x=a.b-a.a,y=b.b-b.a;
                return x!=y ? x>y : order(a,b);
            };
            nth_element(offers.begin(),offers.begin()+keep,offers.end(),longest);
            offers.resize(keep);
            sort(offers.begin(),offers.end(),order);
        }
        out.used[id]=int(offers.size());
        for(size_t j=0;j<offers.size();j++)
            out.records[id*keep+j]={offers[j].l,offers[j].h};
    }
    void solve() {
        for(int d=1;d<=H;d++) {
            for(int i=0;i<rows;i++) combine(i,d);
            if(d%bits==0) {
                auto &slice=layers[d%ring];
                I cnt=0,peak=0,total=0;
                for(int i=0;i<rows;i++) {
                    cnt+=slice.used[i];
                    const auto &s=zones[i];
                    I best=0;
                    for(int j=0;j<slice.used[i];j++) {
                        const Run &r=slice.records[i*keep+j];
                        I w=s.nominal(r.h,-1)-s.nominal(r.l,1);
                        best=max(best,w);
                    }
                    peak=max(peak,best);
                    total+=best;
                }
                cout<<"level "<<d<<" "<<cnt<<" "<<peak<<" "<<total<<"\n"<<flush;
                cerr<<"level "<<d<<" "<<double(total)/rows/Z<<" "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
            }
        }
    }
};
}
