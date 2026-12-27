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
#include <map>
#include <tuple>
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
        auto donor=[&](int a,int b){
            Int l=project(knot(x1,a,true),knot(y1,a,true),true);
            Int h=project(knot(x0,b,false),knot(y0,b,false),false);
            bool useful=any_of(need.begin(),need.end(),[&](Range p){
                return max(p.lo,l)<min(p.hi,h);
            });
            if(useful) {
                cout<<"D "<<(x.word.empty()?"-":x.word)<<" "<<(y.word.empty()?"-":y.word)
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
        cout<<"B "<<i<<" "<<j<<" "<<sign<<" "<<box.x.a<<" "<<box.x.b
            <<" "<<box.y.a<<" "<<box.y.b<<" "<<box.k.a<<" "<<box.k.b;
        for(auto p:need) cout<<" "<<p.lo<<" "<<p.hi;
        cout<<"\n";
        visit(0,0);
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
        else return false;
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

struct Flag {int z,side,s,i;string text;};
vector<vector<Flag>> allflags;
vector<array<unsigned char,208>> ranks;
vector<pair<int,string>> duty;

using Duties=vector<pair<int,string>>;
bool protect(int id,int z,const Duties& todo);
bool activeword(int src,const string& w){
 for(char d:w){if(!(digit(src)&(1<<(d-'0'))))return false;src=sides[src].next[d-'1'];if(src<0)return false;}
 return true;
}
int ending(int src,const string& w){
 int n=0;
 for(size_t k=0;k<w.size();k++){
  int d=w[k]-'0';
  n=(k && (digit(src)&(1<<d)))?n+1:0;
  src=sides[src].next[d-1];
 }
 return n;
}
bool next_duty(const Axis& x,const Axis& y,bool sw,Duties& next){
 for(auto [side,s]:duty){
  const auto& a=side?y:x;const auto& w=a.word;
  size_t n=min(w.size(),s.size());
  if(w.compare(0,n,s,0,n)!=0)continue;
  if(w.size()>=s.size())return false;
  if(sides[a.state].next[s[w.size()]-'1']<0)continue;
  next.emplace_back(side^sw,s.substr(w.size()));
 }
 return true;
}
bool matches(const Axis& a,int src,const Flag& f){
 if(!f.s)return true;
 if(a.word.size()<=size_t(f.s))return false;
 int k=a.word.size()-f.s;
 if(a.word.substr(k)!=f.text.substr(0,f.s))return false;
 int t=src;
 for(int i=0;i<k;i++)t=sides[t].next[a.word[i]-'1'];
 return t==f.i;
}
map<tuple<int,int,int,int,int,int,int,Duties>,Row> memo;
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y){
 auto key=make_tuple(isrc,jsrc,rank_level,id,bin,int(&x-tree[isrc].data()),int(&y-tree[jsrc].data()),duty);
 auto [it,created]=memo.try_emplace(key);Row& out=it->second;if(!created)return out;
 const auto &a=P[isrc][&x-tree[isrc].data()],&b=P[jsrc][&y-tree[jsrc].data()];
 if(x.length+y.length>8 && (ending(isrc,x.word)>2 || ending(jsrc,y.word)>2))return out;
 Duties next;if(max(a.follow,b.follow)>=rank_level || !next_duty(x,y,bin>=0,next))return out;
 int cost=max(a.charge,b.charge),level=cost?rank_level-cost:19;
 if(level<=0||(!next.empty()&&(!cost||level>=rank_level)))return out;
 const auto& first=bin<0?x:y;
 const auto& second=bin<0?y:x;
 int firstsrc=bin<0?isrc:jsrc,secondsrc=bin<0?jsrc:isrc;
 array<bool,208> marked{};
 for(const auto& f:allflags[id])if(matches(f.side?second:first,f.side?secondsrc:firstsrc,f))marked[f.z]=true;
 for(auto [u,v]:table[id])for(int z=u;z<v;z++){
  if(marked[z] || ranks[id][z]>level)continue;
  if(!next.empty() && !protect(id,z,next))continue;
  if(out.empty()||out.back().b<z)out.push_back({z,z+1});
  else out.back().b=z+1;
 }
 return out;
}
void load_ranks(const char* path){
 ranks.resize(table.size());
 for(auto& r:ranks)r.fill(19);
 ifstream f(path);check(bool(f),"rank input");string line;
 while(getline(f,line)){
  istringstream in(line);int r,id,a,b;
  check(bool(in>>r>>id)&&1<=r&&r<=19&&0<=id&&id<int(table.size()),"rank record");
  while(in>>a>>b)for(int z=a;z<b;z++)ranks[id][z]=r;
 }
}
void load_flags(const char* path){
 allflags.resize(table.size());
 ifstream f(path);check(bool(f),"flag input");
 for(int i=0,m;i<N;i++){check(bool(f>>m)&&m==digit(i),"flag masks");}
 int id,z,side,s,i;string w;
 while(f>>id>>z>>side>>s>>i>>w)allflags[id].push_back({z,side,s,i,w});
 check(f.eof(),"flag parse");
}
#ifndef WIDTH_AS_LIBRARY


map<tuple<int,int,Duties>,bool> done;
ofstream cert;
int proofs=0,discharges=0;
int cutoff=6;
bool protect(int id,int z,const Duties& todo){
 auto key=make_tuple(id,z,todo);
 if(auto it=done.find(key);it!=done.end())return it->second;
 int g=id/W,k=id%W-W,ri=g/2/N,rj=g/2%N,rank=ranks[id][z];
 Duties job;
 for(auto [side,w]:todo){
  if(int(w.size())>=rank && activeword(side?rj:ri,w))continue;
  if(w.size()<=size_t(cutoff)){done.emplace(key,false);return false;}
  job.emplace_back(side,w);
 }
 auto header=[&](char tag){
  cert<<tag<<" "<<id<<" "<<z<<" "<<rank<<" "<<todo.size();
  for(auto [side,w]:todo)cert<<" "<<side<<" "<<w;
  cert<<"\n";
 };
 if(job.empty()){discharges++;return true;}
 auto outer=make_tuple(isrc,jsrc,rank_level,duty);
 isrc=ri;jsrc=rj;rank_level=rank;duty=job;
 Query q{ri,rj,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{z*Q,(z+1)*Q}}};
 ostringstream capture;auto old=cout.rdbuf(capture.rdbuf());
 bool ok=q.proof(0);cout.rdbuf(old);
 tie(isrc,jsrc,rank_level,duty)=outer;
 if(ok){header('J');cert<<capture.str();proofs++;}
 done.emplace(key,ok);return ok;
}

int main(int argc,char** argv) try{
 check(argc==10,"usage chart rows first19 full-flags localjobs cert parts limit cutoff");
 S=stoi(argv[7]);check(S==16||S==32||S==64,"parts");depth=8;load(argv[1],argv[2]);tree.resize(N);
 for(int i=0;i<N;i++)make_tree(i);
 inittrack();load_ranks(argv[3]);load_flags(argv[4]);depth=stoi(argv[8]);cutoff=stoi(argv[9]);check(depth>=8&&depth<=16&&cutoff>=4&&cutoff<=6,"limit/cutoff");
 cert.open(argv[6]);check(bool(cert),"cert output");
 ifstream f(argv[5]);int ord,id,z,rank,n,xa,xb,ya,yb,s,e,passed=0;Int l,r;
 while(f>>ord>>id>>z>>rank>>xa>>xb>>ya>>yb>>s>>e>>l>>r>>n){
  Duties todo;for(int k=0;k<n;k++){int side;string w;check(bool(f>>side>>w),"job duty");todo.emplace_back(side,w);}
  check(rank==ranks[id][z],"local job rank");
  int g=id/W;isrc=g/2/N;jsrc=g/2%N;rank_level=rank;duty=todo;memo.clear();
  Query q{isrc,jsrc,g%2,{{xa,xb},{ya,yb},{s,e}},0,0,{{l,r}}};
  ostringstream capture;auto old=cout.rdbuf(capture.rdbuf());
  bool ok=q.proof(0);cout.rdbuf(old);
  cerr<<"local "<<ord<<" "<<id<<" "<<z<<" "<<(ok?"ok":"failed")<<endl;
  if(ok){
   passed++;
   cert<<"L "<<ord<<" "<<id<<" "<<z<<" "<<rank<<" "<<xa<<" "<<xb<<" "<<ya<<" "<<yb<<" "<<s<<" "<<e<<" "<<l<<" "<<r<<" "<<todo.size();
   for(auto [side,w]:todo)cert<<" "<<side<<" "<<w;
   cert<<"\n"<<capture.str();
  }
 }
 cerr<<"accepted local roots "<<passed<<" certificates "<<proofs<<" rank discharges "<<discharges<<endl;
 return passed?0:2;
}catch(const exception& e){cerr<<e.what()<<endl;return 1;}
#endif
