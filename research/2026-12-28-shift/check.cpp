// Derived from ../2026-12-28-escape/check.cpp. Keep the ordinary policy
// and strengthen a single path when its specified past is present.
// Conditional exclusions are checked on both new and old landing paths.
#include "../2026-12-25-revisable/reroute/routes.hpp"
#include "../2026-12-25-revisable/reroute/replace.hpp"
#include <set>
#include <ctime>

#include "history.hpp"
struct Rule {
    set<int> source;
    bool activated;
    int start;
    string core, post;
    vector<string> alternatives;
};
vector<Rule> rules;
struct Flag {
    int id,z,side,count,bit,rule;
    string rest;
};
vector<vector<Flag>> flags;
map<pair<int,string>,int> prefix;
int isrc, jsrc, rank0;

int signature(int key,const string& text) {
    if(text.empty() && key>=0) return 1; // every hand
    int pos=int(prefix.size())+1;
    check(pos<31,"too many signatures");
    return prefix.emplace(make_pair(key,text),1<<pos).first->second;
}
bool possible(const Rule& rule,int state) {
    for(int i:rule.source)
        if(i==state || sides[i].partial==state) return true;
    return false;
}
void label() {
    for(int i=0;i<N;i++) for(size_t u=0;u<tree[i].size();u++) {
        const auto &w=word[i][u];
        int bits=1,t=i;
        for(int k=0;k<int(w.size());k++) {
            if(k>0) {
                auto p=prefix.find({t,w.substr(k)});
                if(p!=prefix.end()) bits|=p->second;
            }
            // An activating 2 has to be part of this hand. It can be
            // the very first digit, including from a restricted menu.
            if(w[k]=='2' && sides[t].next[1]==17) {
                for(int j=0;j<int(rules.size());++j) {
                    if(!rules[j].activated || !possible(rules[j],t))continue;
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
// When active the last alarm must avoid the core itself. If the
// originating past does not match, the original three endings suffice.
bool enhanced=false;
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
map<array<int,7>,Row> offers;
int good=0, cutoff=6;
// Unused with the original depth of eight. For longer replacements
// retain the number of terminal monitored digits after interior cuts.
vector<vector<int>> ending;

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
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    int u=int(&x-tree[isrc].data()),v=int(&y-tree[jsrc].data());
    auto a=P[isrc][u],b=P[jsrc][v];
    static const Row blank;
    if(x.length+y.length>8 && (ending.at(isrc).at(u)>2 || ending.at(jsrc).at(v)>2))
        return blank;

    int cost=max(a.charge,b.charge);
    int level=min(account[isrc][u].remaining[rank0],account[jsrc][v].remaining[rank0]);
    if(level<=0) return blank;
    int tx=tails[isrc][u],ty=tails[jsrc][v];
    if(bin>=0) swap(tx,ty);
    // Compute the histories compatible with each incoming suffix.
    // Interchanging the axes interchanges their physical histories too.
    int bx=0,by=0;
    if(hist.has[id]) for(auto [z,b,n]:hist.bans[id]){
        check(n<20,"limit");
        auto h=b^(bin>=0);
        if(hist.before(h?Path{jsrc,v,0}:Path{isrc,u,0},n)!=-2)(b?by:bx)|=1<<(n+1);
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
    array<int,7> key{id,level,tx,ty,name(next),bx,by};
    auto it=offers.try_emplace(key);
    Row &row=it.first->second;
    if(!it.second) return row;
    for(auto [l,h]:table[id]) for(int z=l;z<h;z++) {
        if(R[id][z]>level)continue;
        if((bx|by)&&any_of(hist.bans[id].begin(),hist.bans[id].end(),[&](auto a) {
            return a[0]==z && ((a[1]?by:bx)&(1<<(a[2]+1)));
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
    if(enhanced && f.rule==guarded_rule)past=int(hist.prefix.size()+1)+f.count;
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
    isrc=x.src; jsrc=y.src;
    Box domain{{0,S},{0,S},{0,0}};
    if(f.rule>=0 && rules[f.rule].activated) {
        const auto &ax=sw==f.side?x:y;
        // The activating 2 begins this hand. The ordinary source shape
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
                if(!r0 || (mon && r0!=rank0) || hist.stop(pid,p,side,n)) continue;
                if(q.need.empty()||q.need.back().hi<p*Q) q.need.push_back({p*Q,(p+1)*Q});
                else q.need.back().hi=(p+1)*Q;
            }
            // These alarms fire on EVERY incoming hand. When local
            // protection is used there, the default policy is suspended.
            for(auto &g:flags[pid]) if(g.bit==1)
                erase_part(q.need,g.z*Q,(g.z+1)*Q);
            if(q.need.empty()) continue;
            ++requests;
            Test test{x,y,sw?-1-k:k,z};
            // An old hand cannot be kept if it triggers a deletion.
            auto saved=local_proof;
            if(f.rule==ban)local_proof=nullptr;
            bool solved=test.solve(std::move(q));
            local_proof=saved;
            if(!solved) {
                if(local_proof)cerr<<"uncovered "<<f.id<<" "<<f.z<<" rule "<<f.rule
                    <<" via "<<pid<<" "<<rank0<<" "<<word[isrc][x.u]<<"/"<<word[jsrc][y.u]
                    <<" "<<sw<<"\n";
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
        check(bool(cin>>start>>r.core>>r.post) && (start=="-" || start=="2"),"rule");
        if(r.post=="-")r.post.clear();
        if(r.post.find(',')!=string::npos) {
            check(start=="2" && r.post.back()!=',',"multiple posts");
            istringstream stream(r.post);
            getline(stream,r.post,',');
            string text;
            while(getline(stream,text,','))r.alternatives.push_back(text);
            check(!r.post.empty() && !r.alternatives.empty(),"empty post");
        }
        r.activated=start=="2";
        if(r.activated) {
            r.start=17;
            for(int t:r.source)check(sides[t].next[1]==17,"activation state");
        } else {
            check(ns==1 && r.post.empty(),"ordinary source");
            r.start=*r.source.begin();
        }
        check(10<=r.core.size()&&r.core.size()<=18,"core length");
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
    label();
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
    int tx=x.tail,ty=y.tail;
    if(sw) swap(tx,ty);
    int zz=flip?D-1-z:z;
    List todo;
    for(auto &f:flags.at(id)) if(f.z==zz && ((f.side?ty:tx)&f.bit)) {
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
    check(argc==6,"usage: check chart rows bres lowres histories < plan");
    int count=prepare(argv);
    check(depth==8 && S==16 && !local_proof && rules.size()==6,"initialization");
    const auto& r=rules[guarded_rule];
    check(r.activated && r.source==set<int>{8},"guarded source");
    map<pair<int,int>,vector<Flag>> pending;
    int extra=0;
    {
        ifstream file(argv[5]);
        int start;
        string w;
        check(bool(file>>start>>w),"history");
        hist.init(start,w,r.core);
        int id,z,h,n;
        while(!(file>>ws).eof()) {
            check(bool(file>>id>>z>>h>>n),"conditional landing");
            hist.add(id,z,h,n);
            pending[{id,z}].push_back({id,z,h,n,1,ban,""});
            ++extra;
        }
    }
    int refused=0,walked=0;
    for(const auto &v:flags) for(const auto &f:v) {
        if(++walked%25000==0)cerr<<walked<<" flags, "<<refused<<" deferred, "
                                    <<double(clock())/CLOCKS_PER_SEC<<"s\n";
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].push_back(f);
        ++refused;
    }
    check(walked==count,"missing flag");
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
                    enhanced=false;
                    if(!replace_flag(f)) {ok=false;break;}
                    if(f.rule==guarded_rule) {
                        enhanced=true;
                        if(!replace_flag(f)) {ok=false;break;}
                    }
                }
            } else {
                // A global protection proof takes the stronger duties
                // over this whole atom, independently of the history.
                enhanced=true;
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
    check(pending.empty(),"unresolved atoms");
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
#endif
