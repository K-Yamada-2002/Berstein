// Fixed-table verifier for the width chart. All coverage tests are integer
// inequalities. The search order can affect running time and completeness.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cmath>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <unordered_map>
#include <omp.h>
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
vector<string> geometry;
vector<Row> table;
vector<Row> preferred;
bool prefer=false;
int donor_mode=0;
int move_order=0;
bool tiered=false, frontier_tier=true, proved_only=false, preferred_only=false;
vector<Row> proved_view;
const vector<Row>* demanded_view=nullptr;
const Row& donor_rows(int id){
 if(tiered){
  if(donor_mode==2)return proved_view[id];
  if(donor_mode==3&&demanded_view)return (*demanded_view)[id];
  if(donor_mode==1&&!preferred.empty())return preferred[id];
  return table[id];
 }
 return prefer?preferred[id]:table[id];
}
// Sparse table: default row is the original base candidate, unless
// fixed-only replay is requested. Shape indices are in increasing q.
int G=1;
vector<unsigned char> subdivision;
int partition(int row){return subdivision.empty()?G:subdivision[row];}
int axis_mode=0; // 0 both, 1 wider axis only, 2 narrower axis only
int partL(int r){return axis_mode==2?1:partition(r);}
int partR(int r){return axis_mode==1?1:partition(r);}
bool fixed_virtual=false;
bool midpoint_prune=false;
int midpoint_samples=1;
unordered_map<int,Row> midpoint_cache;
const Row& midpoint_row(int id);
unordered_map<int,Row> virtual_table;
const Row& raw_virtual_rows(int id){
 auto p=virtual_table.find(id);if(p!=virtual_table.end())return p->second;
 static const Row empty;
 return fixed_virtual?empty:midpoint_prune?midpoint_row(id):table[id/(G*G)];
}
const unordered_map<int,Row>* virtual_proved=nullptr,*virtual_wanted=nullptr;
Row virtual_rows(int id){
 const Row& raw=raw_virtual_rows(id);
 if(!tiered||donor_mode==0)return raw;
 const auto* v=donor_mode==2?virtual_proved:donor_mode==3?virtual_wanted:nullptr;
 if(!v)return {};
 auto it=v->find(id);if(it==v->end())return {};
 Row result;size_t a=0,b=0;const Row&candidate=it->second;
 while(a<raw.size()&&b<candidate.size()){
   int l=max(raw[a].a,candidate[b].a),h=min(raw[a].b,candidate[b].b);
   if(l<h)result.push_back({l,h});
   if(raw[a].b<=candidate[b].b)a++;else b++;
 }return result;
}
int virtual_id(int base,int a,int b){
 check(0<=base&&base<int(table.size())&&0<=a&&a<partL(base)&&0<=b&&b<partR(base),"virtual id");
 return base*G*G+a*G+b;
}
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
        if (n==min(depth,8)) continue;
        int first=1,last=3;
        while (geometry.empty() ? h.next[first-1]<0 : geometry[t][first-1]=='0') first++;
        while (geometry.empty() ? h.next[last-1]<0 : geometry[t][last-1]=='0') last--;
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

vector<vector<vector<Range>>> outer_sample;
long long midpoint_rows=0,midpoint_lost=0;
void prepare_midpoint(){
 outer_sample.resize(N);
 for(int i=0;i<N;i++){
   outer_sample[i].resize(S+1);
   for(const Axis&a:tree[i])if(a.length==3){
     for(int p=0;p<=S;p++)outer_sample[i][p].push_back({a.segments[p].left.lo,a.segments[p].right.hi});
   }
   for(int p=0;p<=S;p++)check(!outer_sample[i][p].empty(),"empty outer sample");
 }
}
const Row& midpoint_row(int id){
 auto old=midpoint_cache.find(id);if(old!=midpoint_cache.end())return old->second;
 int base=id/(G*G),sx=id/G%G,sy=id%G,g=base/W,k=base%W-W;
 if(table[base].empty())return table[base];
 int i=g/2/N,j=g/2%N,sign=g%2;
 int gx=partL(base),gy=partR(base);
 int px=(2*sx+1)*S/(2*gx),py=(2*sy+1)*S/(2*gy);
 check(sx<gx&&sy<gy&&px>=sx*S/gx&&px<=(sx+1)*S/gx&&py>=sy*S/gy&&py<=(sy+1)*S/gy,"outer sample cell");
 vector<array<int,3>> params{{px,py,k*T+T/2}};
 if(midpoint_samples==9)for(int x:{sx*S/gx,(sx+1)*S/gx})for(int y:{sy*S/gy,(sy+1)*S/gy})for(int r:{k*T,(k+1)*T})params.push_back({x,y,r});
 Row out=table[base];int n0=0,n1=0;for(auto [l,h]:out)n0+=h-l;
 for(auto p:params){
   Int lam=cut(p[2]),den=Q+lam;
   vector<Range> v;
   for(auto a:outer_sample[i][p[0]])for(auto b:outer_sample[j][p[1]]){
     if(sign)b={Q-b.hi,Q-b.lo};
     v.push_back({floor_q(Wide(Q)*a.lo+Wide(lam)*b.lo,den),ceil_q(Wide(Q)*a.hi+Wide(lam)*b.hi,den)});
   }
   sort(v.begin(),v.end(),[](Range a,Range b){return a.lo<b.lo;});
   vector<Range> U;
   for(auto a:v){if(U.empty()||a.lo>U.back().hi)U.push_back(a);else U.back().hi=max(U.back().hi,a.hi);}
   Row next;
   for(auto [l,h]:out)for(int z=l;z<h;z++){
      Int lo=Int(z)*Q,hi=Int(z+1)*Q;bool good=any_of(U.begin(),U.end(),[&](Range a){return D*a.lo<=lo&&hi<=D*a.hi;});
      if(good){if(!next.empty()&&next.back().b==z)next.back().b++;else next.push_back({z,z+1});}
   }
   out.swap(next);if(out.empty())break;
 }
 for(auto [l,h]:out)n1+=h-l;
 midpoint_rows++;midpoint_lost+=n0-n1;
 return midpoint_cache.emplace(id,move(out)).first->second;
}

// Across a shape subinterval log(width) is concave in
// log((1+rM)/(1+rm)). An interior maximum is possible only when
// the normalized endpoint sum crosses 1.
Range span(Segment x,Segment y,Int delta) {
    Range p=x.width(), q=y.width();
    Int low=min(p.lo,q.lo),high=max(p.hi,q.hi);
    if (x.left.lo+x.right.lo<Q && y.left.hi+y.right.hi>Q) {
        // log(width) has second derivative >= -1/2 in the logistic
        // shape coordinate theta; |theta(r1)-theta(r0)| <= delta/Q.
        // Thus max width <= max endpoint width * exp(delta^2/(16 Q^2))
        // <= max endpoint width /(1-delta^2/(16 Q^2)).
        Wide den0=16*Wide(Q)*Q;
        Wide den=den0-Wide(delta)*delta;
        check(den>0 && high>0,"invalid multiplicative span");
        high=min(Q,Int((Wide(high)*den0+den-1)/den));
        // The odds cross-ratio of the two normalized child endpoints is
        // invariant under the logistic shape transform. For any shape
        // the width is bounded by the positive square-root expression.
        auto sqrt_lower=[](Wide z) {
            Int r=Int(sqrtl((long double)z));
            while(Wide(r)*r>z)--r;
            while(Wide(r+1)*(r+1)<=z)++r;
            return r;
        };
        auto cross_bound=[&](Segment v) {
            Int p=v.left.lo,q=v.right.hi;
            if(p<=0||q>=Q||q<=p)return Q;
            Wide A=Wide(q)*(Q-p),B=Wide(p)*(Q-q);
            // A/B is an upper bound on the true invariant odds ratio.
            // sqrt_lower(A)*sqrt_lower(B) <= sqrt(A*B).
            Wide den=A+B+2*Wide(sqrt_lower(A))*sqrt_lower(B);
            return Int((Wide(Q)*(A-B)+den-1)/den);
        };
        high=min({high,cross_bound(x),cross_bound(y)});

    }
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
thread_local Pieces failure_need;
#ifdef WIDTH_ESCAPE
#error "Conditioned donor not yet combined with rank-dependent escape rows"
#endif
thread_local Int calls=0, tested=0, offered=0, peak=0;
vector<vector<int>> shape_support;
thread_local Int skipped_shape_boxes=0;
void load_shape_mask() {
    const char* g=getenv("HAZEL_GEOMETRY_MASK");
    check(g&&*g,"product verifier requires original geometry mask");
    {
      ifstream f(g); int n;f>>n;check(f&&n==N,"geometry dimensions");
      geometry.resize(N);
      for(int i=0;i<N;i++){
        f>>geometry[i];check(f&&geometry[i].size()==3&&geometry[i].find('1')!=string::npos,"geometry row");
        for(int d=0;d<3;d++) {
          check(geometry[i][d]=='0'||geometry[i][d]=='1',"geometry bit");
          check(sides[i].next[d]<0||geometry[i][d]=='1',"transition not in geometry");
        }
      }
      check((f>>ws).eof(),"geometry trailing data");
    }
    const char* path=getenv("WAVE_SHAPE_MASK");
    if(!path)return;
    ifstream in(path);int n,s;in>>n>>s;
    check(in&&n==N&&s==S,"shape-mask dimensions");
    shape_support.assign(N,vector<int>(S+1));
    for(int i=0;i<N;i++){
       string w;in>>w;check(in&&int(w.size())==S,"shape-mask row");
       for(int k=0;k<S;k++){
          check(w[k]=='0'||w[k]=='1',"shape-mask bit");
          shape_support[i][k+1]=shape_support[i][k]+(w[k]=='1');
       }
       check(shape_support[i][S]>0,"empty shape state");
    }
    check((in>>ws).eof(),"shape-mask trailing data");
}
bool supported_shape(int i,int a,int b){
    return shape_support.empty()||shape_support[i][b]>shape_support[i][a];
}

thread_local Int conditioned_calls=0,conditioned_bands=0,conditioned_nontrivial=0;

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

struct Capture { int row, lo, hi, parent_lo, parent_hi; };
thread_local vector<Capture> used_rows;
bool capture=true;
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
    // Shape update from denominator row multiplication:
    // q'=(q*f.a+f.c)/(q*f.b+f.d), exact real q in Q-units.
    pair<int,int> image_shapes(int parent,Param pm,const Axis&a,int grid) const {
        check(G>=1&&G<=16,"shape product grid");
        Int q0=shape(sides[parent],pm.a),q1=shape(sides[parent],pm.b);
        auto at=[&](Int q,bool hi){
          Wide n=Wide(q)*a.f.a+Wide(Q)*a.f.c;
          Wide d=Wide(q)*a.f.b+Wide(Q)*a.f.d;
          check(d>0&&n>=0&&n<=d,"shape update");
          return hi?Int((Wide(Q)*n+d-1)/d):Int(Wide(Q)*n/d);
        };
        Int low=min(at(q0,false),at(q1,false)),high=max(at(q0,true),at(q1,true));
        auto&s=sides[a.state];
        // Chart semantic audit guarantees all legal images within this hull;
        // outward integer rounding might hit the hull exactly.
        check(s.shape.lo<=low&&high<=s.shape.hi&&low<=high,"child shape outside hull");
        auto cutq=[&](int h){return s.shape.lo+Int(Wide(s.shape.hi-s.shape.lo)*h/grid);};
        int l=grid,h=-1;
        for(int z=0;z<grid;z++)if(cutq(z)<=high&&low<=cutq(z+1)){l=min(l,z);h=max(h,z);}
        check(0<=l&&l<=h&&h<grid,"child shape bin");
        return {l,h+1};
    }
    vector<int> shape_ids(int k,const Axis&x,const Axis&y)const{
        int parity=sign^((x.length+y.length)&1);
        int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
        int base=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
        int gx=k<0?partL(base):partR(base),gy=k<0?partR(base):partL(base);
        auto [al,ah]=image_shapes(i,box.x,x,gx);
        auto [bl,bh]=image_shapes(j,box.y,y,gy);
        vector<int> ids;
        for(int a=al;a<ah;a++)for(int b=bl;b<bh;b++)
            ids.push_back(k<0?virtual_id(base,a,b):virtual_id(base,b,a));
        return ids;
    }
    Row shape_intersection(const vector<int>&ids)const{
        Row res{{0,D}};
        for(int id:ids){
            Row next;const Row&v=virtual_rows(id);size_t a=0,b=0;
            while(a<res.size()&&b<v.size()){
                int l=max(res[a].a,v[b].a),h=min(res[a].b,v[b].b);
                if(l<h)next.push_back({l,h});
                if(res[a].b<=v[b].b)a++;else b++;
            }
            res.swap(next);if(res.empty())break;
        }return res;
    }

    // One row for each child bin. Intersect before using a run.
    void donate(int first,int last,const Axis& x,const Axis& y,
                Segment x0,Segment x1,Segment y0,Segment y1) {
        int parity=sign^((x.length+y.length)&1);
        vector<vector<int>> keys;
        vector<Row> rows;
        for(int k=first;k<=last;k++){keys.push_back(shape_ids(k,x,y));rows.push_back(shape_intersection(keys.back()));}
        auto lookup=[&](int k)->const vector<int>&{return keys[k-first];};
        auto flip=[&](int k) {return bool((x.length%2)^(parity && k>=0));};
        auto donor=[&](int a,int b){
            Int l=project(knot(x1,a,true),knot(y1,a,true),true);
            Int h=project(knot(x0,b,false),knot(y0,b,false),false);
            if (capture && l<h && any_of(need.begin(),need.end(),
                  [&](Range r){return r.lo<h && l<r.hi;})) {
                auto Plo=[&](int n){return project(knot(x1,n,true),knot(y1,n,true),true);};
                auto Phi=[&](int n){return project(knot(x0,n,false),knot(y0,n,false),false);};
                for(auto z:need) if(z.lo<h&&l<z.hi){
                    Int pmin=max(l,z.lo),pmax=min(h,z.hi);
                    int al=a,ah=b,bl=a,bh=b;
                    while(al+1<ah){int m=(al+ah)/2;if(Plo(m)<=pmin)al=m;else ah=m;}
                    while(bl+1<bh){int m=(bl+bh)/2;if(Phi(m)>=pmax)bh=m;else bl=m;}
                    check(a<=al&&al<bh&&bh<=b&&Plo(al)<=pmin&&pmax<=Phi(bh),"unsound split narrowing");
                    for(int k=first;k<=last;k++){
                        bool rev=flip(k);
                        for(int id:lookup(k))used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh,int(pmin/Q),int((pmax+Q-1)/Q)});
                    }
                }
            }
            erase_part(need,l,h);
            offered++;
        };
        auto intersect_rows=[&](auto&& self,int k,int a,int b)->void {
            if (need.empty()) return;
            if (k>last) { donor(a,b); return; }
            int next=k+1;
            while (next<=last && (next<0)==(k<0) && lookup(next)==lookup(k)) next++;
            for (auto [l,h]:rows[k-first]) {
                if (flip(k)) { int tmp=l; l=D-h; h=D-tmp; }
                int start=max(l,a), end=min(h,b);
                if (start<end) self(self,next,start,end);
            }
        };
        intersect_rows(intersect_rows,first,0,D);
    }

    // Stronger safe alternative to intersection of normalized child runs:
    // condition the parent ratio on the child width-ratio bin, then intersect
    // the guaranteed parent-space unions. Shape bounds remain conservative.
    void donate_conditioned(int first,int last,const Axis& x,const Axis& y,
                Segment x0,Segment x1,Segment y0,Segment y1, Range w, Range t) {
        if (first==last || need.empty() || !(w.lo>0 && t.lo>0)) return;
        conditioned_calls++;
        int parity=sign^((x.length+y.length)&1);
        auto project_on=[&](Int a,Int b,Int lo,Int hi,bool upper) {
            Int r=(upper==(b>a))?hi:lo;
            Wide z=Wide(Q)*a+Wide(r)*b;
            return upper?ceil_q(z,Q+r):floor_q(z,Q+r);
        };
        Pieces common{{0,Int(D)*Q}};
        struct Proj { vector<int> ids;int a,b;bool flip;Int pl,ph,lo,hi; };
        vector<vector<Proj>> projection;
        bool some=false;
        for (int k=first;k<=last;k++) {
            Wide ln,ld,hn,hd;
            if (k<0) {
                ln=Wide(cut(k*(T/F)))*w.lo; ld=t.hi;
                hn=Wide(cut((k+1)*(T/F)))*w.hi; hd=t.lo;
            } else {
                ln=Wide(Q)*Q*w.lo; ld=Wide(cut(-k*(T/F)))*t.hi;
                hn=Wide(Q)*Q*w.hi; hd=Wide(cut(-(k+1)*(T/F)))*t.lo;
            }
            Wide rawlo=ln/ld, rawhi=(hn+hd-1)/hd;
            if (rawlo>high || rawhi<low) continue;
            Int lo=Int(max(Wide(low),rawlo)), hi=Int(min(Wide(high),rawhi));
            check(lo<=hi,"empty conditioned parent ratio");
            some=true;
            if(capture)projection.emplace_back();
            auto ids=shape_ids(k,x,y);
            bool flip=bool((x.length%2)^(parity && k>=0));
            Pieces bins;
            for (auto [a,b]:shape_intersection(ids)) {
                if(flip) {int tmp=a;a=D-b;b=D-tmp;}
                Int left=project_on(knot(x1,a,true),knot(y1,a,true),lo,hi,true);
                Int right=project_on(knot(x0,b,false),knot(y0,b,false),lo,hi,false);
                if(left<right) {
                    bins.push_back({left,right});
                    if(capture)projection.back().push_back({ids,a,b,flip,left,right,lo,hi});
                }
            }
            sort(bins.begin(),bins.end(),[](Range a,Range b){return a.lo<b.lo;});
            Pieces joined;
            for(auto v:bins) {
                if(!joined.empty() && v.lo<=joined.back().hi)joined.back().hi=max(joined.back().hi,v.hi);
                else joined.push_back(v);
            }
            Pieces next;
            size_t i=0,j=0;
            while(i<common.size()&&j<joined.size()) {
                Int a=max(common[i].lo,joined[j].lo), b=min(common[i].hi,joined[j].hi);
                if(a<b)next.push_back({a,b});
                if(common[i].hi<=joined[j].hi)i++;else j++;
            }
            common.swap(next);
            if(common.empty())return;
        }
        if(!some)return; // unreachable in valid bounds, but cannot prove vacuously
        for(auto p:common) {
            bool useful=any_of(need.begin(),need.end(),[&](Range q){return q.hi>p.lo && q.lo<p.hi;});
            if(useful) {
                conditioned_nontrivial++;
                if(capture)for(auto required:need){
                    Int lo=max(p.lo,required.lo),hi=min(p.hi,required.hi);
                    if(lo>=hi)continue;
                    for(const auto& bin:projection){
                        Int cursor=lo;
                        while(cursor<hi){
                            const Proj* best=nullptr;
                            for(auto& z:bin){
                                if(z.pl<=cursor&&cursor<z.ph&&(!best||best->ph<z.ph||
                                    (best->ph==z.ph&&z.b-z.a<best->b-best->a)))best=&z;
                            }
                            check(best!=nullptr,"missing conditioned chain");
                            auto z=*best;
                            Int pmin=cursor,pmax=min(hi,z.ph);
                            auto Plo=[&](int n){return project_on(knot(x1,n,true),knot(y1,n,true),z.lo,z.hi,true);};
                            auto Phi=[&](int n){return project_on(knot(x0,n,false),knot(y0,n,false),z.lo,z.hi,false);};
                            int al=z.a,ah=z.b,bl=z.a,bh=z.b;
                            while(al+1<ah){int m=(al+ah)/2;if(Plo(m)<=pmin)al=m;else ah=m;}
                            while(bl+1<bh){int m=(bl+bh)/2;if(Phi(m)>=pmax)bh=m;else bl=m;}
                            check(z.a<=al&&al<bh&&bh<=z.b&&Plo(al)<=pmin&&pmax<=Phi(bh),"conditioned minimal narrowing");
                            for(int id:z.ids)used_rows.push_back({id,z.flip?D-bh:al,z.flip?D-al:bh,int(pmin/Q),int((pmax+Q-1)/Q)});
                            cursor=pmax;
                        }
                    }
                }
            }
            conditioned_bands++;
            erase_part(need,p.lo,p.hi);
        }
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
        auto ordinary=[&](){
            if ((u||v) && -W*F<=first && first<=last && last<W*F && last-first<256) {
                donate(first,last,x,y,x0,x1,z0,z1);
                donate_conditioned(first,last,x,y,x0,x1,z0,z1,w,t);
            }
        };
        if(move_order<2){ordinary();if(!relevant())return;}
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
            if (-W*F<=start && start<=end && end<W*F && end-start<256) {
                donate(start,end,a,b,l0,l1,v0,v1);
                donate_conditioned(start,end,a,b,l0,l1,v0,v1,w,t);
            }
        };
        auto menus=[&](){
            auto one=[&](int a,int b){restricted(a<0?x:tree[i][a],b<0?y:tree[j][b]);};
            if(move_order==1 ||move_order==2){
                if(x.second>=0&&y.second>=0)one(x.second,y.second);
                if(x.partial>=0&&y.second>=0)one(x.partial,y.second);
                if(x.second>=0&&y.partial>=0)one(x.second,y.partial);
                if(y.second>=0)one(-1,y.second);
                if(x.second>=0)one(x.second,-1);
                if(x.partial>=0&&y.partial>=0)one(x.partial,y.partial);
                if(y.partial>=0)one(-1,y.partial);
                if(x.partial>=0)one(x.partial,-1);
            }else{
                if(x.partial>=0)one(x.partial,-1);
                if(y.partial>=0)one(-1,y.partial);
                if(x.partial>=0&&y.partial>=0)one(x.partial,y.partial);
                if(x.second>=0)one(x.second,-1);
                if(y.second>=0)one(-1,y.second);
                if(x.second>=0&&y.partial>=0)one(x.second,y.partial);
                if(x.partial>=0&&y.second>=0)one(x.partial,y.second);
                if(x.second>=0&&y.second>=0)one(x.second,y.second);
            }
        };
        if(move_order!=3){menus();if(!relevant())return;}
        if(move_order==2){ordinary();if(!relevant())return;}
        auto extend_x=[&](){
            if (last<W*F && (!v || Wide(Q)*x0.width().hi <
                        Wide(low)*tree[j][y.prev].segments[box.y.a].width().hi)) {
                if(move_order==1||move_order==3)for(int a=x.end;a-->x.first;)visit(a,v);
                else for(int a=x.first;a<x.end;a++)visit(a,v);
            }
        };
        auto extend_y=[&](){
            if (first>=-W*F && (!u || Wide(low)*y0.width().hi <=
                           Wide(Q)*tree[i][x.prev].segments[box.x.a].width().hi)) {
                if(move_order==1||move_order==3)for(int b=y.end;b-->y.first;)visit(u,b);
                else for(int b=y.first;b<y.end;b++)visit(u,b);
            }
        };
        if(x.length+y.length<depth){
            if(move_order==1||move_order==3){extend_y();extend_x();}
            else {extend_x();extend_y();}
        }
        if(move_order==3){if(!relevant())return;menus();if(!relevant())return;ordinary();}
    }

    bool proof(int level) {
        if(!supported_shape(i,box.x.a,box.x.b)||!supported_shape(j,box.y.a,box.y.b)) {
            skipped_shape_boxes++;
            return true;
        }
        calls++;
        peak=max(peak,Int(level));
        low=cut(box.k.a); high=cut(box.k.b);
        if(tiered){
            // First consume guaranteed coverage from live locally proved
            // donor runs. If residual remains, use the captured frontier,
            // then the broader candidate. Every segment still uses exactly
            // the original verifier geometry and is recorded as a dependency.
            donor_mode=2;
            visit(0,0);
            if(!proved_only&&!need.empty()&&demanded_view){
                donor_mode=3; visit(0,0);
            }
            if(!proved_only&&!need.empty()&&frontier_tier&&!preferred.empty()){
                donor_mode=1;
                visit(0,0);
            }
            if(!proved_only&&!preferred_only&&!need.empty()){
                donor_mode=0;
                visit(0,0);
            }
            donor_mode=0;
        }else visit(0,0);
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
        else {failure_need=need;return false;}
        Query l{i,j,sign,left,0,0,need}, r{i,j,sign,right,0,0,need};
        return l.proof(level+1) && r.proof(level+1);
    }
};

#include <chrono>
#include <limits>
int main(int argc,char**argv)try{
 check(argc==9,"chart rows safe_states S depth mode modulus remainder; RISK_TARGETS exact atom list");
 S=stoi(argv[4]);depth=stoi(argv[5]);int mode=stoi(argv[6]),mod=stoi(argv[7]),rem=stoi(argv[8]); // maxrows through env
 check(1<=S&&S<=128&&1<=depth&&depth<=8&&mode>=0&&mode<=2&&mod>0&&0<=rem&&rem<mod,"params");
 long maxrows=getenv("RISK_MAXROWS")?stol(getenv("RISK_MAXROWS")):std::numeric_limits<long>::max();double maxsec=getenv("RISK_SECONDS")?stod(getenv("RISK_SECONDS")):1e20;
 load(argv[1],argv[2]);check(F==1,"F");load_shape_mask();vector<unsigned char> safe(N);ifstream ff(argv[3]);int i;while(ff>>i){check(0<=i&&i<N,"safe state");safe[i]=1;}check(ff.eof(),"safe read");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 long long riskrows=0,safe_rows=0,tot=0,passed=0,fail=0,atoms=0,failatoms=0;auto start=std::chrono::steady_clock::now();
 auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};
 vector<int> tasks; vector<Row> demands;
 const char* path=getenv("RISK_TARGETS");check(path!=nullptr,"exact atom target file mandatory");
 ifstream f(path);check(bool(f),"target file");string line;long long selected_atoms=0; int prevrow=-1;
 while(getline(f,line)){
   istringstream in(line);int r,n;check(bool(in>>r>>n)&&prevrow<r&&r<int(table.size())&&n>0&&n<=D,"target row or order");
   prevrow=r;Row v;int prev=-1,run=0;for(int c=0;c<n;c++){
     int z;check(bool(in>>z)&&prev<z&&z<D&&any_of(table[r].begin(),table[r].end(),[&](auto b){return b.a<=z&&z<b.b;}),"target atom missing or unordered");
     if(c&&prev+1!=z){v.push_back({run,prev+1});run=z;}else if(!c)run=z;prev=z;
   }v.push_back({run,prev+1});check((in>>ws).eof(),"target trailing");tasks.push_back(r);demands.push_back(move(v));selected_atoms+=n;
 }check(f.eof(),"target EOF");cerr<<"SELECTIVE selected "<<tasks.size()<<" atoms "<<selected_atoms<<endl;
 vector<ofstream> logs(omp_get_max_threads());
 const char* depdir=getenv("RISK_DEP_DIR");check(depdir!=nullptr,"RISK_DEP_DIR");
 for(int t=0;t<int(logs.size());t++){logs[t].open(string(depdir)+"/dep."+to_string(t),ios::binary);check(bool(logs[t]),"dep open");}
 vector<vector<int>> deleted(tasks.size());vector<unsigned char> complete(tasks.size(),0);long long removed=0,restored=0,queries=0,empty=0;
 #pragma omp parallel for schedule(dynamic,16)
 for(long ix=0;ix<long(tasks.size());ix++){
  if(elapsed()>=maxsec)continue;int r=tasks[ix],g=r/W,k=r%W-W,ii=g/2/N,jj=g/2%N; // ratio/orientation decoded as in fixed verifier
  auto proof=[&](const Row&t){Query q{ii,jj,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};for(auto [a,b]:t)q.need.push_back({a*Q,b*Q});failure_need.clear();size_t save=used_rows.size();bool good=q.proof(0);if(!good)used_rows.resize(save);return good;};
  used_rows.clear();Row v=demands[ix];long n=0;for(auto[a,b]:v)n+=b-a;
  vector<unsigned char> live(D),orig(D);for(auto[a,b]:v)for(int z=a;z<b;z++)live[z]=orig[z]=1;
  auto runs=[&](){Row rr;for(int a=0;a<D;){if(!live[a]){a++;continue;}int b=a+1;while(b<D&&live[b])b++;rr.push_back({a,b});a=b;}return rr;};
  long qn=1,back=0;bool initial=proof(v),ok=initial;
  // Remove only atoms intersecting a concrete residual; all remaining bands
  // must then pass the entire exact query. This is sufficient-candidate
  // pruning, not a necessary spectral or uniform-language exclusion.
  while(!ok){
   int rm=0;for(auto z:failure_need){int a=max(0,int(z.lo/Q)),b=min(D,int((z.hi+Q-1)/Q));for(int t=a;t<b;t++)if(live[t]){live[t]=0;rm++;}}
   check(rm>0,"missing residual deletion");v=runs();if(v.empty()){ok=true;break;}qn++;ok=proof(v);
   if(elapsed()>=maxsec)break;
  }
  if(!ok)continue;
  // Reprove every removed atom individually against the SAME frozen donors.
  // Passing singletons can be unioned with the proved retained intervals.
  bool timeout=false;for(int z=0;z<D;z++)if(orig[z]&&!live[z]){if(elapsed()>=maxsec){timeout=true;break;}qn++;if(proof(Row{{z,z+1}})){live[z]=1;back++;}}
  if(timeout)continue;
  for(int z=0;z<D;z++)if(orig[z]&&!live[z])deleted[ix].push_back(z);complete[ix]=1;
  // Each retained row is the union of the final successful whole-row proof and successful singleton proofs.
  sort(used_rows.begin(),used_rows.end(),[](auto a,auto b){return tie(a.parent_lo,a.parent_hi,a.row,a.lo,a.hi)<tie(b.parent_lo,b.parent_hi,b.row,b.lo,b.hi);});
  vector<Capture> merged;for(auto c:used_rows){check(0<=c.row&&c.row<int(table.size())&&0<=c.lo&&c.lo<c.hi&&c.hi<=D&&0<=c.parent_lo&&c.parent_lo<c.parent_hi&&c.parent_hi<=D,"dep range");if(!merged.empty()&&merged.back().row==c.row&&merged.back().parent_lo==c.parent_lo&&merged.back().parent_hi==c.parent_hi&&c.lo<=merged.back().hi)merged.back().hi=max(merged.back().hi,c.hi);else merged.push_back(c);}
  int count=merged.size();auto& out=logs[omp_get_thread_num()];out.write((char*)&r,4);out.write((char*)&count,4);for(auto c:merged){out.write((char*)&c.row,4);out.write((char*)&c.lo,4);out.write((char*)&c.hi,4);out.write((char*)&c.parent_lo,4);out.write((char*)&c.parent_hi,4);}check(bool(out),"dep write");
  #pragma omp critical
  {tot++;atoms+=n;passed+=deleted[ix].empty();fail+=!deleted[ix].empty();failatoms+=deleted[ix].size();removed+=deleted[ix].size();restored+=back;queries+=qn;empty+=deleted[ix].size()==size_t(n);if(tot%128==0)cerr<<"processed "<<tot<<" fully retained "<<passed<<" trimmed "<<fail<<" deleted "<<removed<<" restored "<<restored<<" elapsed "<<elapsed()<<endl;}
 }
 for(long ix=0;ix<long(tasks.size());ix++)if(complete[ix]&&(!getenv("RISK_ONLY_CHANGED")||!deleted[ix].empty())){cout<<tasks[ix]<<" "<<deleted[ix].size();for(int z:deleted[ix])cout<<" "<<z;cout<<"\n";}
 if(const char* path=getenv("RISK_UNFINISHED")){ofstream f(path);for(long ix=0;ix<long(tasks.size());ix++)if(!complete[ix]){f<<tasks[ix]<<" ";long n=0;for(auto[a,b]:demands[ix])n+=b-a;f<<n;for(auto[a,b]:demands[ix])for(int z=a;z<b;z++)f<<" "<<z;f<<"\n";}check(bool(f),"unfinished receipt");}
 cerr<<"DELETION deleted "<<removed<<" restored "<<restored<<" queries "<<queries<<" emptyrows "<<empty<<" selected "<<tasks.size()<<endl;
 cerr<<"FINAL risk_rows "<<riskrows<<" safe_rows "<<safe_rows<<" tested "<<tot<<" passed "<<passed<<" failed "<<fail<<" atoms "<<atoms<<" failure_row_atoms "<<failatoms<<" seconds "<<elapsed()<<endl;return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
