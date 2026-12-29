// Derived from ../2026-12-28-escape/check.cpp. Keep the ordinary policy
// and strengthen a single path when its specified past is present.
// Conditional exclusions are checked on both new and old landing paths.
// Same costs as ../branch/branch.cpp, with an additional scan of the
// interior of each hand.  All height, width and ratio tests are integer.
#define WIDTH_AS_LIBRARY
#define WIDTH_ESCAPE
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
int F=1;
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
    if (k<=0) r=Wide(cut(k*(T/F)))*u;
    else { l*=cut(-k*(T/F)); r*=Q; }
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

Int knot_at(Segment,Int,bool);
extern vector<unsigned char> subdivided;
void trim(int,int,const Axis&,const Axis&,Pieces&);
#ifdef WIDTH_ESCAPE
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y);
#endif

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
        int parity=sign^((x.length+y.length)&1);
        auto lookup=[&](int k) {
            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            return owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
        };
        auto flip=[&](int k) {return bool((x.length%2)^(parity && k>=0));};
        auto donor=[&](Int a,Int b){
            Int l=project(knot_at(x1,a,true),knot_at(y1,a,true),true);
            Int h=project(knot_at(x0,b,false),knot_at(y0,b,false),false);
            erase_part(need,l,h);
            offered++;
        };
        auto intersect_rows=[&](auto&& self,int k,Int a,Int b)->void {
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
                auto donate_piece=[&](Int u,Int v) {
                    if(flip(k)) { Int t=u; u=D*Q-v; v=D*Q-t; }
                    Int start=max(u,a), end=min(v,b);
                    if(start<end) self(self,next,start,end);
                };
                if(!subdivided[id]) donate_piece(l*Q,h*Q);
                else {
                    Pieces remain{{l*Q,h*Q}};
                    trim(id,k,x,y,remain);
                    for(auto [u,v]:remain) donate_piece(u,v);
                }
            }
        };
        intersect_rows(intersect_rows,first,0,D*Q);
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
        if ((u||v) && -W*F<=first && first<=last && last<W*F && last-first<256) {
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
        if (last<W*F && (!v || Wide(Q)*x0.width().hi <
                        Wide(low)*tree[j][y.prev].segments[box.y.a].width().hi)) {
            for (int a=x.first;a<x.end;a++) visit(a,v);
        }
        if (first>=-W*F && (!u || Wide(low)*y0.width().hi <=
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

#include <map>

using Atom = unsigned char;
vector<array<Atom,208>> R;
vector<int> complete;
struct Progress { int follow, charge; };
struct Path {
    int src,u; long long tail;
    const Axis &x() const {return tree[src][u];}
    int length() const {return x().length;}
    Progress start() const;
    Range width() const;
};
vector<int> mask;
int digit(int i) { return mask.at(i); }
vector<vector<string>> word;
vector<vector<long long>> tails;
vector<vector<Range>> widths;
vector<vector<Progress>> P;
vector<vector<vector<Path>>> into;
Progress Path::start() const {return P[src][u];}
Range Path::width() const {return widths[src][u];}

// Unmonitored rows never have a positive charge. On monitored rows,
// R=0 means absent. With the early layers all positive ranks are exact.
// Otherwise R=5 means an unknown rank in [1,5], R>5 is exact.
void prep(const char *g,const char *b,const char *r,const char *early=nullptr) {
    S=16; depth=8; load(g,b);
    check(N==42 && D==208 && W==419 && T==64 && F==1,"need hazel");
    mask.resize(N);
    for(auto &v:mask) check(bool(cin>>v) && v>=0 && (v&14)==v,"mask");
    tree.resize(N); word.resize(N); P.resize(N); tails.resize(N);
    widths.resize(N); into.resize(N,vector<vector<Path>>(9));
    for(int i=0;i<N;i++) {
        make_tree(i);
        for(int u=0;u<int(tree[i].size());u++) {
            const auto &x=tree[i][u];
            string w;
            if(x.length) {
                const auto &h=tree[i][x.prev].f;
                int d=(x.f.d-h.c)/h.d;
                check(1<=d && d<=3 && h.d*d+h.c==x.f.d,"matrix digit");
                w=word[i][x.prev]+char('0'+d);
            }
            check(int(w.size())==x.length,"word length");
            int l=0,t=i,a=0;
            for(int j=0;j<x.length;j++) {
                int d=w[j]-'0';
                if(digit(t)&(1<<d)) {
                    if(j==l) ++l;
                    ++a;
                } else a=0;
                t=sides[t].next[d-1];
                check(t>=0,"bad path");
            }
            check(x.state==t || x.state==sides[t].partial,"landing");
            bool follow=false;
            if(l==x.length) {
                for(int d=1;d<=3;d++) if((digit(t)&(1<<d)) && sides[x.state].next[d-1]>=0) {
                    check(digit(x.state)&(1<<d),"partial");
                    follow=true;
                }
            }
            int p=max(0,min(x.length-1,a));
            P[i].push_back({l,follow?max(1,l):0});
            tails[i].push_back(p);
            into[x.state][x.length].push_back({i,u,p});
            word[i].push_back(w);
            widths[i].push_back(span(x.segments[0],x.segments[S],sides[i].shape.hi-sides[i].shape.lo));
        }
    }
    R.resize(table.size());
    for(int i=0;i<int(table.size());++i)
        for(auto [a,b]:table[i]) fill(R[i].begin()+a,R[i].begin()+b,early?1:5);
    for(auto file:{early,r}) {
        if(!file) continue;
        ifstream f(file);
        check(bool(f),"missing residuals");
        string line;
        while(getline(f,line)) {
            int p,id,l,h; istringstream a(line);
            check(bool(a>>p>>id) && 0<=id && id<int(table.size()),"residual");
            check(file==early ? 1<=p && p<5 : 5<=p && p<19,"phase");
            while(!(a>>ws).eof()) {
                check(bool(a>>l>>h) && 0<=l && l<h && h<=D,"residual band");
                for(int z=l;z<h;z++) {
                    check(R[id][z]==p,"missing level");
                    R[id][z]=p+1;
                }
            }
        }
        check(f.eof(),"reading residuals");
    }
    complete.resize(table.size());
    for(int id=0;id<int(table.size());id++)
        complete[id]=*max_element(R[id].begin(),R[id].end());
}

Int total=0, work=0, requests=0, boxes=0, invs=0,pairc=0;
// Optional proof for a remaining part of a single original donation.
// Only ../local/local.cpp enables it. All earlier runs leave this null.
using LocalProof=bool (*)(const Path&,const Path&,int,int,const Query&,
                         Range,Range,Segment,Segment,Segment,Segment);
LocalProof local_proof=nullptr;
// Overestimate the original donation on a shape/ratio box.
// New offers at this box are instead rounded inward by Query.
struct Test {
    Path x,y;
    int b,z;
    Range target;
    int hit=0;
    bool solve(Query q){
      ++hit;
      ++boxes;
      q.low=cut(q.box.k.a);
      q.high=cut(q.box.k.b);
      auto x0=x.x().segments[q.box.x.a],x1=x.x().segments[q.box.x.b];
      auto y0=y.x().segments[q.box.y.a],y1=y.x().segments[q.box.y.b];
      Range w=span(x0,x1,shape(sides[q.i],q.box.x.b)-shape(sides[q.i],q.box.x.a));
      Range t=span(y0,y1,shape(sides[q.j],q.box.y.b)-shape(sides[q.j],q.box.y.a));
      if(b<locate(q.low,w.hi,t.lo,true)||b>locate(q.high,w.lo,t.hi,false))return true;
      if(q.sign){swap(y0,y1);y0=y0.reflect();y1=y1.reflect();}
      Int l=q.project(knot_at(x0,target.lo,false),knot_at(y0,target.lo,false),false);
      Int h=q.project(knot_at(x1,target.hi,true),knot_at(y1,target.hi,true),true);
      check(0<=l && l<h && h<=D*Q,"donor space");
      erase_part(q.need,0,l);
      erase_part(q.need,h,D*Q);
      if(q.need.empty())return true;
      ++work;
      q.visit(0,0);
      if(q.need.empty())return true;
      auto left=q.box,right=q.box;
      auto extent=[](int i,Param p){
          return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
      };
      Wide dx=Wide(Q)*extent(q.i,q.box.x);
      Wide dy=Wide(q.low)*extent(q.j,q.box.y);
      Wide dk=q.box.k.can_split()?Wide(Q)*4*(q.high-q.low):0;
      auto split=[](Param& a,Param& b){a.b=b.a=a.a+(a.b-a.a)/2;};
      if(local_proof && (hit>2||!(dx||dy||dk)) &&
         local_proof(x,y,b,z,q,w,t,x0,x1,y0,y1))return true;
      if(hit>65000||!(dx||dy||dk)){
          return false;
      }
      if(dk>=max(dx,dy))split(left.k,right.k);
      else if(dx>=dy)split(left.x,right.x);
      else split(left.y,right.y);
      q.box=left;
      if(!solve(q))return false;
      q.box=right;
      return solve(std::move(q));
    }
};

#include <set>
#include <ctime>
#include <sys/wait.h>
#include <unistd.h>
#include <cstdio>

// The state before a digit is an ordinary state. A restricted menu
// can represent several such states. All origins in one file must
// reach the same state after their first digit.
struct Forest {
    struct Route {
        string word;
        int prefix, base;
        set<int> starts;
        vector<int> states;
        bool fits(int k,int src,bool partial) const {
            auto accepts=[&](int i) { return i==src||(partial && sides[i].partial==src); };
            if(k)return accepts(states[k]);
            return any_of(starts.begin(),starts.end(),accepts);
        }
    };
    vector<Route> paths;
    vector<int> which;
    vector<Range> reach;
    vector<int> bit;
    vector<vector<array<int,3>>> bans;
    vector<bool> has;
    int next=1;
    int mask(int n) const { return n<0?1:bit[n]; }
    void init(int j,string origins,const string& w,const string& core) {
        check(j==int(paths.size())&&core=="113121123","path order");
        if(!j) {
            bans.resize(table.size());
            has.assign(table.size(),false);
        }
        Route p{w+"2"+core,int(w.size()),int(which.size()),{},{}};
        check(!w.empty()&&w.size()<=12,"prefix length");
        for(char& c:origins)if(c==',')c=' ';
        istringstream ids(origins);
        int x;
        while(ids>>x)check(0<=x&&x<34&&p.starts.insert(x).second,"origin");
        check(ids.eof()&&!p.starts.empty(),"origin list");
        Range rng{Q,0};
        for(int i:p.starts) {
            rng.lo=min(rng.lo,sides[i].shape.lo);
            rng.hi=max(rng.hi,sides[i].shape.hi);
        }
        int i=*p.starts.begin();
        for(int k=0;k<=int(p.word.size());k++) {
            which.push_back(j);
            p.states.push_back(i);
            reach.push_back(rng);
            if(k<=p.prefix) {
                check(next<31,"too many tags");
                bit.push_back(1<<next++);
            }else bit.push_back(0);
            if(k==int(p.word.size()))break;
            int d=p.word[k]-'0';
            check(1<=d&&d<=3,"digit");
            i=sides[i].next[d-1];
            check(0<=i&&i<34,"edge");
            if(!k)for(int a:p.starts)check(sides[a].next[d-1]==i,"distinct paths");
            rng={floor_q(Wide(Q)*Q,Q*d+rng.hi),ceil_q(Wide(Q)*Q,Q*d+rng.lo)};
        }
        check(p.states[p.prefix]==(j<6?8:27),"activation");
        paths.push_back(p);
    }
    int add(int j,int id,int z,int side,int k) {
        const Route& p=paths.at(j);
        check(0<=z&&z<D&&R.at(id).at(z)>0&&id!=62405,"empty or root");
        check(0<=side&&side<2&&-1<=k&&k<=p.prefix,"tag range");
        int n=k<0?-1:p.base+k;
        if(k>=0) {
            int g=id/W/2,t=side?g%N:g/N;
            check(p.fits(k,t,true)&&mask(n),"history at wrong state");
        }
        bans[id].push_back({z,side,n});
        has[id]=true;
        return n;
    }
    int extended(int j,int count)const {
        const auto& p=paths.at(j);
        check(0<=count&&count<=9,"core length");
        return p.base+p.prefix+1+count;
    }
    int before(const Path& a,int n) const {
        if(n<0)return -1;
        auto& p=paths[which[n]];
        const auto& w=word[a.src][a.u];
        int k=n-p.base,len=int(w.size()),off=max(0,len-k),m=max(0,k-len);
        if(w.compare(off,len-off,p.word,m,k-m))return -2;
        int i=a.src;
        for(int u=0;u<off;u++)i=sides[i].next[w[u]-'1'];
        if(!p.fits(m,i,off==0))return -2;
        return off?-1:p.base+m;
    }
    bool stop(int id,int z,int h,int n)const {
        if(!has[id])return false;
        for(auto [a,b,c]:bans[id])if(a==z&&(c<0||(b==h&&n==c)))return true;
        return false;
    }
} hist;

struct Rule {
    set<int> source;
    bool activated;
    int start;
    string core, post;
    vector<string> alternatives;
};
vector<Rule> rules;
struct Flag {
    int id,z,side,count; long long bit;int rule;
    string rest;
};
vector<vector<Flag>> flags;
map<pair<int,string>,long long> prefix;
int isrc, jsrc, rank0;

long long signature(int key,const string& text) {
    if(text.empty() && key>=0) return 1; // every hand
    int pos=int(prefix.size())+1;
    check(pos<62,"too many signatures");
    return prefix.emplace(make_pair(key,text),1LL<<pos).first->second;
}
bool possible(const Rule& rule,int state) {
    for(int i:rule.source)
        if(i==state || sides[i].partial==state) return true;
    return false;
}
void label() {
    for(int i=0;i<N;i++) for(size_t u=0;u<tree[i].size();u++) {
        const auto &w=word[i][u];
        long long bits=1;int t=i;
        for(int k=0;k<int(w.size());k++) {
            if(k>0) {
                auto p=prefix.find({t,w.substr(k)});
                if(p!=prefix.end()) bits|=p->second;
            }
            // An activating 1 or 2 must be read in this hand. It can be
            // the very first digit, including from a restricted menu.
            if(w[k]=='2'||w[k]=='1') {
                for(int j=0;j<int(rules.size());++j) {
                    if(!rules[j].activated || !possible(rules[j],t) ||
                       w[k]!=(rules[j].start==17?'2':'1'))continue;
                    auto q=prefix.find({-1-j,w.substr(k+1)});
                    if(q!=prefix.end())bits|=q->second;
                }
            }
            t=sides[t].next[w[k]-'1'];
        }
        tails[i][u]=bits;
    }
    for(auto &pool:into) for(auto &ps:pool) for(auto &p:ps)
        p.tail=tails[p.src][p.u];
}

// A nonempty list asks for simultaneous avoidance of all those prefixes.
// The integer names are only used in cache keys.
using List=vector<pair<int,string>>;
map<List,int> names;
List duty;
// Rules 6 and 9 use the same 7 histories. Rule 9 retains its post.
int enhanced=0;
constexpr int guarded_rule=5;
constexpr int ban=-2;
void add_obligations(List &jobs,const Flag &f) {
    check(f.rule>=0 && !f.rest.empty(),"missing pattern");
    if(enhanced&&f.rule==guarded_rule) {
        jobs.emplace_back(f.side,rules[f.rule].core.substr(f.count));
        return;
    }
    jobs.emplace_back(f.side,f.rest);
    const Rule &r=rules[f.rule];
    for(const string& other:r.alternatives)
        jobs.emplace_back(f.side,r.core.substr(f.count)+other);
}
map<array<int,3>,bool> checked;
map<array<long long,7>,Row> offers;
int good=0, cutoff=6;
// Unused with the original depth of eight. For longer replacements
// retain the number of terminal monitored digits after interior cuts.
vector<vector<long long>> ending;

int name(const List &q) {
    if(q.empty()) return 0;
    return names.emplace(q,int(names.size())+1).first->second;
}

int active_prefix(int id,int side,const string& w){
    int g=id/(2*W),i=side?g%N:g/N,t=0;
    for(char x:w) {
        int d=x-'0';
        if(!(digit(i)&(1<<d)))break;
        i=sides[i].next[d-1];
        check(i>=0,"missing active edge");
        ++t;
    }
    return t;
}
bool protect(int id,int z,const List& todo) {
    int r=R[id][z];
    check(0<r && r<=19,"unavailable");
    List job;
    for(const auto &[d,w]:todo) {
        if(active_prefix(id,d,w)>=r) continue; // becomes a weak obligation
        // Conservative search cutoff. Rejecting an offer is always allowed.
        if(int(w.size())<=cutoff) return false;
        job.emplace_back(d,w);
    }
    if(job.empty()) return true;
    array<int,3> key{id,z,name(job)};
    auto it=checked.find(key);
    if(it!=checked.end()) return it->second;

    auto outer=make_tuple(isrc,jsrc,rank0,duty);
    int g=id/W,k=id%W-W;
    isrc=g/(2*N); jsrc=(g/2)%N; rank0=r; duty=job;
    Query q{isrc,jsrc,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{z*Q,(z+1)*Q}}};
    bool ok=q.proof(0);
    good+=ok;
    tie(isrc,jsrc,rank0,duty)=outer;
    return checked.emplace(key,ok).first->second;
}

// All replacement and protection moves must avoid *every* flag, even if
// the old policy might be permitted to enter that cell under protection.

struct Budget {
    array<unsigned char,21> remaining{};
};
vector<vector<Budget>> account;
// Which suffixes of a possible monitored pattern may be active and
// have at least r symbols left? A move preserves only those it matches.
void budgets() {
    vector<set<string>> stock(N);
    for(const auto& rule:rules) {
        int t=rule.start;
        const string &w=rule.core;
        for(int n=0;n<int(w.size());++n) {
            int d=w[n]-'1';
            check(t>=0 && (digit(t)&(2<<d)),"inactive");
            for(int i:{t,sides[t].partial}) if(i>=0 && sides[i].next[d]>=0)
                stock[i].insert(w.substr(n));
            t=sides[t].next[d];
        }
    }
    account.resize(N);
    for(int i=0;i<N;i++){
        account[i].resize(tree[i].size());
        for(int u=0;u<int(tree[i].size());u++) {
            auto &l=account[i][u].remaining; l.fill(19);
            const string& a=word[i][u];
            auto d=tree[i][u].state;
            for(const string &b:stock[i]) {
                int len=int(b.size());
                if(a.compare(0,min(a.size(),b.size()),b,0,min(a.size(),b.size())))continue;
                int h=max(0,len-int(a.size()));
                if(h && sides[d].next[b[a.size()]-'1']<0)continue;
                for(int j=1;j<=len;j++)l[j]=min<int>(l[j],h);
            }
        }
    }
}
// The sixth route permits partial cell deletions. A global tag -1 denotes
// a restriction for every history. The input audit excludes coincident
// global tags in the earlier files at the same (row,cell).
map<array<int,4>,Range> pieces;
vector<unsigned char> subdivided;

Range fraction(int id,int z,int side,int tag) {
    auto it=pieces.find({id,z,side,tag});
    if(it==pieces.end())return {z*Q,(z+1)*Q};
    return it->second;
}

// Remove every conditional exclusion compatible with the new hand.
// The coordinate order is that of the child row, prior to any reflection.
void trim(int id,int bin,const Axis& x,const Axis& y,Pieces& remain) {
    int u=int(&x-tree[isrc].data()),v=int(&y-tree[jsrc].data());
    for(auto [z,b,n]:hist.bans[id]){
        auto it=pieces.find({id,z,b,n});
        if(it==pieces.end())continue;
        int h=b^(bin>=0);
        if(hist.before(h?Path{jsrc,v,0}:Path{isrc,u,0},n)==-2)continue;
        erase_part(remain,it->second.lo,it->second.hi);
    }
}

const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    int u=int(&x-tree[isrc].data()),v=int(&y-tree[jsrc].data());
    auto a=P[isrc][u],b=P[jsrc][v];
    static const Row blank;
    if(x.length+y.length>8 && (ending.at(isrc).at(u)>2 || ending.at(jsrc).at(v)>2))
        return blank;

    int cost=max(a.charge,b.charge);
    int level=min(account[isrc][u].remaining[rank0],account[jsrc][v].remaining[rank0]);
    if(level<=0) return blank;
    long long tx=tails[isrc][u],ty=tails[jsrc][v];
    if(bin>=0) swap(tx,ty);
    // Compute the histories compatible with each incoming suffix.
    // Interchanging the axes interchanges their physical histories too.
    int bx=0,by=0;
    if(hist.has[id]) for(auto [z,b,n]:hist.bans[id]){
        if(subdivided[id] && pieces.count({id,z,b,n}))continue;
        auto h=b^(bin>=0);
        if(hist.before(h?Path{jsrc,v,0}:Path{isrc,u,0},n)!=-2)(b?by:bx)|=hist.mask(n);
    }
    bool alarm=bx||by;
    for(auto &f:flags[id]) if((f.side?ty:tx)&f.bit) { alarm=true; break; }

    List next;
    for(const auto &[side,s]:duty) {
        const auto &w=side?word[jsrc][v]:word[isrc][u];
        size_t n=min(w.size(),s.size());
        if(w.compare(0,n,s,0,n)!=0) continue;
        if(w.size()>=s.size()) return blank;
        int t=side?y.state:x.state;
        if(sides[t].next[s[w.size()]-'1']<0) continue;
        if(!cost)return blank; // recurse on a strictly smaller rank
        level=min(level,rank0-cost);
        if(level<=0)return blank;
        next.emplace_back(side^(bin>=0),s.substr(w.size()));
    }
    if(!alarm) {
        if(complete[id]<=level && next.empty()) return table[id];
        tx=ty=0;
    }
    array<long long,7> key{id,level,tx,ty,name(next),bx,by};
    auto it=offers.try_emplace(key);
    Row &row=it.first->second;
    if(!it.second) return row;
    for(auto [l,h]:table[id]) for(int z=l;z<h;z++) {
        if(R[id][z]>level)continue;
        if((bx|by)&&any_of(hist.bans[id].begin(),hist.bans[id].end(),[&](auto a) {
            return a[0]==z && ((a[1]?by:bx)&hist.mask(a[2]))
                && !(subdivided[id] && pieces.count({id,z,a[1],a[2]}));
        }))continue;
        bool ok=true;
        for(auto &f:flags[id])
            if(f.z==z && ((f.side?ty:tx)&f.bit)) { ok=false; break; }
        if(!ok || (!next.empty() && !protect(id,z,next))) continue;
        if(row.empty()||row.back().b<z) row.push_back({z,z+1});
        else row.back().b=z+1;
    }
    return row;
}

// Cover just the preimage of the threatened part. The old strategy
// may donate a closed atom on a boundary. All boxes below are closed.
bool parents(const Path &x,const Path &y,int sw,const Flag& f) {
    int side=sw^f.side;
    // If special protection is requested, require the triggering
    // history plus the activating digit and the core digits already read.
    int past=f.rule==ban?f.count:-1;
    if(enhanced && (f.rule==guarded_rule||f.rule==8))past=hist.extended(enhanced-1,f.count);
    int n=hist.before(side?y:x,past);
    if(n==-2)return true;
    int id=f.id, k=id%W-W;
    Int l=cut(k*T),r=cut((k+1)*T);
    Range w=x.width(),t=y.width();
    Wide min0=sw?Wide(Q)*Q*w.lo:Wide(l)*w.lo;
    Wide den0=sw?Wide(r)*t.hi:t.hi;
    Wide max0=sw?Wide(Q)*Q*w.hi:Wide(r)*w.hi;
    Wide den1=sw?Wide(l)*t.lo:t.lo;
    if(min0>Wide(Q)*den0 || max0<Wide(cuts[0])*den1) return true;
    int start=0,end=W;
    while(start<end) {
        int m=(start+end)/2;
        if(Wide(cuts[(m+1)*T])*den0<min0) start=m+1;
        else end=m;
    }
    ++invs;
    auto a=x.start(),b=y.start();
    int cost=max(a.charge,b.charge),m=x.length()+y.length();
    int low=max({a.follow+1,b.follow+1,m-3,cost?int(R[id][f.z])+cost:1});
    bool mon=digit(x.src)||digit(y.src);
    if(mon && low>19) return true;
    int sg=(id/W)%2, parity=sg^(m&1);
    bool flip=(x.length()%2)^(sg&&sw);
    int z=flip?D-1-f.z:f.z;
    Range target=f.rule==ban ? fraction(f.id,f.z,f.side,f.count)
                             : Range{f.z*Q,(f.z+1)*Q};
    if(flip) target={D*Q-target.hi,D*Q-target.lo};
    isrc=x.src; jsrc=y.src;
    Box domain{{0,S},{0,S},{0,0}};
    if(f.rule>=0 && rules[f.rule].activated) {
        const auto &ax=sw==f.side?x:y;
        // The activating digit begins this hand. The ordinary source shape
        // is known even when the table uses a shared two-digit menu.
        if(ax.length()==f.count+1) {
            Range hull{Q,0};
            for(int j:rules[f.rule].source) {
                if(ax.src!=j && ax.src!=sides[j].partial)continue;
                hull.lo=min(hull.lo,sides[j].shape.lo);
                hull.hi=max(hull.hi,sides[j].shape.hi);
            }
            check(hull.lo<hull.hi,"activation");
            Param &p=sw==f.side?domain.x:domain.y;
            while(p.a+1<p.b && shape(sides[ax.src],p.a+1)<hull.lo) ++p.a;
            while(p.b-1>p.a && shape(sides[ax.src],p.b-1)>hull.hi) --p.b;
        }
    }
    // A residual past determines a smaller shape range in the source
    // (including when that source is a shared partial menu).
    if(n>=0) {
        int index=side?jsrc:isrc;
        Param &p=side?domain.y:domain.x;
        auto r=hist.reach[n];
        auto &u=sides[index];
        if(shape(u,p.a)>r.hi||shape(u,p.b)<r.lo)return true;
        while(p.a+1<p.b&&shape(u,p.a+1)<r.lo)++p.a;
        while(p.b-1>p.a&&shape(u,p.b-1)>r.hi)--p.b;
    }
    auto x0=x.x().segments[domain.x.a],x1=x.x().segments[domain.x.b];
    auto y0=y.x().segments[domain.y.a],y1=y.x().segments[domain.y.b];
    if(parity) {swap(y0,y1);y0=y0.reflect();y1=y1.reflect();}
    Int xlo=Query::knot(x0,z,false), ylo=Query::knot(y0,z,false);
    Int xhi=Query::knot(x1,z+1,true), yhi=Query::knot(y1,z+1,true);
    for(int u=start;u<W && Wide(cuts[u*T])*den1<=max0;u++) {
        int pid=((isrc*N+jsrc)*2+parity)*W+u, k0=u-W;
        if(table[pid].empty() || (mon && low>complete[pid])) continue;
        ++total;
        domain.k={k0*T,(k0+1)*T};
        Query base{isrc,jsrc,parity,domain,cut(k0*T),cut((k0+1)*T),{}};
        // Same closed outer bounds as Test::solve. A parent atom with
        // disjoint interior cannot need this hand on a positive interval.
        Int l=base.project(xlo,ylo,false),h=base.project(xhi,yhi,true);
        check(0<=l && l<h && h<=D*Q,"preimage");
        int lo=int(l/Q),hi=int((h+Q-1)/Q);
        unsigned levels=0;
        for(int p=lo;p<hi;p++) if(int k=R[pid][p]) {
            if(!mon || k>=low) levels|=1u<<(mon?k:20);
        }
        while(levels) {
            rank0=__builtin_ctz(levels);
            levels&=levels-1;
            Query q=base;
            for(int p=lo;p<hi;p++) {
                int r0=R[pid][p];
                if(!r0 || (mon && r0!=rank0)) continue;
                if(q.need.empty()||q.need.back().hi<p*Q) q.need.push_back({p*Q,(p+1)*Q});
                else q.need.back().hi=(p+1)*Q;
            }
            if(hist.has[pid]) for(auto [z,h,c]:hist.bans[pid]){
                if(c>=0 && (side!=h || n!=c)) continue;
                auto w=fraction(pid,z,h,c);
                erase_part(q.need,w.lo,w.hi);
            }
            // These alarms fire on EVERY incoming hand. When local
            // protection is used there, the default policy is suspended.
            for(auto &g:flags[pid]) if(g.bit==1)
                erase_part(q.need,g.z*Q,(g.z+1)*Q);
            if(q.need.empty()) continue;
            ++requests;
            Test test{x,y,sw?-1-k:k,z,target};
            // An old hand cannot be kept if it triggers a deletion.
            auto saved=local_proof;
            if(f.rule==ban)local_proof=nullptr;
            bool solved=test.solve(std::move(q));
            local_proof=saved;
            if(!solved) {
                if(local_proof)cerr<<"uncovered "<<f.id<<" "<<f.z<<" rule "<<f.rule
                    <<" via "<<pid<<" "<<rank0<<" "<<word[isrc][x.u]<<"/"<<word[jsrc][y.u]
                    <<" "<<sw<<" history "<<enhanced<<"\n";
                return false;
            }
        }
    }
    return true;
}

bool replace_flag(const Flag& f) {
    int g=f.id/W/2,i=g/N,j=g%N,h=f.side;
    for(int a=f.bit==1?0:f.count+1;a<=8;a++) for(auto x:into[h?j:i][a]) {
        if(!(x.tail&f.bit)) continue;
        for(int b=0;b<=8-a;b++) for(auto y:into[h?i:j][b]) {
            if(!(x.u||y.u)) continue;
            ++pairc;
            for(int sw=0;sw<2;sw++)
                if(!parents(sw==h?x:y,sw==h?y:x,sw,f)) return false;
        }
    }
    return true;
}

int prepare(char**argv) {
    prep(argv[1],argv[2],argv[3],argv[4]);
    flags.resize(table.size());
    int n=0;
    check(bool(cin>>n) && n>0 && n<=24,"rule count");
    for(int j=0;j<n;j++){
        Rule r;
        int ns;
        check(bool(cin>>ns)&&ns>0&&ns<=34,"source count");
        for(int k=0;k<ns;k++){
            int t;
            check(bool(cin>>t)&&0<=t&&t<34,"source");
            r.source.insert(t);
        }
        string start;
        check(bool(cin>>start>>r.core>>r.post) && (start=="-" || start=="2" || start=="1"),"rule");
        if(r.post=="-")r.post.clear();
        if(r.post.find(',')!=string::npos) {
            check(start=="2" && r.post.back()!=',',"multiple posts");
            istringstream stream(r.post);
            getline(stream,r.post,',');
            string text;
            while(getline(stream,text,','))r.alternatives.push_back(text);
            check(!r.post.empty() && !r.alternatives.empty(),"empty post");
        }
        r.activated=start!="-";
        if(r.activated) {
            r.start=start=="2"?17:21;
            for(int t:r.source)check(sides[t].next[start[0]-'1']==r.start,"activation state");
        } else {
            check(ns==1,"ordinary source");
            r.start=*r.source.begin();
        }
        check((r.activated?8:9)<=r.core.size()&&r.core.size()<=18,"core length");
        int t=r.start;
        for(char d:r.core+r.post) {
            check('1'<=d&&d<='3',"digit");
            t=sides[t].next[d-'1'];
            check(t>=0 && t<34,"path");
        }
        for(const string& other:r.alternatives) {
            check(!other.empty(),"missing alternative");
            int h=r.start;
            for(char d:r.core)h=sides[h].next[d-'1'];
            for(char d:other) {
                check('1'<=d&&d<='3' && !(digit(h)&(1<<(d-'0'))),"alternative");
                h=sides[h].next[d-'1'];
                check(h>=0 && h<34,"alternative path");
            }
        }
        rules.push_back(r);
    }
    int count=0;
    check(bool(cin>>count) && count>0,"count");
    for(int k=0;k<count;k++){
        int id,z,h,a,j;
        check(bool(cin>>id>>z>>h>>a>>j)&&0<=id&&id<int(table.size())&&id!=62405
              && 0<=z&&z<D&&R[id][z]&&(h==0||h==1)&&0<=a&&a<=6,"flag");
        if(j==-1) {
            check(a==0,"deletion");
            flags[id].push_back({id,z,h,0,1,j,""});
        } else {
            check(0<=j&&j<int(rules.size()),"pattern index");
            const auto &r=rules[j];
            int key=r.activated?-1-j:r.start;
            string w=r.core.substr(a)+r.post;
            check(active_prefix(id,h,w)==int(r.core.size())-a &&
                  R[id][z]>int(r.core.size())-a,"flag rank");
            flags[id].push_back({id,z,h,a,signature(key,r.core.substr(0,a)),j,w});
        }
    }
    check((cin>>ws).eof(),"trailing flag data");
    ending=tails;
    budgets();
    return count;
}

Int local_tests=0, local_success=0, empty_ratio=0;

// If the original hand acts by [[a,b],[c,d]], the new shape
// is (ar+c)/(br+d). Clip to the closed mesh of the landing.
Param landing_shape(const Path& u,Param p) {
    auto &src=sides[u.src];
    auto &dst=sides[u.x().state];
    auto f=u.x().f;
    auto v=image({f.a,f.c,f.b,f.d},{shape(src,p.a),shape(src,p.b)});
    int l=0,h=S;
    while(l+1<S && shape(dst,l+1)<=v.lo) ++l;
    while(h>l+1 && shape(dst,h-1)>=v.hi) --h;
    return {l,h};
}

// z is now in [0,D*Q]. Monotonicity allows arbitrary subintervals.
Int knot_at(Segment v,Int z,bool up) {
    if(up) return ceil_q(Wide(D*Q-z)*v.left.hi+Wide(z)*v.right.hi,Q);
    return floor_q(Wide(D*Q-z)*v.left.lo+Wide(z)*v.right.lo,Q);
}

bool repair(const Path& x,const Path& y,int bin,int z,const Query &q,
            Range w,Range t,Segment x0,Segment x1,Segment y0,Segment y1) {
    bool sw=bin>=0;
    int a=x.x().state,b=y.x().state;
    int parity=q.sign^((x.length()+y.length())&1);
    bool flip=(x.length()&1)^(sw&&parity);
    int k=sw?-1-bin:bin;
    int id=(2*(sw?b*N+a:a*N+b)+parity+1)*W+k;
    long long tx=x.tail,ty=y.tail;
    if(sw) swap(tx,ty);
    int zz=flip?D-1-z:z;
    List todo;
    for(auto &f:flags.at(id)) if(f.z==zz && ((f.side?ty:tx)&f.bit)) {
        if((f.rule==5||f.rule==8) && !enhanced)continue;
        if(f.rest.empty()) return false; // unconditional deletion
        add_obligations(todo,f);
    }
    check(!todo.empty(),"no obligation");
    auto px=landing_shape(x,q.box.x),py=landing_shape(y,q.box.y);
    if(sw) swap(px,py);

    // Lower and upper bounds n/l0 and m/r0 on the normalized new ratio.
    check(0<w.lo && 0<t.lo && w.hi<=Q && t.hi<=Q,"width");
    Wide n=sw?Wide(w.lo)*Q:Wide(q.low)*t.lo;
    Wide m=sw?Wide(w.hi)*Q:Wide(q.high)*t.hi;
    Wide l0=sw?Wide(q.high)*t.hi:Wide(w.hi)*Q;
    Wide r0=sw?Wide(q.low)*t.lo:Wide(w.lo)*Q;
    int s=k*T,e=s+T;
    while(s<e && Wide(cut(s+1))*l0<n*Q) ++s;
    while(e>s && Wide(cut(e-1))*r0>m*Q) --e;
    if(s==e) {++empty_ratio;return true;}

    // Invert the two outer affine bounds. Inflate by one unit of the mesh.
    Int l=z*Q,r=l+Q;
    while(l<r) {
        Int c=(l+r)/2;
        if(q.project(knot_at(x1,c,true),knot_at(y1,c,true),true)<q.need.front().lo)
            l=c+1;
        else r=c;
    }
    r=(z+1)*Q;
    Int left=l;
    while(l<r) {
        Int c=(l+r+1)/2;
        if(q.project(knot_at(x0,c,false),knot_at(y0,c,false),false)>q.need.back().hi)
            r=c-1;
        else l=c;
    }
    l=max(z*Q,left-1);
    r=min((z+1)*Q,r+1);
    if(flip) {Int u=l;l=D*Q-r;r=D*Q-u;}
    check(zz*Q<=l && l<r && r<=(zz+1)*Q,"landing height");
    auto prev=make_tuple(isrc,jsrc,rank0,duty);
    duty=todo;isrc=sw?b:a;jsrc=sw?a:b;rank0=R.at(id).at(zz);
    Query p{isrc,jsrc,parity,{px,py,{s,e}},0,0,{{l,r}}};
    ++local_tests;
    bool ok=p.proof(0);
    local_success+=ok;
    tie(isrc,jsrc,rank0,duty)=prev;
    return ok;
}

// Rebuild the one-arm trees on a finer shape mesh. The path numbering,
// matrices, and full shape ranges used in the reverse scan are unchanged.
void refine(int resolution) {
    if(resolution==S) return;
    depth=8;
    S=resolution;
    for(int i=0;i<N;i++) {
        vector<Axis> old;
        old.swap(tree[i]);
        make_tree(i);
        check(tree[i].size()==old.size(),"shape mesh");
        for(size_t u=0;u<old.size();u++) {
            auto fields=[](const Axis& a){
                return make_tuple(a.state,a.length,a.first,a.end,a.prev,a.partial,a.second,
                                  a.f.a,a.f.b,a.f.c,a.f.d,a.at_min,a.at_max);
            };
            auto &v=tree[i][u];
            check(fields(v)==fields(old[u]),"path");
            auto w=span(v.segments[0],v.segments[S],sides[i].shape.hi-sides[i].shape.lo);
            check(w.lo==widths[i][u].lo && w.hi==widths[i][u].hi,"full widths");
        }
    }
}

#ifndef SHIFT_AS_LIBRARY
int main(int argc,char**argv) try {
    check(argc==13,"usage: check chart rows bres lowres histories... holes < plan");
    int count=prepare(argv);
    check(depth==8 && S==16 && !local_proof && rules.size()==11,"initialization");
    const auto& r=rules[guarded_rule];
    check(r.activated && r.source==set<int>({8,27}),"guarded source");
    map<pair<int,int>,vector<Flag>> pending;
    subdivided.resize(table.size());
    int extra=0;
    for(int j=0;j<7;j++) {
        ifstream file(argv[5+j]);
        string start,w;
        check(bool(file>>start>>w),"history");
        hist.init(j,start,w,r.core);
        check((file>>ws).eof(),"history header");
    }
    {
        ifstream file(argv[12]);
        check(bool(file),"exclusion file");
        int id,z,h,j,k,lo,hi;
        while(!(file>>ws).eof()){
            check(bool(file>>id>>z>>h>>j>>k>>lo>>hi),"tag");
            check(0<=lo&&lo<hi&&hi<=1024,"part");
            int n=hist.add(j,id,z,h,k);
            if(lo>0||hi<1024){
                Range cut{z*Q+lo*(Q/1024),z*Q+hi*(Q/1024)};
                check(pieces.emplace(array<int,4>{id,z,h,n},cut).second,"duplicate");
                subdivided[id]=1;
            }
            pending[{id,z}].push_back({id,z,h,n,1,ban,""});
            ++extra;
        }
    }
    check(rules[8].activated && rules[8].source==r.source &&
          rules[8].start==r.start && rules[8].core==r.core.substr(0,8) &&
          rules[8].post=="2","shared histories");
    label();
    int refused=0,walked=0;
    vector<const Flag*> scan;
    for(const auto& v:flags) for(const auto& f:v) scan.push_back(&f);
    check(scan.size()==size_t(count),"scan order");
    check(!local_proof&&duty.empty()&&names.empty()&&checked.empty()&&offers.empty()
          &&enhanced==0&&good==0&&pairc==0&&invs==0&&total==0&&requests==0&&boxes==0&&work==0,
          "initial scan state");
    int workers=1,limit=count;
    bool probe=false;
    if(const char* e=getenv("RESTART_LEGACY_WORKERS")) workers=stoi(e);
    if(const char* e=getenv("RESTART_LEGACY_SAMPLE")) {probe=true;limit=stoi(e);}
    check(1<=workers&&workers<=16&&0<limit&&limit<=count,"worker controls");
    const char* dir=getenv("RESTART_LEGACY_DIR");
    check(dir!=nullptr,"shard result directory");
    auto part=[&](int i){return int(int64_t(limit)*i/workers);};
    vector<pid_t> pids;
    vector<string> outputs;
    for(int p=0;p<workers;++p) {
        string path=string(dir)+"/first-"+to_string(p)+".txt";
        outputs.push_back(path);
        if(ifstream(path)){check(getenv("RESTART_LEGACY_RESUME"),"refuse existing shard without checked binding");continue;}
        pid_t pid=fork();check(pid>=0,"fork");
        if(pid==0){
            try {
                vector<int> bad;
                for(int i=part(p);i<part(p+1);++i){
                    if(!replace_flag(*scan[i])) bad.push_back(i);
                    if((i-part(p)+1)%25000==0) cerr<<"initial shard "<<p<<" progress "<<i-part(p)+1
                            <<" of "<<part(p+1)-part(p)<<" deferred "<<bad.size()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                }
                check(duty.empty()&&checked.empty()&&names.empty()&&enhanced==0&&good==0,
                      "first scan must not create active protection state");
                ofstream f(path+".tmp");
                check(bool(f),"shard output");
                f<<part(p)<<" "<<part(p+1)<<" "<<bad.size()<<" "<<pairc<<" "<<invs<<" "<<total
                 <<" "<<requests<<" "<<boxes<<" "<<work<<"\n";
                for(int i:bad)f<<i<<"\n";
                f.flush();check(bool(f),"shard write");f.close();
                check(rename((path+".tmp").c_str(),path.c_str())==0,"shard rename");
                cerr<<"initial shard "<<p<<" complete "<<part(p+1)-part(p)
                    <<" deferred "<<bad.size()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                _exit(0);
            } catch(const exception& e){cerr<<"shard "<<p<<" "<<e.what()<<endl;_exit(1);}
        }
        pids.push_back(pid);
    }
    bool all=true;
    for(pid_t pid:pids){int status=0;pid_t got=waitpid(pid,&status,0);if(got!=pid||!WIFEXITED(status)||WEXITSTATUS(status)!=0)all=false;}
    check(all,"incomplete first scan");
    vector<int> bad_all;
    for(int p=0;p<workers;++p) {
        ifstream f(outputs[p]);check(bool(f),"shard result");
        int lo,hi,n;Int a,b,c,d,e,g;
        check(bool(f>>lo>>hi>>n>>a>>b>>c>>d>>e>>g),"shard header");
        check(lo==part(p)&&hi==part(p+1)&&0<=n&&n<=hi-lo&&min({a,b,c,d,e,g})>=0,"shard binding");
        walked+=hi-lo;pairc+=a;invs+=b;total+=c;requests+=d;boxes+=e;work+=g;
        int last=lo-1;
        for(int j=0;j<n;++j){int i;check(bool(f>>i)&&i>last&&i<hi,"shard pending index");
            last=i;const auto& flag=*scan[i];pending[{flag.id,flag.z}].push_back(flag);bad_all.push_back(i);++refused;}
        check((f>>ws).eof(),"shard trailing bytes");
    }
    check(walked==limit,"missing flag");
    check(is_sorted(bad_all.begin(),bad_all.end()),"pending order");
    if(probe){
        cout<<"{\"tested\":"<<walked<<",\"deferred\":"<<refused<<",\"pairs\":"<<pairc
            <<",\"ratios\":"<<invs<<",\"bins\":"<<total<<",\"requests\":"<<requests
            <<",\"boxes\":"<<boxes<<",\"visits\":"<<work<<",\"bad\":[";
        for(int i=0;i<int(bad_all.size());++i)cout<<(i?",":"")<<bad_all[i];
        cout<<"]}\n";return 0;
    }
    check(walked==count,"missing full scan");
    cout<<"{\"histories\":"<<extra<<",\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
        <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
        <<",\"refused\":"<<refused<<",\"cells\":"<<pending.size()<<",\"passes\":[";
    bool comma=false;
    for(auto [res,limit,stop,local]:vector<array<int,4>>{
          {16,8,6,0},{16,12,6,0},{16,12,5,0},{16,12,5,1},
          {16,12,4,0},{32,14,4,1},{64,16,4,1}}) {
        cerr<<res<<" "<<limit<<" "<<stop<<" "<<local<<" pending "<<pending.size()<<" t "
            <<double(clock())/CLOCKS_PER_SEC<<endl;
        if(pending.empty())break;
        if(comma) cout<<",";
        comma=true;
        refine(res);
        depth=limit;
        cutoff=stop;
        // A successful whole-cell protection proof works on the full
        // parameter box independently of the mesh used to establish it.
        for(auto it=checked.begin();it!=checked.end();) {
            if(!it->second) it=checked.erase(it);
            else ++it;
        }
        auto retained=checked.size();
        offers.clear();
        good=0;
        local_tests=local_success=empty_ratio=0;
        local_proof=local?repair:nullptr;
        cout<<"{\"resolution\":"<<S<<",\"depth\":"<<depth<<",\"cutoff\":"<<cutoff
            <<",\"local\":"<<local<<",\"verified\":[";
        bool used=false;
        for(auto it=pending.begin();it!=pending.end();) {
            auto [i,z]=it->first;
            if(res>=32)cerr<<"checking "<<i<<" "<<z<<" "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
            bool ok=true;
            if(local) {
                // First verify the ordinary duties. For a history hit
                // check all matching alarms at that landing together,
                // with every instance of the guarded rule strengthened.
                for(auto &f:it->second) {
                    enhanced=0;
                    if(f.rule!=guarded_rule && f.rule!=8 && !replace_flag(f)) {ok=false;break;}
                    for(int j=0;(f.rule==guarded_rule||f.rule==8) && j<7;j++) {
                        enhanced=j+1;
                        if(!replace_flag(f)) {ok=false;break;}
                    }
                }
            } else {
                // A global protection proof takes the stronger duties
                // over this whole atom, independently of the history.
                enhanced=1;
                List job;
                for(auto &f:it->second) {
                    if(f.rest.empty()) {ok=false;break;}
                    add_obligations(job,f);
                }
                if(ok) ok=protect(i,z,job);
            }
            if(!ok) {++it;continue;}
            if(used) cout<<",";
            used=true;
            cout<<"["<<i<<","<<z;
            for(auto &f:it->second) cout<<",["<<f.side<<","<<f.count<<","<<f.rule<<"]";
            cout<<"]";
            it=pending.erase(it);
        }
        cout<<"],\"tested\":"<<checked.size()-retained<<",\"retained\":"<<retained<<",\"success\":"<<good
            <<",\"local_tests\":"<<local_tests<<",\"local_success\":"<<local_success
            <<",\"empty_ratio\":"<<empty_ratio<<",\"remaining\":"<<pending.size()<<"}";
    }
    cout<<"],\"unresolved\":"<<pending.size()<<"}\n";
    for(auto &[key,v]:pending) cerr<<"unresolved "<<key.first<<" "<<key.second<<"\n";
    for(auto &[key,v]:pending)for(auto &f:v)
        cerr<<"fail "<<f.id<<" "<<f.z<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<"\n";
    check(pending.empty(),"unresolved atoms");
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
#endif
