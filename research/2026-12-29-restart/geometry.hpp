// Additional, ordinary-history landings for a preimage left by the
// 11-rule trial. Included below the original verifier to reuse the
// audited table, graph, ranks, activations, cuts and arithmetic.
#include <unordered_map>
#include <deque>

namespace rescue {
// Keep the ordinary state even when a table menu limits the next digit.
// The two empty-live entries 1 and 32 represent the entrances.
struct Vertex {
    int i;
    array<int,3> next;
    vector<pair<int,int>> prev;
    vector<string> live;
    Range shape;
    int budget, limited;
};
vector<Vertex> G;
Range base_range(int i) {
    if(i==1)return {8*Q/13,8*Q/13+1};
    if(i==32)return {10*Q/13,10*Q/13+1};
    return {2*Q,-1};
}
Range meet(Range a,Range b){return {max(a.lo,b.lo),min(a.hi,b.hi)};}
bool none(Range a){return a.lo>a.hi;}
void include(Range& a,Range b){
    a.lo=min(a.lo,b.lo);a.hi=max(a.hi,b.hi);
}
Range apply_digit(Range a,int d){
    return {floor_q(Wide(Q)*Q,d*Q+a.hi),ceil_q(Wide(Q)*Q,d*Q+a.lo)};
}
// Compute the longest initial active run of a residual. We may use
// rank <= that length only for a suffix of a core in budgets(). A
// restriction making the first digit impossible discharges this duty.
int allowance(int i, const vector<string>& words) {
    int cost=19;
    for (const auto& w:words) {
        check(!w.empty(),"completed duty");
        if (sides[i].next.at(w.front()-'1')<0) continue;
        int j=i,run=0;
        for (char c:w) {
            if (!(digit(j)&(1<<(c-'0')))) break;
            j=sides[j].next.at(c-'1');
            check(j>=0,"active step");
            ++run;
        }
        if (run) {
            bool found=false;
            for (const auto& r:rules) {
                int t=r.start;
                for (int k=0;k<int(r.core.size());k++) {
                    if ((t==i||sides[t].partial==i) && w.substr(0,run)==r.core.substr(k))
                        found=true;
                    t=sides[t].next.at(r.core[k]-'1');
                }
            }
            if(!found)return 0;
        }
        cost=min(cost,run);
    }
    return cost;
}
// Every entry is (ordinary state, suffix after the old post).
#include "specialization.inc"

void vertices(){
    vector<set<string>> banwords(34);
    // The new forbidden paths specialize some of the old alarms.
    // Check every old rule against the generating data in post.py.
    // In particular a narrower source set is allowed for rule 9.
    put_bans(banwords);
    auto number=[](int i,const set<string>&live){
        vector<string> w(live.begin(),live.end());
        for(int k=0;k<int(G.size());k++)if(G[k].i==i&&G[k].live==w)return k;
        int v=G.size(),j=sides.at(i).partial;
        int cost=allowance(i,w),limited=j<0?0:allowance(j,w);
        G.push_back({i,{-1,-1,-1},{},w,{0,Q},cost,limited});
        return v;
    };
    for(int i=0;i<34;i++)number(i,{});
    for(int v=0;v<int(G.size());v++){
        int i=G[v].i;
        auto words=banwords[i];
        words.insert(G[v].live.begin(),G[v].live.end());
        for(int d=1;d<=3;d++){
            int j=sides[i].next[d-1];if(j<0)continue;
            set<string>w;
            for(auto&q:words)if(q[0]=='0'+d)w.insert(q.substr(1));
            if(w.count(""))continue;
            int dest=number(j,w);
            G[v].next[d-1]=dest;
            G[dest].prev.emplace_back(v,d);
        }
    }
    // Every iteration contains every actual shape by induction on
    // iteration count. Include the finite stems again at each step.
    for(int k=0;k<24;k++){
        vector<Range> bounds;
        for(int v=0;v<int(G.size());v++){
            Range b=base_range(v);
            for(auto [p,d]:G[v].prev)if(!none(G[p].shape))include(b,apply_digit(G[p].shape,d));
            bounds.push_back(b);
        }
        for(size_t v=0;v<G.size();v++)G[v].shape=bounds[v];
    }
    int edges=0,live=0;
    for(auto& g:G){
        edges+=int(g.prev.size());
        live+=!none(g.shape);
    }
    check(G.size()==110&&edges==274&&live==100,"background");
    verify_graph();
}
// H for unnormalized continued fractions, Z for normalized positions.
// Z is a power of two and may change after a rewind or a shift.
// Every group computes Z before using it, and after visiting a subgroup
// the caller only returns or starts another group.
constexpr Int H=Int(1)<<59;
Int Z=Q;
constexpr Matrix one{1,0,0,1};
Matrix append(Matrix x,int d){return {x.b,x.a+d*x.b,x.d,x.c+d*x.d};}
Matrix prepend(int d,Matrix x){return {x.c,x.d,x.a+d*x.c,x.b+d*x.d};}
Range image_H(Matrix x,Range v){
    auto eval=[&](Int t,bool up){
        Wide p=Wide(x.a)*t+Wide(x.b)*Q,q=Wide(x.c)*t+Wide(x.d)*Q;
        Wide a=(p*Q)/q,b=(p*Q)%q;
        return Int(a*(H/Q)+(b*(H/Q)+(up?q-1:0))/q);
    };
    return {min(eval(v.lo,false),eval(v.hi,false)),max(eval(v.lo,true),eval(v.hi,true))};
}
Int down(Wide x,Int d){return x>=0?Int(x/d):-Int((-x+d-1)/d);}
Int up(Wide x,Int d){return -down(-x,d);}
Range diff(Range a,Range b){return {a.lo-b.hi,a.hi-b.lo};}
Range over(Range p,Range q){ // ratio, scaled by Z
    return {down(Wide(p.lo)*Z,p.lo<0?q.lo:q.hi),up(Wide(p.hi)*Z,p.hi<0?q.hi:q.lo)};
}
Range product(Range p,Range q){ // p in Z units, positive q in Q units
    return {down(Wide(p.lo)*(p.lo<0?q.hi:q.lo),Q),up(Wide(p.hi)*(p.hi<0?q.lo:q.hi),Q)};
}
// (1 + r a)/(1 + r b), a,b in H units. Monotone in r for any fixed a,b.
Range factor(Range r,Range a,Range b){
    auto f=[](Int t,Int u,bool hi){
        Wide v=Wide(t)*u;
        return H+(hi?ceil_q(v,Q):floor_q(v,Q));
    };
    auto at=[&](Int t){
        return Range{floor_q(Wide(Q)*f(t,a.lo,false),f(t,b.hi,true)),
                     ceil_q(Wide(Q)*f(t,a.hi,true),f(t,b.lo,false))};
    };
    Range z=at(r.lo);include(z,at(r.hi));return z;
}
int weight(int v,int d) {
    int i=G[v].i;
    // Fixed positive edge weights. They depend only on the ordinary history.
    return 1+(d==2 && (i==4||i==5||i==6||i==15||i==16||i==17||i==24)?30:0);
}
struct Old {
    int i,v,back,flip;
    Range r;
    Matrix U;
    bool origin=false;
    Int pivot=-1;
    int mass=0;
};
// For long backsteps divide normalized coordinates on *both*
// arms by s^2. Use the determinant for the rescaled denominator.
Int shrink=1;
Range rescaled_length(const Old& x) {
    Int c=x.U.c,d=x.U.d;
    if(d>shrink*(Int(1)<<18))return {0,0};
    auto z=[&](Range p) {
        return Range{floor_q(Wide(c)*p.lo+Wide(d)*Q,shrink),
                     ceil_q(Wide(c)*p.hi+Wide(d)*Q,shrink)};
    };
    const auto &i=sides[x.i];
    auto a=z(i.m),b=z(i.M);
    auto w=diff(i.M,i.m);
    auto l=floor_q(Wide(w.lo)*H,a.hi),h=ceil_q(Wide(w.hi)*H,a.lo);
    return {floor_q(Wide(l)*Q,b.hi),ceil_q(Wide(h)*Q,b.lo)};
}
Range scale_down(Int v){
    Wide sq=Wide(shrink)*shrink;
    return {Int(v/sq),Int((v+sq-1)/sq)};
}
// Physical widths before the common 1/q^2.
Range spanH(const Old&x) {
    auto a=image_H(x.U,sides[x.i].m),b=image_H(x.U,sides[x.i].M);
    if(x.back%2)swap(a,b);
    auto f=[](Int r,Int t,bool hi){
        return H+(hi?ceil_q(Wide(r)*t,Q):floor_q(Wide(r)*t,Q));
    };
    auto w=rescaled_length(x);
    if(w.lo<=0)return {0,H};
    return {floor_q(Wide(floor_q(Wide(w.lo)*H,f(x.r.hi,a.hi,true)))*H,f(x.r.hi,b.hi,true)),
            ceil_q(Wide(ceil_q(Wide(w.hi)*H,f(x.r.lo,a.lo,false)))*H,f(x.r.lo,b.lo,false))};
}
struct End{int root;Int p,q;};
vector<vector<End>> past;
void starts(){
    past.resize(G.size());
    auto gen=[&](auto&& self,int v,int root,Int p,Int q)->void{
        if(q>160)return;
        past[v].push_back({root,p,q});
        for(int d=1;d<=3;d++)if(int t=G[v].next[d-1];t>=0)
            self(self,t,root,q,d*q+p);
    };
    gen(gen,1,1,8,13);gen(gen,32,32,10,13);
}
// If either arm is fixed at the entrance, test the width ratio
// using the exact root denominator. If denominators above 160
// are impossible, enumerate all shorter compatible pasts.
bool impossible(const Old& x,const Old& y,Range t){
    if(!x.origin&&!y.origin)return false;
    shrink=min(x.U.d,y.U.d);
    auto X=spanH(x),Y=spanH(y);
    shrink=1;
    auto below=[&](Int q){return Wide(t.lo)*X.lo*1000*q*q>Wide(Q)*Y.hi*1001*169;};
    auto above=[&](Int p){return Wide(t.hi)*X.hi*1000*169<Wide(Q)*Y.lo*999*p*p;};
    if(x.origin&&y.origin)return x.v==y.v||below(13)||above(13);
    if(!(x.origin?below(161):above(161)))return false;
    const Old& u=x.origin?y:x;int root=x.origin?x.v:y.v;
    for(auto [j,p,q]:past[u.v]){
        if(j==root||q*u.r.lo>p*Q||p*Q>q*u.r.hi)continue;
        if(x.origin){
            if(!below(q)&&Wide(t.hi)*X.hi*1000*q*q>=Wide(Q)*Y.lo*999*169)return false;
        }else {
            if(!above(q)&&Wide(t.lo)*X.lo*1000*169<=Wide(Q)*Y.hi*1001*q*q)return false;
        }
    }
    return true;
}
bool take_x(const Old& x,const Old& y,Range t,int mode) {
    if(mode<2)return x.back<y.back||(mode==0&&x.back==y.back);
    Int u=x.U.d,v=y.U.d;
    while(max(u,v)>Int(1)<<37){u=(u+1)/2;v=(v+1)/2;}
    if(mode==2)return u<=v;
    if(mode==3)return Wide(u)*u*Q<=Wide(v)*v*t.hi;
    if(mode==4)return Wide(u)*u*Q<=Wide(v)*v*t.hi*4;
    if(mode==5)return Wide(u)*u*Q*4<=Wide(v)*v*t.hi;
    Int a=sides[x.i].M.hi-sides[x.i].m.lo;
    Int b=sides[y.i].M.hi-sides[y.i].m.lo;
    return Wide(u)*u*b<=Wide(v)*v*ceil_q(Wide(t.hi)*a,Q);
}
struct Arm {
    int v,n,i,cost,mass;
    Matrix V;
    Range l,h,w; Int center;
    bool flip;
    bool valid;
    // x.i is the parent chart. U restores the old ending from the
    // ancestor v of x. V describes a proposed ending from that ancestor.
    // i is its ordinary chart, or a permitted partial chart.
    Arm(const Old&x,int state,int k,Matrix f,int extra=-1,int credit=0):v(state),n(k),mass(credit),V(f){
        flip=x.flip^((n+x.back)&1);
        valid=false;
        auto a=image_H(x.U,sides[x.i].m),b=image_H(x.U,sides[x.i].M);
        i=extra<0?G[v].i:extra;
        cost=extra<0?G[v].budget:G[v].limited;
        if(extra>=0)check(extra==sides[G[v].i].partial,"menu");
        auto p=image_H(f,sides[i].m),q=image_H(f,sides[i].M);
        if(x.back%2)swap(a,b);
        if(n%2)swap(p,q);
        auto delta=shrink>1?rescaled_length(x):diff(b,a),e=diff(q,p);
        // Skipping an offer is harmless. This lower bound limits
        // the absolute unscaled coordinates of a replacement.
        if(delta.lo<=Z/2||e.lo<=0)return;
        auto coord=[&](Range z){
            return product(over(diff(z,a),delta),factor(x.r,b,z));
        };
        center=(p.lo+q.hi)/2;
        if(x.pivot>=0){
            Range c{x.pivot,x.pivot};
            auto t=product(over(diff(p,c),delta),factor(x.r,a,c));
            l=product(t,factor(x.r,b,p));
            auto u=product(over(diff(q,c),delta),factor(x.r,a,c));
            h=product(u,factor(x.r,b,q));
            if(x.flip^(x.back%2)){swap(l,h);l={-l.hi,-l.lo};h={-h.hi,-h.lo};}
        }else{
            l=coord(p);h=coord(q);
            if(x.flip^(x.back%2)){
                auto cut=scale_down(Z);
                swap(l,h);l=diff(cut,l);h=diff(cut,h);
            }
        }
        w=product(product(over(e,delta),factor(x.r,a,p)),factor(x.r,b,q));
        valid=w.lo>0;
    }
};
struct Stats{
    Int calls=0,groups=0,visits=0,moves=0,donations=0,leaves=0,whole=0;
    int back=0,depth=0;
} all;
int cap,back,depthlim,submax,maxpairs,centerDepth;
Int pivots=0,mapped=0;
// A restart never uses a compulsory alarm or a cut cell, even when
// the cut is partial or the corresponding history does not match.
// Noncompulsory alarms are superseded by allowance() on the *actual*
// residuals; the new hand is not subject to old length restrictions.
bool ok_to_land(int row,int z,int cost){
    if(!R[row][z]||R[row][z]>cost)return false;
    for(auto &f:flags[row])if(f.z==z&&f.bit==1)return false;
    for(auto b:hist.bans[row])if(b[0]==z)return false;
    return true;
}

unordered_map<int,Row> cache;
vector<bool> clean;
const Row& bands(int id,int cost){
    if(cost>=complete[id]&&clean[id])return table[id];
    check(1<=cost&&cost<=19,"rank bound");
    auto [it,new_entry]=cache.try_emplace(id*20+cost);
    if(new_entry){
        auto &r=it->second;
        for(auto [l,h]:table[id])for(int i=l;i<h;i++)if(ok_to_land(id,i,cost)){
            if(r.empty()||r.back().b<i)r.push_back({i,i+1});
            else r.back().b=i+1;
        }
    }
    return it->second;
}
void fast(){
    clean.resize(table.size());
    for(int i=0;i<int(table.size());i++)
        clean[i]=hist.bans[i].empty()&&none_of(flags[i].begin(),flags[i].end(),[](const auto& f){return f.bit==1;});
}

} // namespace rescue
