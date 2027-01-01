#define WIDTH_ESCAPE
// Fixed-table verifier for the width chart. All coverage tests are integer
// inequalities. The search order can affect running time and completeness.
#include <algorithm>
#include <gmpxx.h>
#include <map>
#include <set>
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
constexpr Int Q = Int(1) << 52;
struct Range { Int lo, hi; };
void check(bool ok, const char* msg) {
    if (!ok) throw runtime_error(msg);
}
Int floor_q(Wide a, Wide b) { return Int(a/b); }
Int ceil_q(Wide a, Wide b) { return Int((a+b-1)/b); }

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
int F=1;
vector<Side> sides;
vector<Row> table;
vector<int> owner;
vector<Int> cuts;
int ratioFactor=1;
Int cut(Int k) { Int i=Int(W)*T+k; Int j=i/ratioFactor, r=i%ratioFactor; if(!r)return cuts[j]; return cuts[j]+Wide(cuts[j+1]-cuts[j])*r/ratioFactor; }
Int shape(const Side& s, int i) {
    return s.shape.lo + Wide(s.shape.hi-s.shape.lo)*i/S;
}

void load(const char* graph, const char* fixed) {
    ifstream in(graph);
    Int unit;
    in >> N >> W >> D >> T >> unit;
    check(in && unit==Q && 1<=N && N<=100 && 1<=W && W<=600 &&
          1<=D && D<=8192 && 1<=T && T<=16384, "bad chart");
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
        Wide p=Wide(f.a)*v+Wide(f.b)*Q, q=Wide(f.c)*v+Wide(f.d)*Q;
        check(q>0,"image denominator overflow");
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
    string word;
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
            nodes.back().word=nodes[u].word+char('0'+k);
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
}

Segment lazySegmentAt(int i,const Axis& x,Int p) {
    const Side& s=sides[i]; const Side& h=sides[x.state];
    bool odd=x.length%2;
    Range l=image(x.f,odd?h.M:h.m), r=image(x.f,odd?h.m:h.M);
    Segment z{x.at_min ? Range{0,0} : fraction(s,p,l),
              x.at_max ? Range{Q,Q} : fraction(s,p,r)};
    check(0<=z.left.lo && z.left.lo<=z.left.hi &&
          z.left.hi<z.right.lo && z.right.lo<=z.right.hi &&
          z.right.hi<=Q, "axis too small");
    return z;
}

Segment lazySegment(int i,const Axis& x,int j) {return lazySegmentAt(i,x,shape(sides[i],j));}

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
    using X=mpz_class; X l=X(a)*v, r=X(Q)*u;
    if (k<=0) r=X(cut(Int(k)*(T/F)))*u;
    else { l*=cut(-Int(k)*(T/F)); r*=Q; }
    return l<r || (equal && l==r);
}
int locate(Int a,Int u,Int v,bool upper) {
    int lo=-W*F-1,hi=W*F+1;
    while (lo+1<hi) {
        int k=lo+(hi-lo)/2;
        if (below(a,u,v,k,upper)) hi=k;
        else lo=k;
    }
    // lower: largest cut <= ratio; upper: first cut >= ratio minus one
    return lo;
}
struct Param {
    Int a,b;
    bool can_split() const { return b-a>1; }
};
struct Box { Param x,y,k; };
// Outward dyadic hull of the exact rooted cylinder intersections. Only
// invoked on small boxes. The exact Lean trim is recomputed independently.
Range rootedRange(int st,Param p){
    Int lo=shape(sides[st],p.a),hi=shape(sides[st],p.b);
    Range out{Q+1,-1};
    auto image=[](Matrix f,Int n,Int d){return pair<Int,Int>{f.a*n+f.b*d,f.c*n+f.d*d};};
    auto lt=[](pair<Int,Int> a,pair<Int,Int> b){return Wide(a.first)*b.second<Wide(b.first)*a.second;};
    auto enclose=[&](pair<Int,Int>a,pair<Int,Int>b)->Range{
        if(lt(b,a))swap(a,b);
        if(Wide(hi)*a.second<Wide(Q)*a.first || Wide(Q)*b.first<Wide(lo)*b.second)return {Q+1,-1};
        return {max(lo,floor_q(Wide(a.first)*Q,a.second)),min(hi,ceil_q(Wide(b.first)*Q,b.second))};
    };
    auto add=[&](Range v){if(v.lo<=v.hi){out.lo=min(out.lo,v.lo);out.hi=max(out.hi,v.hi);}};
    auto rec=[&](auto&&self,Matrix f,int n)->void{
        Range v=enclose(image(f,5,19),image(f,4,5));
        if(v.lo>v.hi || (out.lo<=v.lo && v.hi<=out.hi))return;
        if(n==0){add(v);return;}
        auto s1=image(f,8,13),s2=image(f,10,13);add(enclose(s1,s1));add(enclose(s2,s2));
        for(int k:{1,3,2})self(self,Matrix{f.b,f.a+k*f.b,f.d,f.c+k*f.d},n-1);
    };
    rec(rec,Matrix{1,0,0,1},20);return out;
}


Range stateRange(int st,Range box){
    Int lo=box.lo,hi=box.hi;Range out{Q+1,-1};
    if(lo>hi)return out;
    using Mask=uint64_t;Mask init=0;
    for(int t=0;t<N;t++)if(t==st||sides[t].partial==st)init|=Mask(1)<<t;
    auto image=[](Matrix f,Int n,Int d){return pair<Int,Int>{f.a*n+f.b*d,f.c*n+f.d*d};};
    auto lt=[](pair<Int,Int> a,pair<Int,Int> b){return Wide(a.first)*b.second<Wide(b.first)*a.second;};
    auto enclose=[&](pair<Int,Int>a,pair<Int,Int>b)->Range{
        if(lt(b,a))swap(a,b);
        if(Wide(hi)*a.second<Wide(Q)*a.first || Wide(Q)*b.first<Wide(lo)*b.second)return {Q+1,-1};
        return {max(lo,floor_q(Wide(a.first)*Q,a.second)),min(hi,ceil_q(Wide(b.first)*Q,b.second))};
    };
    auto add=[&](Range v){if(v.lo<=v.hi){out.lo=min(out.lo,v.lo);out.hi=max(out.hi,v.hi);}};
    auto rec=[&](auto&&self,Matrix f,int n,Mask possible)->void{
        if(!possible)return;
        Range v=enclose(image(f,0,1),image(f,1,1));
        if(v.lo>v.hi || (out.lo<=v.lo && v.hi<=out.hi))return;
        if(n==0){add(v);return;}
        auto z=image(f,0,1);add(enclose(z,z));
        for(int k:{1,3,2}){
            Mask pred=0;
            for(int a=0;a<N;a++){int b=sides[a].next[k-1];if(b>=0&&(possible&(Mask(1)<<b)))pred|=Mask(1)<<a;}
            self(self,Matrix{f.b,f.a+k*f.b,f.d,f.c+k*f.d},n-1,pred);
        }
    };
    rec(rec,Matrix{1,0,0,1},20,init);return out;
}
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
Row escape_row(int id,int bin,const Axis& x,const Axis& y);
#endif

struct Query {
    int i,j,sign;
    Box box;
    Int low,high;
    Pieces need;
    Range tx{},ty{};bool trimMode=false;
    set<pair<int,int>> visited;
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
        int parity=sign^((x.length+y.length)&1);
        auto lookup=[&](int k) {
            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            return owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
        };
        auto flip=[&](int k) {return bool((x.length%2)^(parity && k>=0));};
        auto donor=[&](int a,int b){
            Int l=project(knot(x1,a,true),knot(y1,a,true),true);
            Int h=project(knot(x0,b,false),knot(y0,b,false),false);
            bool useful=any_of(need.begin(),need.end(),[&](Range p){
                return max(p.lo,l)<min(p.hi,h);
            });
            if(useful) {
                cout<<(trimMode?"K ":"D ")<<(x.word.empty()?"-":x.word)<<" "<<(y.word.empty()?"-":y.word)
                    <<" "<<x.state<<" "<<y.state<<" "<<first<<" "<<last
                    <<" "<<a<<" "<<b<<" "<<l<<" "<<h<<"\n";
            }
            erase_part(need,l,h);
            offered++;
        };
        auto intersect_rows=[&](auto&& self,int k,int a,int b)->void {
            if (need.empty()) return;
            if (k>last) { donor(a,b); return; }
            int id=lookup(k), next=k+1;
            while (next<=last && (next<0)==(k<0) && lookup(next)==id) next++;
#ifdef WIDTH_ESCAPE
            const auto& available=escape_row(id,k,x,y);
            for (auto [l,h]:available) {
#else
            for (auto [l,h]:table[id]) {
#endif
                if (flip(k)) { int tmp=l; l=D-h; h=D-tmp; }
                int start=max(l,a), end=min(h,b);
                if (start<end) self(self,next,start,end);
            }
        };
        intersect_rows(intersect_rows,first,0,D);
    }
    // Traversal and early returns only omit possible moves.
    void visit(int u,int v) {
        if (need.empty() || !visited.emplace(u,v).second) return;
        const Axis& x=tree[i][u];
        const Axis& y=tree[j][v];
        Segment x0=lazySegmentAt(i,x,tx.lo), x1=lazySegmentAt(i,x,tx.hi);
        Segment y0=lazySegmentAt(j,y,ty.lo), y1=lazySegmentAt(j,y,ty.hi);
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
        Range w=span(x0,x1,tx.hi-tx.lo);
        Range t=span(y0,y1,ty.hi-ty.lo);
        int first=locate(low,w.hi,t.lo,false);
        int last=locate(high,w.lo,t.hi,true);
        if ((u||v) && -W*F<=first && first<=last && last<W*F && last-first<256) {
            donate(first,last,x,y,x0,x1,z0,z1);
            if (!relevant()) return;
        }
        auto restricted=[&](const Axis& a,const Axis& b) {
            Segment l0=lazySegmentAt(i,a,tx.lo),l1=lazySegmentAt(i,a,tx.hi);
            Segment r0=lazySegmentAt(j,b,ty.lo),r1=lazySegmentAt(j,b,ty.hi);
            Segment v0=sign?r1.reflect():r0, v1=sign?r0.reflect():r1;
            Int lo=project(D*l1.left.hi,D*v1.left.hi,true);
            Int hi=project(D*l0.right.lo,D*v0.right.lo,false);
            if (none_of(need.begin(),need.end(),[&](Range p){return p.hi>lo && p.lo<hi;}))
                return;
            tested++;
            Range w=span(l0,l1,tx.hi-tx.lo);
            Range t=span(r0,r1,ty.hi-ty.lo);
            int start=locate(low,w.hi,t.lo,false);
            int end=locate(high,w.lo,t.hi,true);
            if (-W*F<=start && start<=end && end<W*F && end-start<256)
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
        if (last<W*F) {
            for (int a=x.first;a<x.end;a++) visit(a,v);
        }
        if (first>=-W*F) {
            for (int b=y.first;b<y.end;b++) visit(u,b);
        }
    }
    struct Candidate { int first,last,dl,dr,bl,bh; string wl,wr; Int A,B,C,E; };
    bool candidate(Candidate &out,const string &wl, int dl, const string &wr, int dr,int bl,int bh) {
        for (const Axis &x:tree[i]) if(x.word==wl && x.state==dl)
          for (const Axis &y:tree[j]) if(y.word==wr && y.state==dr) {
            Segment x0=lazySegmentAt(i,x,tx.lo),x1=lazySegmentAt(i,x,tx.hi);
            Segment y0=lazySegmentAt(j,y,ty.lo),y1=lazySegmentAt(j,y,ty.hi);
            Segment z0=sign?y1.reflect():y0,z1=sign?y0.reflect():y1;
            Range w=span(x0,x1,tx.hi-tx.lo);
            Range t=span(y0,y1,ty.hi-ty.lo);
            int first=locate(low,w.hi,t.lo,false),last=locate(high,w.lo,t.hi,true);
            if (!(-W*F<=first && first<=last && last<W*F && last-first<256)) continue;
            int parity=sign^((x.length+y.length)&1);
            bool ok=true;
            for(int k=first;k<=last;k++){
              int ab=k<0?x.state*N+y.state:y.state*N+x.state;
              int id=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
              bool flip=bool((x.length%2)^(parity && k>=0));
              Row available=escape_row(id,k,x,y);
              int aa=flip?D-bh:bl,bb=flip?D-bl:bh;
              if(none_of(available.begin(),available.end(),[&](Band b){return b.a<=aa&&bb<=b.b;})){ok=false;break;}
            }
            if(ok){
              out={first,last,dl,dr,bl,bh,wl,wr,
                knot(x1,bl,true),knot(z1,bl,true),
                knot(x0,bh,false),knot(z0,bh,false)};
              return true;
            }
          }
        return false;
    }
    void movingPair() {
        if(need.empty() || i!=31 || j!=5 || sign!=0)return;
        Candidate d,e;
        if(!candidate(d,"13211311",34,"1323123",30,8,64) ||
           !candidate(e,"13221331",32,"133211",40,7,75))return;
        if(Wide(Q)*(d.C-e.A)+Wide(low)*(d.E-e.B)<0 ||
           Wide(Q)*(d.C-e.A)+Wide(high)*(d.E-e.B)<0)return;
        Int l=project(d.A,d.B,true),h=project(e.C,e.E,false);
        if(l>=h||none_of(need.begin(),need.end(),[&](Range z){return max(l,z.lo)<min(h,z.hi);}))return;
        cout<<(trimMode?"L ":"P ")<<d.wl<<" "<<d.wr<<" "<<d.dl<<" "<<d.dr<<" "<<d.first<<" "<<d.last<<" "<<d.bl<<" "<<d.bh
          <<" "<<e.wl<<" "<<e.wr<<" "<<e.dl<<" "<<e.dr<<" "<<e.first<<" "<<e.last<<" "<<e.bl<<" "<<e.bh
          <<" "<<l<<" "<<h<<"\n";
        erase_part(need,l,h);offered++;
    }
    bool proof(int level) {
        calls++;
        peak=max(peak,Int(level));
        low=cut(box.k.a); high=cut(box.k.b);
        cout<<"B "<<i<<" "<<j<<" "<<sign<<" "<<box.x.a<<" "<<box.x.b
            <<" "<<box.y.a<<" "<<box.y.b<<" "<<box.k.a<<" "<<box.k.b;
        for(auto p:need) cout<<" "<<p.lo<<" "<<p.hi;
        cout<<"\n";
        auto dead=[&](int st,Param p){
            Int lo=shape(sides[st],p.a),hi=shape(sides[st],p.b);
            auto image=[&](Matrix f,Int n,Int d){return pair<Int,Int>{f.a*n+f.b*d,f.c*n+f.d*d};};
            auto lt=[](pair<Int,Int> a,pair<Int,Int> b){return Wide(a.first)*b.second<Wide(b.first)*a.second;};
            auto outside=[&](pair<Int,Int> a,pair<Int,Int>b){
                if(lt(b,a))swap(a,b);
                return Wide(hi)*a.second<Wide(Q)*a.first ||
                    Wide(Q)*b.first<Wide(lo)*b.second;
            };
            auto rec=[&](auto&&self,Matrix f,int n)->bool{
                if(outside(image(f,5,19),image(f,4,5)))return true;
                if(n==0)return false;
                auto s1=image(f,8,13),s2=image(f,10,13);
                if(!outside(s1,s1)||!outside(s2,s2))return false;
                for(int k=1;k<=3;k++)
                    if(!self(self,Matrix{f.b,f.a+k*f.b,f.d,f.c+k*f.d},n-1))return false;
                return true;
            };
            return rec(rec,Matrix{1,0,0,1},20);
        };
        auto stateDead=[&](int st,Param p){
            Int lo=shape(sides[st],p.a),hi=shape(sides[st],p.b);
            using Mask=uint64_t;
            Mask init=0;
            for(int t=0;t<N;t++)if(t==st||sides[t].partial==st)init|=Mask(1)<<t;
            auto image=[&](Matrix f,Int n,Int d){return pair<Int,Int>{f.a*n+f.b*d,f.c*n+f.d*d};};
            auto lt=[](pair<Int,Int> a,pair<Int,Int> b){return Wide(a.first)*b.second<Wide(b.first)*a.second;};
            auto outside=[&](pair<Int,Int> a,pair<Int,Int>b){
                if(lt(b,a))swap(a,b);
                return Wide(hi)*a.second<Wide(Q)*a.first ||
                    Wide(Q)*b.first<Wide(lo)*b.second;
            };
            auto rec=[&](auto&&self,Matrix f,int n,Mask possible)->bool{
                if(!possible||outside(image(f,0,1),image(f,1,1)))return true;
                if(n==0)return false;
                auto z=image(f,0,1);if(!outside(z,z))return false;
                for(int k=1;k<=3;k++){
                    Mask pred=0;
                    for(int a=0;a<N;a++){int b=sides[a].next[k-1];if(b>=0&&(possible&(Mask(1)<<b)))pred|=Mask(1)<<a;}
                    if(!self(self,Matrix{f.b,f.a+k*f.b,f.d,f.c+k*f.d},n-1,pred))return false;
                }
                return true;
            };
            return rec(rec,Matrix{1,0,0,1},20,init);
        };
        if(stateDead(i,box.x)||stateDead(j,box.y)){
            for(auto z:need)cout<<"V "<<z.lo<<" "<<z.hi<<"\n";
            cout<<"E\n";return true;
        }
        if(dead(i,box.x)||dead(j,box.y)){
            for(auto z:need)cout<<"U "<<z.lo<<" "<<z.hi<<"\n";
            cout<<"E\n";return true;
        }
        tx={shape(sides[i],box.x.a),shape(sides[i],box.x.b)};
        ty={shape(sides[j],box.y.a),shape(sides[j],box.y.b)};
        visit(0,0);movingPair();
        if(!need.empty() && tx.hi-tx.lo<=Q/1000000 && ty.hi-ty.lo<=Q/1000000){
            tx=stateRange(i,rootedRange(i,box.x));ty=stateRange(j,rootedRange(j,box.y));
            if(tx.lo>tx.hi||ty.lo>ty.hi){
                for(auto z:need)cout<<"W "<<z.lo<<" "<<z.hi<<"\n";
                cout<<"E\n";return true;
            }
            trimMode=true;visited.clear();visit(0,0);movingPair();
        }
        if (need.empty()){ cout<<"E\n"; return true; }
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
        else { cerr<<"FAILED_LEAF "<<i<<" "<<j<<" "<<sign<<" "<<box.x.a<<" "<<box.x.b<<" "<<box.y.a<<" "<<box.y.b<<" "<<box.k.a<<" "<<box.k.b; for(auto z:need)cerr<<" "<<z.lo<<" "<<z.hi; cerr<<"\n"; return false; }
        Query l{i,j,sign,left,0,0,need}, r{i,j,sign,right,0,0,need};
        cout<<"S\n";
        return l.proof(level+1) && r.proof(level+1);
    }
};


static int rank_level,isrc,jsrc;
static vector<vector<Row>> cumulative;
static vector<Row> target;
struct Progress { int follow, charge; };
vector<vector<Progress>> P;

int digit(int i) {
    static constexpr int M[42]={0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 0, 10, 8, 0, 2, 12, 2, 4, 2, 2, 4, 2, 2, 4, 2, 0, 8, 4, 0, 0, 8, 0, 0, 8, 12, 8};
    return M[i];
}

void inittrack() {
    P.resize(N);
    for(int i=0;i<N;i++) {
        P[i].resize(tree[i].size());
        if(!digit(i)) continue;
        for(size_t u=0;u<tree[i].size();u++) {
            auto& x=tree[i][u];
            // Decode word from matrix by using parent labels.
            int v=u,k=x.length;
            string w(k,0);
            for(int a=k-1;a>=0;--a) {
                int p=tree[i][v].prev;
                const auto &f=tree[i][v].f, &g=tree[i][p].f;
                int d=(f.d-g.c)/g.d;
                check(1<=d&&d<=3&&g.d*d+g.c==f.d,"matrix digit");
                w[a]=char('0'+d);
                v=p;
            }
            int j=i,l=0;
            for(;l<k&&(digit(j)&(1<<(w[l]-'0')));++l) {
                j=sides[j].next[w[l]-'1'];
                check(j>=0&&digit(j),"bad monitor");
            }
            bool follow=false;
            if(l==k){
                for(int d=1;d<=3;d++) if((digit(j)&(1<<d)) && sides[x.state].next[d-1]>=0){
                    follow=true;
                    check(digit(x.state)&(1<<d),"inconsistent partial");
                }
            }
            P[i][u]={l,follow?max(1,l):0};
        }
    }
}
struct MarkFlag { int z,side,s,origin; string word; };
vector<vector<MarkFlag>> markFlags;
map<pair<int,int>,set<pair<int,string>>> protectedJobs;
static void load_direct_flags(const char* path) {
 check(path&&*path,"DIRECT_FLAGS");
 ifstream f(path);check(bool(f),"flag input");
 for(int i=0;i<N;i++){int m;check(bool(f>>m)&&m==digit(i),"monitor header");}
 markFlags.resize(table.size());
 int id,z,side,s,origin,n=0;string w;
 while(f>>id>>z>>side>>s>>origin>>w){
  check(0<=id&&id<int(table.size())&&0<=z&&z<D&&0<=side&&side<=1&&0<=s&&s<=6,"flag identity");
  if(w=="-")w.clear();
  markFlags[id].push_back({z,side,s,origin,w});++n;
 }
 check(f.eof()&&n==106158,"flag count");
 if(const char* path=getenv("DIRECT_PROTECTED")){
  ifstream f(path);int i,z,n;int total=0;
  while(f>>i>>z>>n){check(n>0,"protected job");auto &ps=protectedJobs[{i,z}];check(ps.empty(),"duplicate protected job");
   for(int k=0;k<n;k++){int b;string w;check(bool(f>>b>>w)&&!w.empty(),"protected duty");ps.insert({b,w});}
   ++total;
  }
  check(f.eof()&&(total==4487||total==4495||total==4498),"protected bank count");
 }
}
static bool fires(const MarkFlag& f,int bin,const Axis& x,const Axis& y) {
 if(!f.s)return true;
 bool side=f.side^(bin>=0);
 const string &w=side?y.word:x.word;
 if(int(w.size())<=f.s||w.substr(w.size()-f.s)!=f.word.substr(0,f.s))return false;
 int i=side?jsrc:isrc;
 for(size_t k=0;k<w.size()-f.s;k++){i=sides[i].next[w[k]-'1'];check(i>=0,"legal axis prefix");}
 return i==f.origin;
}
bool terminal_safe(int src,const string &w){
 int i=src;
 for(size_t k=0;k<w.size();k++){
  if(k>0 && w.size()-k>2){
   int j=i;bool active=true;
   for(size_t a=k;a<w.size();a++){
    int d=w[a]-'0';if(!(digit(j)&(1<<d))){active=false;break;}
    j=sides[j].next[d-1];check(j>=0,"terminal active path");
   }
   if(active)return false;
  }
  i=sides[i].next[w[k]-'1'];check(i>=0,"legal terminal word");
 }
 return true;
}
Row escape_row(int id,int bin,const Axis& x,const Axis& y){
 if(x.length+y.length>8&&(!terminal_safe(isrc,x.word)||!terminal_safe(jsrc,y.word)))return {};
 const auto &a=P[isrc][&x-tree[isrc].data()], &b=P[jsrc][&y-tree[jsrc].data()];
 if(max(a.follow,b.follow)>=rank_level) return {};
 int cost=max(a.charge,b.charge);
 const Row *base;
 if(!cost)base=&table[id];
 else { if(rank_level-cost<=0)return {}; base=&cumulative.at(rank_level-cost).at(id); }
 if(markFlags[id].empty()) return *base;
 array<bool,208> banned{};
 for(const auto &f:markFlags[id])if(fires(f,bin,x,y)){
  auto it=protectedJobs.find({id,f.z});
  if(f.word.empty()||it==protectedJobs.end()||!it->second.count({f.side,f.word.substr(f.s)}))banned[f.z]=true;
 }
 Row out;
 for(auto [l,h]:*base){
  int a=l;
  while(a<h){while(a<h&&banned[a])++a;int b=a;while(b<h&&!banned[b])++b;if(a<b)out.push_back({a,b});a=b;}
 }
 return out;
}
static void merge_into(Row& r,const Row& add){
 Row both=r;both.insert(both.end(),add.begin(),add.end());
 sort(both.begin(),both.end(),[](Band a,Band b){return a.a<b.a;});
 r.clear();
 for(auto z:both){
  if(!r.empty()&&z.a<=r.back().b)r.back().b=max(r.back().b,z.b);
  else r.push_back(z);
 }
}
static void loadFirst(const char* p){
 ifstream f(p);check(bool(f),"first rank file");
 cumulative.resize(rank_level); target.resize(table.size());
 vector<Row> cur(table.size());
 string line; int prev_rank=0,prev_id=-1,actual=1;
 while(getline(f,line)){
  istringstream in(line);int rank,id,a,b;
  check(bool(in>>rank>>id)&&1<=rank&&rank<=19&&0<=id&&id<int(table.size()),"first rank identity");
  check(rank>prev_rank||(rank==prev_rank&&id>prev_id),"first rank order");
  prev_rank=rank;prev_id=id;
  if(rank>rank_level)break;
  while(actual<rank){if(actual>=rank_level-8)cumulative.at(actual)=cur;actual++;}
  Row r;
  while(in>>a>>b){
   check(0<=a&&a<b&&b<=D&&(r.empty()||r.back().b<a),"first band");
   check(any_of(table[id].begin(),table[id].end(),[&](Band z){return z.a<=a&&b<=z.b;}),"first band outside ordinary row");
   r.push_back({a,b});
  }
  check(in.eof()&&!r.empty(),"first rank parse");
  if(rank==rank_level)target[id]=move(r);
  else merge_into(cur[id],r);
 }
 while(actual<rank_level){if(actual>=rank_level-8)cumulative.at(actual)=cur;actual++;}
}
#ifndef WIDTH_AS_LIBRARY
int main(int argc,char** argv) try {
 check(argc==8,"usage chart rows shape_parts max_digits local_requests first19 rank");
 S=stoi(argv[3]);depth=stoi(argv[4]);
 check(16<=S&&S<=268435456&&1<=depth&&depth<=8,"mesh");
 load(argv[1],argv[2]); if(const char* f=getenv("RATIO_FACTOR")){ratioFactor=stoi(f);check(1<=ratioFactor&&ratioFactor<=1048576,"ratio factor");T*=ratioFactor;} load_direct_flags(getenv("DIRECT_FLAGS"));rank_level=stoi(argv[7]);if(rank_level!=19)loadFirst(argv[6]);
 tree.resize(N);
 struct Req{int key,id;Box box;Pieces need;};
 vector<Req> requests;set<int> needed;
 ifstream f(argv[5]);int key,id,xa,xb,ya,yb,n;Int ka,kb;
 while(f>>key>>id>>xa>>xb>>ya>>yb>>ka>>kb>>n){
  Req c{key,id,{{xa,xb},{ya,yb},{ka,kb}},{}};
  check(0<=xa&&xa<xb&&xb<=S&&0<=ya&&ya<yb&&yb<=S&&ka<kb&&n>0,"local box");
  for(int i=0;i<n;i++){Int a,b;check(bool(f>>a>>b)&&a<b,"local need");c.need.push_back({a,b});}
  requests.push_back(c);int g=id/W;needed.insert(g/2/N);needed.insert(g/2%N);if(rank_level==19)check(!digit(g/2/N)&&!digit(g/2%N),"ordinary source");
 }
 check(f.eof()&&!requests.empty(),"request parse");
 for(int i:needed)make_tree(i);inittrack();depth=2*depth;
 int pass=0;
 for(auto &c:requests){int g=c.id/W;isrc=g/2/N;jsrc=g/2%N;
  Query q{isrc,jsrc,g%2,c.box,0,0,c.need};
  ostringstream capture;auto old=cout.rdbuf(capture.rdbuf());
  bool ok=q.proof(0);cout.rdbuf(old);
  if(ok){cout<<"G "<<c.key<<"\n"<<capture.str();pass++;}
  else cerr<<"unproved local "<<c.key<<" row "<<c.id<<" box "<<c.box.x.a<<" "<<c.box.x.b<<" "<<c.box.y.a<<" "<<c.box.y.b<<" "<<c.box.k.a<<" "<<c.box.k.b<<"\n";
 }
 cerr<<"local accepted "<<pass<<"/"<<requests.size()<<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<"\n";
 return pass==(int)requests.size()?0:2;
} catch (const exception& e) {
    cerr << e.what() << "\n";
    return 1;
}
#endif
