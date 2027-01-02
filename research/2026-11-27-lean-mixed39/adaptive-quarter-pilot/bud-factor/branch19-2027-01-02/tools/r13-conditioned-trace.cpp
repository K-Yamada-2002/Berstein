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
int G=1;
unordered_map<int,Row> fixed_rows;
vector<unsigned char> subdivision;
int partition(int base){return subdivision.empty()?G:subdivision[base];}
int axis_mode=0;
int partL(int r){return axis_mode==2?1:partition(r);}
int partR(int r){return axis_mode==1?1:partition(r);}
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

struct Capture { int row, lo, hi; };
vector<Capture> used_rows;
bool capture=false;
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
    // Direct intersection test for q'=(a q+c)/(b q+d) in a
    // destination cell. No rounded q' endpoints enter the comparison.
    vector<int> bins(int parent,const Axis&child,Param p,int grid)const{
      auto &source=sides[parent];auto &target=sides[child.state];
      Int q0=shape(source,p.a),q1=shape(source,p.b);
      struct R{Wide n,d;};
      auto eval=[&](Int q){return R{Wide(q)*child.f.a+Wide(Q)*child.f.c,
                                  Wide(q)*child.f.b+Wide(Q)*child.f.d};};
      R lo=eval(q0),hi=eval(q1);
      check(lo.d>0&&hi.d>0,"shape denominator");
      if(lo.n*hi.d>hi.n*lo.d)swap(lo,hi);
      check(lo.n*Q>=Wide(target.shape.lo)*lo.d&&hi.n*Q<=Wide(target.shape.hi)*hi.d,"shape image");
      vector<int> match;
      for(int k=0;k<grid;k++){
          Int l=target.shape.lo+Int(Wide(target.shape.hi-target.shape.lo)*k/grid),
              h=target.shape.lo+Int(Wide(target.shape.hi-target.shape.lo)*(k+1)/grid);
          if(lo.n*Q<=Wide(h)*lo.d&&hi.n*Q>=Wide(l)*hi.d)match.push_back(k);
      }
      check(!match.empty(),"no shape bin");
      return match;
    }
    Row fixed_donor(int k,const Axis&x,const Axis&y)const{
      int parity=sign^((x.length+y.length)&1);
      int base=(2*(k<0?x.state*N+y.state:y.state*N+x.state)+parity+1)*W*F+(k<0?k:-1-k);
      int r=owner[base],gx=k<0?partL(r):partR(r),gy=k<0?partR(r):partL(r);
      auto a=bins(i,x,box.x,gx),b=bins(j,y,box.y,gy);
      vector<unsigned char> live(D,1);
      for(int u:a)for(int v:b){
        int id=r*G*G+(k<0?u*G+v:v*G+u);
        check(G==1&&id==r,"full table key");
        vector<unsigned char> allowed(D,0);
        for(auto [l,h]:table[r])for(int z=l;z<h;z++)allowed[z]=1;
        for(int z=0;z<D;z++)live[z]&=allowed[z];
      }
      Row result;
      for(int j=0;j<D;){while(j<D&&!live[j])j++;int l=j;while(j<D&&live[j])j++;if(l<j)result.push_back({l,j});}
      return result;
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

            if(l<h && any_of(need.begin(),need.end(),[&](Range z){return z.lo<h && l<z.hi;})){
                cout<<"D "<<(x.word.empty()?"-":x.word)<<" "<<(y.word.empty()?"-":y.word)<<" "<<x.state<<" "<<y.state<<" "<<first<<" "<<last<<" "<<a<<" "<<b<<" "<<l<<" "<<h<<"\n";
            }
            erase_part(need,l,h);
            offered++;
        };
        auto intersect_rows=[&](auto&& self,int k,int a,int b)->void {
            if (need.empty()) return;
            if (k>last) { donor(a,b); return; }
            int next=k+1;
            for (auto [l,h]:fixed_donor(k,x,y)) {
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
        struct Proj { int k,a,b;Int lo,hi; };
        vector<Proj> projection;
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
            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            int id=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
            bool flip=bool((x.length%2)^(parity && k>=0));
            Pieces bins;
            for (auto [a,b]:fixed_donor(k,x,y)) {
                if(flip) {int tmp=a;a=D-b;b=D-tmp;}
                Int left=project_on(knot(x1,a,true),knot(y1,a,true),lo,hi,true);
                Int right=project_on(knot(x0,b,false),knot(y0,b,false),lo,hi,false);
                if(left<right) {
                    bins.push_back({left,right});
                    projection.push_back({k,a,b,left,right});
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
                cout<<"C "<<(x.word.empty()?"-":x.word)<<" "<<(y.word.empty()?"-":y.word)
                    <<" "<<x.state<<" "<<y.state<<" "<<first<<" "<<last<<" "<<p.lo<<" "<<p.hi<<"\n";
                for(int k=first;k<=last;k++){
                    int n=0;for(auto z:projection)if(z.k==k)n++;
                    cout<<"P "<<k<<" "<<n;
                    for(auto z:projection)if(z.k==k)cout<<" "<<z.a<<" "<<z.b<<" "<<z.lo<<" "<<z.hi;
                    cout<<"\n";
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
        if ((u||v) && -W*F<=first && first<=last && last<W*F && last-first<256) {
            donate(first,last,x,y,x0,x1,z0,z1);
            donate_conditioned(first,last,x,y,x0,x1,z0,z1,w,t);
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
            if (-W*F<=start && start<=end && end<W*F && end-start<256) {
                donate(start,end,a,b,l0,l1,v0,v1);
                donate_conditioned(start,end,a,b,l0,l1,v0,v1,w,t);
            }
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
        if(!supported_shape(i,box.x.a,box.x.b)||!supported_shape(j,box.y.a,box.y.b)) {
            skipped_shape_boxes++;
            return true;
        }
        calls++;
        peak=max(peak,Int(level));
        low=cut(box.k.a); high=cut(box.k.b);
        cout<<"B "<<i<<" "<<j<<" "<<sign<<" "<<shape(sides[i],box.x.a)<<" "<<shape(sides[i],box.x.b)
            <<" "<<shape(sides[j],box.y.a)<<" "<<shape(sides[j],box.y.b)<<" "<<low<<" "<<high<<"\n";
        visit(0,0);
        if (need.empty()) { cout<<"E\n"; return true; }
        // The order of bisection is heuristic. Both closed halves must pass.
        Box left=box,right=box;
        auto gap=[](int i,Param p) {
            return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
        };
        Wide dx=Wide(Q)*gap(i,box.x);
        Wide dy=Wide(low)*gap(j,box.y);
        Wide dk=box.k.can_split()?Wide(Q)*4*(high-low):0;
        auto split=[](Param& a,Param& b) {a.b=b.a=a.a+(a.b-a.a)/2;};
        if (dk>0 && dk>=max(dx,dy)) { split(left.k,right.k); cout<<"S 2 "<<cut(left.k.b)<<"\n"; }
        else if (dx>0 && dx>=dy) { split(left.x,right.x); cout<<"S 0 "<<shape(sides[i],left.x.b)<<"\n"; }
        else if (dy>0) { split(left.y,right.y); cout<<"S 1 "<<shape(sides[j],left.y.b)<<"\n"; }
        else return false;
        Query l{i,j,sign,left,0,0,need}, r{i,j,sign,right,0,0,need};
        return l.proof(level+1) && r.proof(level+1);
    }
};

#include <chrono>
int main(int argc,char**argv)try{
 check(argc==8,"chart rows S depth modulus remainder maxrows");S=stoi(argv[3]);depth=stoi(argv[4]);int mod=stoi(argv[5]),rem=stoi(argv[6]);long maxrows=stol(argv[7]);check(1<=S&&S<=128&&1<=depth&&depth<=12&&mod>0&&0<=rem&&rem<mod&&maxrows>0,"params");G=1;load(argv[1],argv[2]);load_shape_mask();tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 int begin=getenv("FULL_START")?stoi(getenv("FULL_START")):0,end=getenv("FULL_END")?stoi(getenv("FULL_END")):int(table.size());check(0<=begin&&begin<end&&end<=int(table.size()),"range");cerr<<"RANGE "<<begin<<" "<<end<<endl;vector<int> tasks;long long nonempty=0;for(int r=begin;r<end;r++)if(!table[r].empty()){nonempty++;if(r%mod==rem&&tasks.size()<size_t(maxrows))tasks.push_back(r);}
 if(const char* p=getenv("TARGET_ROWS")){tasks.clear();istringstream in(p);int r;while(in>>r){check(0<=r&&r<int(table.size())&&!table[r].empty(),"selected root");tasks.push_back(r);}nonempty=tasks.size();}
 auto start=std::chrono::steady_clock::now();auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};double deadline=getenv("FULL_SECONDS")?stod(getenv("FULL_SECONDS")):1e20;
 vector<vector<int>> failed(tasks.size());vector<unsigned char> done(tasks.size());long long count=0,pass=0,atoms=0,bad=0,single=0;
 #pragma omp parallel for schedule(dynamic,32)
 for(long k=0;k<long(tasks.size());k++){if(elapsed()>=deadline)continue;int r=tasks[k],g=r/W,b=r%W-W;auto proof=[&](Row v){Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{b*T,(b+1)*T}},0,0,{}};for(auto[a,h]:v)q.need.push_back({a*Q,h*Q});return q.proof(0);};
  cout<<"R "<<r<<"\n"; long n=0;for(auto[a,b]:table[r])n+=b-a;bool ok=proof(table[r]);long sub=0;
  if(!ok){for(auto[a,b]:table[r])for(int z=a;z<b;z++){if(!proof(Row{{z,z+1}}))failed[k].push_back(z);sub++;}}
  done[k]=1;
  #pragma omp critical
  {count++;pass+=failed[k].empty();atoms+=n;bad+=failed[k].size();single+=sub;if(count%1024==0)cerr<<"processed "<<count<<" passed "<<pass<<" bad_atoms "<<bad<<" elapsed "<<elapsed()<<endl;}
 }
 for(long k=0;k<long(tasks.size());k++)if(done[k]&&!failed[k].empty()){cout<<tasks[k]<<" "<<failed[k].size();for(int z:failed[k])cout<<" "<<z;cout<<"\n";}
 cerr<<"FINAL nonempty "<<nonempty<<" selected "<<tasks.size()<<" checked "<<count<<" passed "<<pass<<" atoms "<<atoms<<" bad_atoms "<<bad<<" singleton_queries "<<single<<" seconds "<<elapsed()<<endl;
 return count==long(tasks.size())&&count==pass?0:2;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
