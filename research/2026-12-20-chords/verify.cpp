// Fixed-table verifier for moving endpoints. All coverage tests are integer
// inequalities. The search order can affect running time and completeness.
#include <algorithm>
#include <cmath>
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
    Int mid;
    Int start, step;
};
struct Point { int x,y; };
struct Band { Point a,b; };
using Row = vector<Band>;
int N, W, D, T, S, depth;
vector<Side> sides;
vector<Row> table;
vector<Int> cuts;
Int cut(int k) { return cuts[W+k]; }
Int parameter(const Side& s,int i) { return s.start+s.step*i; }

void load(const char* graph, const char* fixed) {
    ifstream in(graph);
    Int unit;
    int count;
    in >> N >> W >> D >> count >> unit;
    check(in && unit==Q && 1<=N && N<=100 && 1<=W && W<=600 &&
          1<=D && D<=8192 && count==1, "bad chart");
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
    cuts.resize(W+1);
    Int last=0;
    for (Int& x : cuts) {
        in >> x;
        check(in && last<x && x<=Q, "invalid ratio knot");
        last=x;
    }
    check(last==Q && (in>>ws).eof(), "bad chart end");
    ifstream f(fixed);
    table.resize(2*N*N*W);
    for (Row& row : table) {
        string line;
        check(bool(getline(f,line)), "short mask");
        istringstream pairs(line);
        while (!(pairs>>ws).eof()) {
            Point a,b;
            pairs >> a.x >> a.y >> b.x >> b.y;
            auto valid=[](Point q){return min(q.x,q.y)>=0 && max(q.x,q.y)<=D;};
            check(pairs && valid(a) && valid(b), "bad moving band");
            row.push_back({a,b});
        }
    }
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
// Convert from the denominator shape r to the tilt t. With R(r)=(1+rM)/(1+rm),
// t=2(R(r)/R(mid)-1)/(R(r)/R(mid)+1). Reflection negates this parameter.
Range divide_ranges(Range a,Range b) {
    check(a.lo>0 && a.lo<=a.hi && b.lo>0 && b.lo<=b.hi,"nonpositive factor");
    return {floor_q(Wide(a.lo)*Q,b.hi),ceil_q(Wide(a.hi)*Q,b.lo)};
}
Range distortion(const Side& s,Range r) {
    auto term=[&](Range m) {
        return Range{Q+floor_q(Wide(m.lo)*r.lo,Q),Q+ceil_q(Wide(m.hi)*r.hi,Q)};
    };
    return divide_ranges(term(s.M),term(s.m));
}
Range factor(const Side& s,Range r,bool reverse) {
    Range a=distortion(s,r), b=distortion(s,{s.mid,s.mid});
    return reverse ? divide_ranges(b,a) : divide_ranges(a,b);
}
void shapes() {
    for (Side& s:sides) {
        s.mid=(s.shape.lo+s.shape.hi)/2;
        // (1+rM)/(1+rm) is increasing. Evaluate each end separately.
        Int l=s.shape.lo, u=s.shape.hi;
        Range h{factor(s,{l,l},false).lo,factor(s,{u,u},false).hi};
        s.start=2*Q-ceil_q(Wide(4)*Q*Q,Q+h.lo);
        Int last=2*Q-floor_q(Wide(4)*Q*Q,Q+h.hi);
        s.step=ceil_q(last-s.start,S);
        check(-Q/8<=s.start && 0<s.step && parameter(s,S)<=Q/8,"large tilt");
    }
}

// Exact dyadic bounds for a chord point at one vertex of a shape box.
// For a child-oriented knot e/D the coordinate is
// (lo*(D-e) + hi*gamma*e) / ((D-e)+gamma*e), with positive gamma.
struct Map {
    Range l,h,gamma;
    Range width() const {return {h.lo-l.hi,h.hi-l.lo};}
    // A floating estimate saves integer divisions. A result from it is
    // accepted only after testing both consecutive multiples of den.
    static Int divide(Wide num,Int den) {
        Int q=Int(double(num)/double(den));
        Wide r=num-Wide(q)*den;
        return r>=0 && r<den ? q : floor_q(num,den);
    }
    Int at(int e,bool up) const {
        Int a=Q*(D-e), b=(up?gamma.hi:gamma.lo)*e;
        Int c=up?l.hi:l.lo, d=up?h.hi:h.lo;
        return divide(Wide(c)*a+Wide(d)*b+(up?a+b-1:0),a+b);
    }
};
// 2 + t(2*x-1) at both ends. Use signed floor/ceil for 2*t*x.
Range denom(Int t,Range x) {
    Wide a=Wide(2)*t*x.lo,b=Wide(2)*t*x.hi;
    if (b<a) swap(a,b);
    return {2*Q-t+(a<0?-ceil_q(-a,Q):floor_q(a,Q)),
            2*Q-t+(b<0?-floor_q(-b,Q):ceil_q(b,Q))};
}
Map move_axis(Range l,Range h,Range g,Int t) {
    auto position=[&](Range x) {
        if (x.lo==x.hi && (x.lo==0 || x.lo==Q)) return x;
        Range den=denom(t,x);
        return Range{floor_q(Wide(2*Q+t)*x.lo,den.hi),
                     min(Q,ceil_q(Wide(2*Q+t)*x.hi,den.lo))};
    };
    Range u=position(l),v=position(h);
    Range a=divide_ranges(denom(t,h),denom(t,l));
    Range b{floor_q(Wide(g.lo)*a.lo,Q),ceil_q(Wide(g.hi)*a.hi,Q)};
    check(0<=u.lo && u.lo<=u.hi && u.hi<v.lo && v.lo<=v.hi && v.hi<=Q &&
          Q/2<=b.lo && b.lo<=b.hi && b.hi<=2*Q,"invalid chord map");
    return {u,v,b};
}

struct Axis {
    int state,length,first,end,prev;
    Matrix f;
    bool at_min,at_max;
    vector<Map> points;
    double scale;
};
vector<vector<Axis>> tree;
double pitch;
void make_tree(int i) {
    const Side& s=sides[i];
    auto& a=tree[i];
    a.push_back({i,0,0,0,-1,{1,0,0,1},true,true,{},0});
    for (int u=0;u<int(a.size());u++) {
        const int n=a[u].length;
        const Matrix f=a[u].f;
        const bool odd=n&1;
        const Side& h=sides[a[u].state];
        Range l=a[u].at_min ? Range{0,0}:fraction(s,s.mid,image(f,odd?h.M:h.m));
        Range r=a[u].at_max ? Range{Q,Q}:fraction(s,s.mid,image(f,odd?h.m:h.M));
        // The new shape of the child's denominator at the parent's reference.
        Int p=f.a*s.mid+f.c*Q, q=f.b*s.mid+f.d*Q;
        Range z{floor_q(Wide(p)*Q,q),ceil_q(Wide(p)*Q,q)};
        Range g=n?factor(h,z,odd):Range{Q,Q};
        a[u].points.reserve(S+1);
        for (int t=0;t<=S;t++)
            a[u].points.push_back(move_axis(l,r,g,parameter(s,t)));
        a[u].scale=log(double(r.hi-l.lo)/Q)/pitch;
        if (n==min(8,depth)) continue;
        int first=1,last=3;
        while (h.next[first-1]<0) first++;
        while (h.next[last-1]<0) last--;
        a[u].first=int(a.size());
        for (int e=first;e<=last;e++) {
            int child=h.next[e-1];
            if (child<0) continue;
            bool low=a[u].at_min && e==(odd?first:last);
            bool high=a[u].at_max && e==(odd?last:first);
            a.push_back({child,n+1,0,0,u,{f.b,f.a+e*f.b,f.d,f.c+e*f.d},low,high,{},0});
        }
        a[u].end=int(a.size());
    }
}
Range span(const Map& a,const Map& b,Int step) {
    Range x=a.width(),y=b.width();
    Int low=min(x.lo,y.lo),high=max(x.hi,y.hi);
    if (a.l.lo+a.h.lo<Q && b.l.hi+b.h.hi>Q)
        high=min(Q,high+ceil_q(Wide(step)*step,15*Q));
    return {low,high};
}
// Locate the index of the first/last possible ratio bin. The initial
// estimate affects the number of comparisons only.
int locate(Int a,Int u,Int v,bool upper,int k) {
    auto below=[&](int j) {
        Wide left=Wide(a)*v, right;
        if (j<=0) right=Wide(cut(j))*u;
        else { left*=cut(-j); right=Wide(Q)*Q*u; }
        return left<right || (upper && left==right);
    };
    k=max(-W-1,min(W,k));
    while (k>=-W && below(k)) --k;
    while (k<W && !below(k+1)) ++k;
    return k;
}

struct Grid {
    int a,b;
    bool split() const { return b>a+1; }
    int mid() const {return (a+b)/2;}
};
struct Box { Grid x,y,k; };
// A vector gives the values of a multi-affine function at all eight
// vertices, with the low bit for the first tilt and the high bit for scale.
struct Surface {
    Int v[8];
    bool below(const Surface& b) const {
        for (int i=0;i<8;i++) if (v[i]>b.v[i]) return false;
        return true;
    }
    bool strictly_below(const Surface& b) const {
        for (int i=0;i<8;i++) if (v[i]>=b.v[i]) return false;
        return true;
    }
    void common(const Surface& b,bool end) {
        for (int i=0;i<8;i++) v[i]=end?min(v[i],b.v[i]):max(v[i],b.v[i]);
    }
    Surface restrict_to(int bit,bool right,bool up) const {
        Surface out=*this;
        for (int i=0;i<8;i++) if (!(i&bit)) {
            Int n=v[i]+v[i+bit];
            // Outward rounding also when the value is negative.
            Int half=n>=0?(n+up)/2:-((-n+!up)/2);
            out.v[right?i:i+bit]=half;
        }
        return out;
    }
};
struct Fragment { Surface l,h; int source; };
using Need=vector<Fragment>;
Int boxes=0,visited=0,given=0,retries=0,max_level=0;
struct Task {
    int i,j,k,sign;
    const Row& row;
    vector<Need> storage;
    Task(int g,int k,const Row& r):i(g/2/N),j(g/2%N),k(k),sign(g%2),row(r),storage(32){}

    struct Cell {
        Task& task;
        Box box;
        Need& need;
        Int low,high,dx,dy,pad;
        Cell(Task& t,Box b,int level):task(t),box(b),need(t.storage[level]) {
            Int a=cut(t.k),d=cut(t.k+1)-a;
            low=a+floor_q(Wide(d)*b.k.a,T);
            high=a+ceil_q(Wide(d)*b.k.b,T);
            dx=sides[t.i].step*(b.x.b-b.x.a);
            dy=sides[t.j].step*(b.y.b-b.y.a);
            // The second derivative in either tilt is at most 1/8.
            // Work with X + lambda Y. Lambda is at most one.
            pad=ceil_q(Wide(dx)*dx+Wide(dy)*dy,64*Q);
        }
        struct Pair {
            const Map &x0,&x1,&y0,&y1;
            bool opposite;
            Surface at(Point z,const Cell& c,bool up) const {
                auto eval=[&](const Map& g) {
                    return opposite?Q-g.at(D-z.y,!up):g.at(z.y,up);
                };
                return c.surface(x0.at(z.x,up),x1.at(z.x,up),eval(y0),eval(y1),up);
            }
        };
        Pair maps(const Axis& x,const Axis& y) const {
            return {x.points[box.x.a],x.points[box.x.b],
                    y.points[task.sign?box.y.b:box.y.a],y.points[task.sign?box.y.a:box.y.b],bool(task.sign)};
        }
        Surface surface(Int x0,Int x1,Int y0,Int y1,bool up) const {
            Surface z;
            Int delta=up?pad:-pad;
            for (int k=0;k<2;k++) {
                // Outward on the other endpoint of the scale subinterval too.
                Int a=cut(task.k),d=cut(task.k+1)-a;
                Int r=a+(d*(k?box.k.b:box.k.a)+(up?T-1:0))/T;
                for (int j=0;j<2;j++) {
                    Int y=Int((Wide(j?y1:y0)*r+(up?Q-1:0)) >> 40)+delta;
                    z.v[4*k+2*j]=x0+y;
                    z.v[4*k+2*j+1]=x1+y;
                }
            }
            return z;
        }
        void request(int index) {
            const auto& b=task.row[index];
            Pair m=maps(tree[task.i][0],tree[task.j][0]);
            need.push_back({m.at(b.a,*this,false),m.at(b.b,*this,true),index});
        }
        bool relevant(Int l,Int h) const {
            for (const auto& q:need)
                if (q.l.v[0]<=h && q.h.v[0]>=l) return true;
            return false;
        }
        void accept(const Surface& x,const Surface& y) {
            if (!x.below(y)) return;
            given++;
            for (int m=0;m<int(need.size());m++) {
                auto& z=need[m];
                if (z.l.v[0]>y.v[0] || z.h.v[0]<x.v[0]) continue;
                bool left=!x.below(z.l), right=!z.h.below(y);
                if (left && !x.below(z.h)) continue;
                if (right && !z.l.below(y)) continue;
                if (left && right) {
                    if (need.size()>2048 || y.below(z.l) || z.h.below(x)) continue;
                    Fragment tail{y,z.h,z.source};
                    z.h=x;
                    need.push_back(tail);
                } else if (left) z.h=x;
                else if (right) z.l=y;
                else { z=need.back(); need.pop_back(); --m; }
            }
        }
        // Choose one band for every possible child bin. The maximum of
        // lower surfaces at vertices is an upper bound on the maximum
        // throughout the box. The upper surfaces are treated dually.
        void donate(const Axis& x,const Axis& y,const Pair& m,int first,int last) {
            if (last-first>=32) return;
            const int sign=task.sign^((x.length+y.length)&1);
            auto get=[&](int k)->const Row& {
                int a=k<0?x.state*N+y.state:y.state*N+x.state;
                return table[(2*a+sign)*W+W+(k<0?k:-1-k)];
            };
            auto send=[&](int k,const Band& b,Surface& l,Surface& h) {
                bool flip=bool((x.length&1)^(k>=0 && sign));
                auto back=[&](Point p) {
                    if (k>=0) swap(p.x,p.y);
                    if (flip) p={D-p.x,D-p.y};
                    return p;
                };
                l=m.at(back(flip?b.b:b.a),*this,true);
                h=m.at(back(flip?b.a:b.b),*this,false);
            };
            if (first==last) {
                for (const auto& b:get(first)) {
                    Surface l,h;
                    send(first,b,l,h); accept(l,h);
                    if (need.empty()) break;
                }
                return;
            }
            int at[32]={};
            while (!need.empty()) {
                int advance=first;
                Int best=4*Q;
                Surface l{},h{};
                for (int k=first;k<=last;k++) {
                    int j=at[k-first];
                    const Row& r=get(k);
                    if (j>=int(r.size())) return;
                    if ((x.length&1)^(k>=0 && sign)) j=int(r.size())-1-j;
                    Surface a,b;
                    send(k,r[j],a,b);
                    if (k==first) l=a,h=b;
                    else l.common(a,false),h.common(b,true);
                    if (b.v[0]<best) best=b.v[0],advance=k;
                }
                accept(l,h);
                ++at[advance-first];
            }
        }
        void visit(int u,int v) {
            if (need.empty()) return;
            const Axis& x=tree[task.i][u];
            const Axis& y=tree[task.j][v];
            Pair p=maps(x,y);
            Int z0=task.sign?Q-p.y0.h.hi:p.y0.l.lo;
            Int z1=task.sign?Q-p.y0.l.lo:p.y0.h.hi;
            Int l=p.x0.l.lo+floor_q(Wide(low)*z0,Q)-pad;
            Int h=p.x0.h.hi+ceil_q(Wide(high)*z1,Q)+pad;
            if (!relevant(l,h)) return;
            visited++;
            Range a=span(p.x0,p.x1,dx);
            Range b=task.sign?span(p.y1,p.y0,dy):span(p.y0,p.y1,dy);
            int guess=task.k+int(y.scale-x.scale);
            int first=locate(low,a.hi,b.lo,false,guess);
            int last=locate(high,a.lo,b.hi,true,guess);
            if ((u||v) && first>=-W && last<W && first<=last) {
                donate(x,y,p,first,last);
                if (!relevant(l,h)) return;
            }
            if (x.length+y.length>=depth) return;
            if (last<W && (!v || Wide(Q)*p.x0.width().hi <
                            Wide(low)*tree[task.j][y.prev].points[task.sign?box.y.b:box.y.a].width().hi))
                for (int z=x.first;z<x.end;z++) visit(z,v);
            if (first>=-W && (!u || Wide(low)*p.y0.width().hi <=
                              Wide(Q)*tree[task.i][x.prev].points[box.x.a].width().hi))
                for (int z=y.first;z<y.end;z++) visit(u,z);
        }
    };
    bool proof(Box b,int level=0) {
        ++boxes;
        max_level=max(max_level,Int(level));
        Cell p(*this,b,level);
        if (level==0)
            for (int t=0;t<int(row.size());t++) p.request(t);
        p.visit(0,0);
        if (p.need.empty()) return true;
        // The bisection rule and move order affect completeness only.
        Wide ex=b.x.split()?Wide(Q)*p.dx:0;
        Wide ey=b.y.split()?Wide(p.low)*p.dy:0;
        Wide ek=b.k.split()?Wide(Q)*4*(p.high-p.low):0;
        Box a=b,c=b;
        int bit=0;
        if (ek>0 && ek>=max(ex,ey)) a.k.b=c.k.a=b.k.mid(),bit=4;
        else if (ex>0 && ex>=ey) a.x.b=c.x.a=b.x.mid(),bit=1;
        else if (ey>0) {
            if (sign) a.y.a=c.y.b=b.y.mid();
            else a.y.b=c.y.a=b.y.mid();
            bit=2;
        }
        if (!bit) {
            // Numerical slack inherited from an ancestor may exceed the
            // overlap. Recheck every affected original band on this box.
            ++retries;
            vector<int> ids;
            for (auto& t:p.need) ids.push_back(t.source);
            sort(ids.begin(),ids.end());
            ids.erase(unique(ids.begin(),ids.end()),ids.end());
            p.need.clear();
            for (int t:ids) p.request(t);
            p.visit(0,0);
            return all_of(p.need.begin(),p.need.end(),
                          [](const Fragment& f){return f.h.strictly_below(f.l);});
        }
        for (int right:{0,1}) {
            auto& next=storage[level+1];
            next.clear();
            for (const auto& q:p.need) {
                Surface l=q.l.restrict_to(bit,right,false),h=q.h.restrict_to(bit,right,true);
                if (!h.strictly_below(l)) next.push_back({l,h,q.source});
            }
            if (!next.empty() && !proof(right?c:a,level+1)) return false;
        }
        return true;
    }
};
int main(int argc,char** argv) try {
    check(argc==6,"usage: verify graph chords shape_parts ratio_parts total_depth");
    S=stoi(argv[3]); T=stoi(argv[4]); depth=stoi(argv[5]);
    check(S>=1 && S<=128 && !(S&(S-1)) && T>=1 && T<=256 &&
          !(T&(T-1)) && depth>=1 && depth<=16,"bad settings");
    load(argv[1],argv[2]);
    shapes();
    pitch=log(double(Q)/cuts[0])/W;
    tree.resize(N);
    for (int i=0;i<N;i++) make_tree(i);
    Int failed=0,cells=0,intervals=0;
    for (int id=0;id<int(table.size());id++) {
        const Row& row=table[id];
        if (row.empty()) continue;
        cells++;
        intervals+=row.size();
        Task q(id/W,id%W-W,row);
        if (!q.proof({{0,S},{0,S},{0,T}})) {
            if (++failed<=20) cerr<<"unproved "<<id<<"\n";
        }
    }
    cout<<"{\"cells\":"<<cells<<",\"intervals\":"<<intervals
        <<",\"boxes\":"<<boxes<<",\"nodes\":"<<visited<<",\"donors\":"<<given
        <<",\"retries\":"<<retries<<",\"max_level\":"<<max_level
        <<",\"failures\":"<<failed<<"}"<<endl;
    return failed||!cells?2:0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
