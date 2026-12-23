// Fixed-table verifier for the width chart. All coverage tests are integer
// inequalities. The search order can affect running time and completeness.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

using Int = int64_t;
using Wide = __int128;
constexpr Int Q = Int(1) << 40;
struct Range { Int lo, hi; };
void check(bool ok, const char* msg) {
    if (!ok) throw runtime_error(msg);
}
Int floor_q(Wide a, Int b) { return Int(a/b); }
Int ceil_q(Wide a, Int b) { return Int((a+b-1)/b); }

struct Side {
    array<int,3> next;
    Range shape, m, M;
    int partial=-1, second=-1;
};
struct Band { int a, b; };
using Row = vector<Band>;
int N, W, D, T, S, depth;
// One base bin contains F equal numbers of the T elementary ratio steps.
// A mask can use a different partition of these slots in each base bin.
int F=1, R=1, G=1, min_digits=0;
vector<Side> sides;
vector<Row> table;
vector<int> owner;
vector<Int> cuts;
Int cut(int k) { return cuts[W*T+k]; }  // k in [-WT,0]
Int shape(const Side& s, int i) {
    return s.shape.lo + (s.shape.hi-s.shape.lo)*i/S;
}

void load(const char* graph, const char* fixed) {
    ifstream in(graph);
    Int unit;
    in >> N >> W >> D >> T >> unit;
    check(in && unit==Q && 1<=N && N<=100 && 1<=W && W<=600 &&
          1<=D && D<=8192 && 1<=T && T<=256, "bad chart");
    check(1<=F && F<=32 && T%F==0, "bad ratio subdivisions");
    sides.resize(N);
    for (Side& s : sides) {
        for (int& i : s.next) {
            in >> i;
            check(in && -1<=i && i<N, "bad successor");
        }
        check(*max_element(s.next.begin(),s.next.end())>=0, "dead state");
        in >> s.shape.lo >> s.shape.hi >> s.m.lo >> s.m.hi >> s.M.lo >> s.M.hi;
        check(in && 0<=s.shape.lo && s.shape.lo<s.shape.hi && s.shape.hi<=Q &&
              0<s.m.lo && s.m.lo<=s.m.hi && s.m.hi<s.M.lo &&
              s.M.lo<=s.M.hi && s.M.hi<Q, "invalid axis");
    }
    cuts.resize(W*T+1);
    Int last=0;
    for (Int& x : cuts) {
        in >> x;
        check(in && last<x && x<=Q, "invalid ratio knot");
        last=x;
    }
    if (!(in>>ws).eof()) {
        for (auto& s:sides) {
            in>>s.partial;
            check(in && -1<=s.partial && s.partial<N, "bad partial index");
        }
        if (!(in>>ws).eof()) {
            for (auto& s:sides) {
                in>>s.second;
                check(in && -1<=s.second && s.second<N, "bad second restriction");
            }
        }
        for (const auto& s:sides) for (int p:{s.partial,s.second}) if (p>=0) {
            const auto& r=sides[p];
            check(r.partial<0 && r.second<0 && r.shape.lo<=s.shape.lo && s.shape.hi<=r.shape.hi,
                  "partial state cycle or missing shapes");
            int choices=0;
            for (int d=0;d<3;d++) {
                check(s.next[d]>=0 && (r.next[d]<0 || r.next[d]==s.next[d]),
                      "invalid partial transition");
                choices+=r.next[d]>=0;
            }
            check(choices==2, "not a pair of digits");
        }
    }
    check(last==Q && (in>>ws).eof(), "bad chart end");
    ifstream f(fixed);
    const int base=2*N*N*W;
    table.reserve(base);
    owner.reserve(base*F);
    for (int i=0;i<base;i++) {
        string line;
        check(bool(getline(f,line)), "short mask");
        istringstream pairs(line);
        auto append=[&](Row& row) {
            int a,b;
            pairs >> a >> b;
            check(pairs && 0<=a && a<b && b<=D && (row.empty()||row.back().b<a),
                  "bad mask run");
            row.push_back({a,b});
        };
        if (F==1) {
            owner.push_back(int(table.size()));
            table.emplace_back();
            while (!(pairs>>ws).eof()) append(table.back());
            continue;
        }
        for (int pos=0;pos<F;) {
            int end,count;
            pairs>>end>>count;
            check(pairs && pos<end && end<=F && 0<=count && count<=D, "bad ratio partition");
            owner.insert(owner.end(),end-pos,int(table.size()));
            table.emplace_back();
            for (int j=0;j<count;j++) append(table.back());
            pos=end;
        }
        check((pairs>>ws).eof(),"trailing subrow data");
    }
    check(int(owner.size())==base*F,"incomplete partitions");
    check(f.peek()==EOF, "trailing mask data");
}

struct Matrix { Int a,b,c,d; };
Range image(Matrix f, Range z) {
    auto eval=[&](Int v, bool high) {
        Int p=f.a*v+f.b*Q, q=f.c*v+f.d*Q;
        return high ? ceil_q(Wide(p)*Q,q) : floor_q(Wide(p)*Q,q);
    };
    return {min(eval(z.lo,false),eval(z.hi,false)),
            max(eval(z.lo,true),eval(z.hi,true))};
}

// (x-m)/(M-m) times (1+rM)/(1+rx), on an increasing axis.
Range fraction(const Side& s, Int r, Range x) {
    Range m=s.m, M=s.M;
    Int a=floor_q(Wide(max(Int(0),x.lo-m.hi))*Q,M.hi-m.lo);
    Int b=ceil_q(Wide(x.hi-m.lo)*Q,M.lo-m.hi);
    check(0<=a && a<=b && b<=2*Q,"bad fractional coordinate");
    Int c=Q+floor_q(Wide(r)*M.lo,Q), d=Q+ceil_q(Wide(r)*M.hi,Q);
    Int e=Q+floor_q(Wide(r)*x.lo,Q), f=Q+ceil_q(Wide(r)*x.hi,Q);
    return {floor_q(Wide(a)*c,f), min(Q,ceil_q(Wide(b)*d,e))};
}
struct Segment {
    Range left, right;
    Range width() const { return {right.lo-left.hi,right.hi-left.lo}; }
    Segment reflect() const {
        return {{Q-right.hi,Q-right.lo},{Q-left.hi,Q-left.lo}};
    }
};
struct Axis {
    int state, length, first, end, prev;
    Matrix f;
    bool at_min, at_max;
    vector<Segment> segments;
    int partial=-1, second=-1;
};
vector<vector<Axis>> tree;

void make_tree(int i) {
    const Side& s=sides[i];
    auto& nodes=tree[i];
    nodes.push_back({i,0,0,0,-1,{1,0,0,1},true,true,{}});
    for (int u=0;u<int(nodes.size());u++) {
        const int t=nodes[u].state, n=nodes[u].length;
        const auto f=nodes[u].f;
        const bool odd=(n%2)!=0;
        const Side& h=sides[t];
        if (n==depth) continue;
        int first=1,last=3;
        while (h.next[first-1]<0) first++;
        while (h.next[last-1]<0) last--;
        nodes[u].first=int(nodes.size());
        for (int k=first;k<=last;k++) {
            int child=h.next[k-1];
            if (child<0) continue;
            bool low=nodes[u].at_min && k==(odd?first:last);
            bool high=nodes[u].at_max && k==(odd?last:first);
            nodes.push_back({child,n+1,0,0,u,
                             {f.b,f.a+k*f.b,f.d,f.c+k*f.d},low,high,{}});
        }
        nodes[u].end=int(nodes.size());
    }
    // A digit restriction is a possible landing, never an ordinary tree edge.
    int ordinary=int(nodes.size());
    for (int u=0;u<ordinary;u++) {
        auto add=[&](int p) {
            if (p<0) return -1;
            Axis child=nodes[u];
            child.partial=child.second=-1;
            child.state=p;
            bool odd=child.length%2;
            child.at_min=child.at_min && sides[p].next[odd?0:2]>=0;
            child.at_max=child.at_max && sides[p].next[odd?2:0]>=0;
            nodes.push_back(child);
            return int(nodes.size())-1;
        };
        const auto& h=sides[nodes[u].state];
        int a=add(h.partial), b=add(h.second);
        nodes[u].partial=a;
        nodes[u].second=b;
    }
    for (Axis& x:nodes) {
        const Side& h=sides[x.state];
        bool odd=x.length%2;
        Range l=image(x.f,odd?h.M:h.m), r=image(x.f,odd?h.m:h.M);
        x.segments.reserve(S+1);
        for (int j=0;j<=S;j++) {
            Int p=shape(s,j);
            Segment z{x.at_min ? Range{0,0} : fraction(s,p,l),
                      x.at_max ? Range{Q,Q} : fraction(s,p,r)};
            check(0<=z.left.lo && z.left.lo<=z.left.hi &&
                  z.left.hi<z.right.lo && z.right.lo<=z.right.hi &&
                  z.right.hi<=Q, "axis too small");
            x.segments.push_back(z);
        }
    }
}

// Across a shape subinterval log(width) is concave in
// log((1+rM)/(1+rm)). An interior maximum is possible only when
// the normalized endpoint sum crosses 1.
Range span(Segment x,Segment y,Int delta) {
    Range p=x.width(), q=y.width();
    Int low=min(p.lo,q.lo),high=max(p.hi,q.hi);
    if (x.left.lo+x.right.lo<Q && y.left.hi+y.right.hi>Q)
        high=min(Q,high+ceil_q(Wide(delta)*delta,16*Q));
    return {low,high};
}

// Compare (a/Q)*(v/u) with the cut at integer slot k.
// Positive cuts are the exact reciprocals of the negative ones.
bool below(Int a,Int u,Int v,int k,bool equal) {
    Wide l=Wide(a)*v, r=Wide(Q)*u;
    if (k<=0) r=Wide(cut(k*(T/R)))*u;
    else { l*=cut(-k*(T/R)); r*=Q; }
    return l<r || (equal && l==r);
}
int locate(Int a,Int u,Int v,bool upper) {
    int lo=-W*R-1,hi=W*R+1;
    while (lo+1<hi) {
        int k=lo+(hi-lo)/2;
        if (below(a,u,v,k,upper)) hi=k;
        else lo=k;
    }
    // lower: largest cut <= ratio; upper: first cut >= ratio minus one
    return lo;
}
struct Param {
    int a,b;
    bool can_split() const { return b-a>1; }
};
struct Box { Param x,y,k; };
using Pieces=vector<Range>;
Int calls=0, tested=0, offered=0, peak=0;

// Remove a closed donor from the requested intervals. Keep endpoints of
// remaining pieces, so a successful cover needs no topological convention.
void erase_part(Pieces& left,Int a,Int b) {
    if (a>=b) return;
    for (size_t j=0; j<left.size();) {
        auto [l,h]=left[j];
        if (b<=l) break;
        if (a>=h) { j++; continue; }
        if (l<a && b<h) {
            left[j].hi=a;
            left.insert(left.begin()+j+1,{b,h});
            break;
        }
        if (l<a) left[j++].hi=a;
        else if (b<h) { left[j].lo=b; break; }
        else left.erase(left.begin()+j);
    }
}

#ifdef WIDTH_ESCAPE
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y);
#endif

int canonical_slot(int k) {
    check(-W*R<=k && k<W*R,"ratio slot outside chart");
    return k<0?k+W*R:W*R-1-k;
}
#include <unordered_set>
#include <unordered_map>
using U=uint64_t;
U cellid(int id,int x,int y,int r){return ((U(id)*G+x)*G+y)*R+r;}
unordered_map<U,Row> modified;
bool frozen_only=false;
const Row empty_row;
const Row& available(int id,int x,int y,int r){
    auto it=modified.find(cellid(id,x,y,r));
    return it==modified.end()?(frozen_only?empty_row:table[id]):it->second;
}
bool erase_atom(int id,int x,int y,int b,int a) {
    U key=cellid(id,x,y,b);
    const auto& rr=available(id,x,y,b);
    for(size_t k=0;k<rr.size();k++) {
        auto h=rr[k];
        if(h.a>a||h.b<=a)continue;
        auto it=modified.try_emplace(key,rr).first;
        auto& copy=it->second;
        if(h.a==a && h.b==a+1)copy.erase(copy.begin()+k);
        else if(h.a==a)copy[k].a++;
        else if(h.b==a+1)copy[k].b--;
        else {copy[k].b=a;copy.insert(copy.begin()+k+1,{a+1,h.b});}
        return true;
    }
    return false;
}
struct Capture { int row, lo, hi, xs, ys, rr, xl,xh,yl,yh,kl,kh; Int hl,hh; };
Range transport(const Axis& x, const Side& s, Param p) {
    const auto f=x.f;
    auto eval=[&](Int r,bool up){
        Wide num=Wide(Q)*(f.c*Q+f.a*r);
        Int den=f.d*Q+f.b*r;
        return up ? ceil_q(num,den) : floor_q(num,den);
    };
    Int a=shape(s,p.a),b=shape(s,p.b);
    return {min(eval(a,false),eval(b,false)),max(eval(a,true),eval(b,true))};
}
vector<int> shape_slots(const Side& s, Range w) {
    vector<int> out;
    if(w.lo<s.shape.lo || w.hi>s.shape.hi)return out;
    for(int a=0;a<G;a++) {
        Int l=shape(s,a*(S/G)), h=shape(s,(a+1)*(S/G));
        if(w.lo<=h&&l<=w.hi)out.push_back(a);
    }
    return out;
}
std::vector<Capture> used_rows;
bool subproof(const vector<Capture>& children);
int clip_splits=0;
bool capture = false;
struct Query {
    int i,j,sign;
    Box box;
    Int low,high;
    Pieces need;
    // For upper=true, maximize over lambda in [low/Q,high/Q].
    Int project(Int x,Int y,bool upper) const {
        Int a=(upper==(y>x))?high:low;
        Wide num=Wide(Q)*x+Wide(a)*y;
        return upper ? ceil_q(num,Q+a) : floor_q(num,Q+a);
    }
    static Int knot(Segment x,int a,bool upper) {
        if (upper) return (D-a)*x.left.hi+a*x.right.hi;
        return (D-a)*x.left.lo+a*x.right.lo;
    }
    // One row for each child bin. Intersect before using a run.
    void donate(int first,int last,const Axis& x,const Axis& y,
                Segment x0,Segment x1,Segment y0,Segment y1) {
        if (x.length+y.length<min_digits) return;
        Range tx=transport(x,sides[i],box.x),ty=transport(y,sides[j],box.y);
        auto px=shape_slots(sides[x.state],tx);
        auto py=shape_slots(sides[y.state],ty);
        auto narrow=[&](int state,int cell,Range r){
            auto& side=sides[state]; int l=cell*S/G,h=(cell+1)*S/G;
            Int lo=max(r.lo,shape(side,l)),hi=min(r.hi,shape(side,h));
            check(lo<=hi,"disjoint slot");
            while(l+1<h&&shape(side,l+1)<=lo)l++;
            while(l+1<h&&shape(side,h-1)>=hi)h--;
            check(shape(side,l)<=lo&&hi<=shape(side,h),"narrow shape rounding");
            return Param{l,h};
        };
        if(px.empty()||py.empty())return;
        Range ww=span(x0,x1,shape(sides[i],box.x.b)-shape(sides[i],box.x.a));
        Range tt=span(sign?y1.reflect():y0,sign?y0.reflect():y1,shape(sides[j],box.y.b)-shape(sides[j],box.y.a));
        check(ww.lo>0&&tt.lo>0,"width bound");
        Range rat{floor_q(Wide(low)*tt.lo,ww.hi),ceil_q(Wide(high)*tt.hi,ww.lo)};
        int parity=sign^((x.length+y.length)&1);
        auto lookup=[&](int k) {
            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            return owner[(2*ab+parity+1)*W+(canonical_slot(k)/R-W)];
        };
        auto flip=[&](int k) {return bool((x.length%2)^(parity && k>=0));};
        auto donor=[&](int a,int b){
            Int l=project(knot(x1,a,true),knot(y1,a,true),true);
            Int h=project(knot(x0,b,false),knot(y0,b,false),false);
            vector<Range> accepted;
            if (capture && l<h) {
                auto left = [&](int z) {
                    return project(knot(x1,z,true),knot(y1,z,true),true);
                };
                auto right = [&](int z) {
                    return project(knot(x0,z,false),knot(y0,z,false),false);
                };
                auto attempt=[&](auto&& self,Int lo,Int hi,int split)->void {
                    if (lo>=hi) return;
                    vector<Capture> children;
                    int A=a, B=b;
                    // Last knot with inner left <= requested start.
                    while (A+1<B) {
                        int z=A+(B-A)/2;
                        if (left(z)<=lo) A=z; else B=z;
                    }
                    int C=A, E=b;
                    // First knot after A with inner right >= requested end.
                    while (C+1<E) {
                        int z=C+(E-C)/2;
                        if (right(z)>=hi) E=z; else C=z;
                    }
                    check(left(A)<=lo && hi<=right(E),"clipping lost cover");
                    for (int k=first; k<=last; ++k) {
                        int id=lookup(k);
                        bool rev=flip(k);
                        int ratio=canonical_slot(k)%R;
                        for(int xa:px)for(int ya:py){
                            auto a=narrow(x.state,xa,tx),b=narrow(y.state,ya,ty);
                            if(getenv("WIDE_SHAPES")){a={xa*S/G,(xa+1)*S/G};b={ya*S/G,(ya+1)*S/G};}
                            if(k>=0)swap(a,b);
                            int kl=-W*T+canonical_slot(k)*T/R,kh=kl+T/R;
                            if(!getenv("WIDE_RATIOS")){
                                Range z=rat;
                                if(k>=0){check(rat.lo>0,"reciprocal zero");z={floor_q(Wide(Q)*Q,rat.hi),ceil_q(Wide(Q)*Q,rat.lo)};}
                                Int lo=max(z.lo,cut(kl)),hi=min(z.hi,cut(kh));
                                check(lo<=hi,"ratio slot intersection");
                                while(kl+1<kh&&cut(kl+1)<=lo)kl++;
                                while(kl+1<kh&&cut(kh-1)>=hi)kh--;
                                check(cut(kl)<=lo&&hi<=cut(kh),"ratio narrow rounding");
                            }
                            Int sl=project(D*x0.left.lo,D*y0.left.lo,false);
                                Int sh=project(D*x1.left.hi,D*y1.left.hi,true);
                                Int el=project(D*x0.right.lo,D*y0.right.lo,false);
                                Int eh=project(D*x1.right.hi,D*y1.right.hi,true);
                                check(sh<eh&&sl<el&&lo>=sh&&hi<=el,"height inverse enclosure");
                                Int hl=floor_q(Wide(lo-sh)*D*Q,eh-sh);
                                Int hh=ceil_q(Wide(hi-sl)*D*Q,el-sl);
                                check(0<=hl&&hl<=hh&&hh<=D*Q,"height enclosure");
                                hl=max(hl,Int(A)*Q);hh=min(hh,Int(E)*Q);
                                check(hl<=hh,"height clip");
                                if(rev){Int t=hl;hl=D*Q-hh;hh=D*Q-t;}
                                if(getenv("WIDE_HEIGHTS")){hl=Int(rev?D-E:A)*Q;hh=Int(rev?D-A:E)*Q;}
                                children.push_back({id,rev?D-E:A,rev?D-A:E,k<0?xa:ya,k<0?ya:xa,ratio,a.a,a.b,b.a,b.b,kl,kh,hl,hh});
                        }
                    }
                    if(subproof(children))accepted.push_back({lo,hi});
                    else if(split>0&&hi-lo>Q/16){Int mid=(lo+hi)/2;self(self,lo,mid,split-1);self(self,mid,hi,split-1);}
                };
                for(Range p:need)attempt(attempt,max(l,p.lo),min(h,p.hi),clip_splits);
            }
            for(Range p:accepted)erase_part(need,p.lo,p.hi);
            offered++;
        };
        vector<std::pair<const Row*,bool>> needed;
        for(int k=first;k<=last;k++) {
            int row=lookup(k);
            bool rev=flip(k);
            int rr=canonical_slot(k)%R;
            for(int xa:px)for(int ya:py){
                const Row* cell=&available(row,k<0?xa:ya,k<0?ya:xa,rr);
                std::pair<const Row*,bool> key{cell,rev};
                if(find(needed.begin(),needed.end(),key)==needed.end())needed.push_back(key);
            }
        }
        auto intersect_rows=[&](auto&& self,int k,int a,int b)->void {
            if(need.empty())return;
            if(k==int(needed.size())){donor(a,b);return;}
            const auto [row,rev]=needed[k];
            for(auto [l,h]:*row) {
                if(rev){int t=l;l=D-h;h=D-t;}
                int start=max(l,a),end=min(h,b);
                if(start<end)self(self,k+1,start,end);
            }
        };
        intersect_rows(intersect_rows,0,0,D);
    }
    // Traversal and early returns only omit possible moves.
    void visit(int u,int v) {
        if (need.empty()) return;
        const Axis& x=tree[i][u];
        const Axis& y=tree[j][v];
        Segment x0=x.segments[box.x.a], x1=x.segments[box.x.b];
        Segment y0=y.segments[box.y.a], y1=y.segments[box.y.b];
        Segment z0=sign ? y1.reflect() : y0;
        Segment z1=sign ? y0.reflect() : y1;
        Int l=project(D*x1.left.hi,D*z1.left.hi,true);
        Int h=project(D*x0.right.lo,D*z0.right.lo,false);
        auto relevant=[&]() {
            for (auto z:need) {
                if (z.lo>=h) return false;
                if (z.hi>l) return true;
            }
            return false;
        };
        if (!relevant()) return;
        tested++;
        Range w=span(x0,x1,shape(sides[i],box.x.b)-shape(sides[i],box.x.a));
        Range t=span(y0,y1,shape(sides[j],box.y.b)-shape(sides[j],box.y.a));
        int first=locate(low,w.hi,t.lo,false);
        int last=locate(high,w.lo,t.hi,true);
        if ((u||v) && -W*R<=first && first<=last && last<W*R && last-first<256) {
            donate(first,last,x,y,x0,x1,z0,z1);
            if (!relevant()) return;
        }
        auto restricted=[&](const Axis& a,const Axis& b) {
            Segment l0=a.segments[box.x.a],l1=a.segments[box.x.b];
            Segment r0=b.segments[box.y.a],r1=b.segments[box.y.b];
            Segment v0=sign?r1.reflect():r0, v1=sign?r0.reflect():r1;
            Int lo=project(D*l1.left.hi,D*v1.left.hi,true);
            Int hi=project(D*l0.right.lo,D*v0.right.lo,false);
            if (none_of(need.begin(),need.end(),[&](Range p){return p.hi>lo && p.lo<hi;}))
                return;
            tested++;
            Range w=span(l0,l1,shape(sides[i],box.x.b)-shape(sides[i],box.x.a));
            Range t=span(r0,r1,shape(sides[j],box.y.b)-shape(sides[j],box.y.a));
            int start=locate(low,w.hi,t.lo,false);
            int end=locate(high,w.lo,t.hi,true);
            if (-W*R<=start && start<=end && end<W*R && end-start<256)
                donate(start,end,a,b,l0,l1,v0,v1);
        };
        if (x.partial>=0) restricted(tree[i][x.partial],y);
        if (y.partial>=0) restricted(x,tree[j][y.partial]);
        if (x.partial>=0 && y.partial>=0) restricted(tree[i][x.partial],tree[j][y.partial]);
        if (x.second>=0) restricted(tree[i][x.second],y);
        if (y.second>=0) restricted(x,tree[j][y.second]);
        if (x.second>=0 && y.partial>=0) restricted(tree[i][x.second],tree[j][y.partial]);
        if (x.partial>=0 && y.second>=0) restricted(tree[i][x.partial],tree[j][y.second]);
        if (x.second>=0 && y.second>=0) restricted(tree[i][x.second],tree[j][y.second]);
        if (!relevant()) return;
        if (x.length+y.length>=depth) return;
        // Give each pair a unique order of construction by comparing the
        // widths before the most recent digit. Ties favor the first arm.
        if (last<W*R && (!v || Wide(Q)*x0.width().hi <
                        Wide(low)*tree[j][y.prev].segments[box.y.a].width().hi)) {
            for (int a=x.first;a<x.end;a++) visit(a,v);
        }
        if (first>=-W*R && (!u || Wide(low)*y0.width().hi <=
                           Wide(Q)*tree[i][x.prev].segments[box.x.a].width().hi)) {
            for (int b=y.first;b<y.end;b++) visit(u,b);
        }
    }
    bool proof(int level) {
        calls++;
        peak=max(peak,Int(level));
        low=cut(box.k.a); high=cut(box.k.b);
        visit(0,0);
        if (need.empty()) return true;
        // The order of bisection is heuristic. Both closed halves must pass.
        Box left=box,right=box;
        auto gap=[](int i,Param p) {
            return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
        };
        Wide dx=Wide(Q)*gap(i,box.x);
        Wide dy=Wide(low)*gap(j,box.y);
        Wide dk=box.k.can_split()?Wide(Q)*4*(high-low):0;
        auto split=[](Param& a,Param& b) {a.b=b.a=a.a+(a.b-a.a)/2;};
        if (dk>0 && dk>=max(dx,dy)) split(left.k,right.k);
        else if (dx>0 && dx>=dy) split(left.x,right.x);
        else if (dy>0) split(left.y,right.y);
        else return false;
        Query l{i,j,sign,left,0,0,need}, r{i,j,sign,right,0,0,need};
        return l.proof(level+1) && r.proof(level+1);
    }
};

#ifndef WIDTH_AS_LIBRARY
int main(int argc,char** argv) try {
    check(argc==5 || argc==6,"usage: verify chart rows shape_parts max_digits [ratio_slots]");
    if (argc==6) F=stoi(argv[5]);
    S=stoi(argv[3]); depth=stoi(argv[4]);
    check(1<=S && S<=128 && 1<=depth && depth<=8,"bad refinement");
    load(argv[1],argv[2]);
    tree.resize(N);
    for (int i=0;i<N;i++) make_tree(i);
    Int failed=0, cells=0, intervals=0, atoms=0;
    for (int g=0;g<2*N*N;g++) for (int k=-W*F;k<0;) {
        int base=(g+1)*W*F;
        int id=owner[base+k], start=k++;
        while (k<0 && owner[base+k]==id) k++;
        const Row& r=table[id];
        if (r.empty()) continue;
        cells++;
        Query q{g/2/N,(g/2)%N,g%2,{{0,S},{0,S},{start*(T/F),k*(T/F)}},0,0,{}};
        for (auto [a,b]:r) {
            q.need.push_back({a*Q,b*Q});
            intervals++; atoms+=b-a;
        }
        if (!q.proof(0)) {
            if (++failed<=12) cerr<<"unproved "<<id<<" "<<g<<" "<<start<<" "<<k<<"\n";
        }
    }
    cout<<"{\"cells\":"<<cells<<",\"intervals\":"<<intervals
        <<",\"atoms\":"<<atoms<<",\"boxes\":"<<calls<<",\"nodes\":"<<tested
        <<",\"donors\":"<<offered<<",\"max_depth\":"<<peak
        <<",\"failures\":"<<failed<<"}"<<endl;
    return failed||!cells ? 2 : 0;
} catch (const exception& e) {
    cerr << e.what() << "\n";
    return 1;
}
#endif
