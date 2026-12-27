// A dangerous landing can be replaced before the cut or protected after it.
#include "routes.hpp"
#include "replace.hpp"
#include <set>

struct Flag {
    int id, z, side, count, bit;
    string rest;  // empty only for a permanently deleted atom
};
vector<vector<Flag>> flags;
map<pair<int,string>,int> prefix;
int isrc, jsrc, rank0;

int signature(int origin,const string& text) {
    if(text.empty()) return 1;
    int pos=int(prefix.size())+1;
    check(pos<30,"prefix capacity");
    return prefix.emplace(make_pair(origin,text),1<<pos).first->second;
}
void label() {
    // Always include the cut at the end of the hand. An internal cut
    // must be strictly past the first boundary, even in a restricted state.
    for(int i=0;i<N;i++) for(size_t u=0;u<tree[i].size();u++) {
        auto &w=word[i][u];
        int bits=1,t=i;
        for(int k=0;k<int(w.size());k++) {
            if(k>0) {
                auto p=prefix.find({t,w.substr(k)});
                if(p!=prefix.end()) bits|=p->second;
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
map<array<int,3>,bool> checked;
map<array<int,5>,Row> offers;
int good=0, cutoff=6;
// Unused with the original depth of eight. For longer replacements
// retain the number of terminal monitored digits after interior cuts.
vector<vector<int>> ending;

int name(const List &q) {
    if(q.empty()) return 0;
    return names.emplace(q,int(names.size())+1).first->second;
}

bool protect(int id,int z,const List& todo) {
    int r=R[id][z];
    check(0<r && r<=19,"unavailable");
    List job;
    for(const auto &[d,w]:todo) {
        if(int(w.size())>=r) continue; // active runs have length < r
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
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    int u=int(&x-tree[isrc].data()),v=int(&y-tree[jsrc].data());
    auto a=P[isrc][u],b=P[jsrc][v];
    static const Row blank;
    if(x.length+y.length>8 && (ending.at(isrc).at(u)>2 || ending.at(jsrc).at(v)>2))
        return blank;
    if(max(a.follow,b.follow)>=rank0) return blank;
    int cost=max(a.charge,b.charge);
    int level=cost?rank0-cost:19;
    if(level<=0) return blank;
    int tx=tails[isrc][u],ty=tails[jsrc][v];
    if(bin>=0) swap(tx,ty);
    bool alarm=false;
    for(auto &f:flags[id]) if((f.side?ty:tx)&f.bit) { alarm=true; break; }

    List next;
    for(const auto &[side,s]:duty) {
        const auto &w=side?word[jsrc][v]:word[isrc][u];
        size_t n=min(w.size(),s.size());
        if(w.compare(0,n,s,0,n)!=0) continue;
        if(w.size()>=s.size()) return blank;
        int t=side?y.state:x.state;
        if(sides[t].next[s[w.size()]-'1']<0) continue;
        check(cost>0 && level<rank0,"no descent");
        next.emplace_back(side^(bin>=0),s.substr(w.size()));
    }
    if(!alarm) {
        if(complete[id]<=level && next.empty()) return table[id];
        tx=ty=0;
    }
    array<int,5> key{id,level,tx,ty,name(next)};
    auto it=offers.try_emplace(key);
    Row &row=it.first->second;
    if(!it.second) return row;
    for(auto [l,h]:table[id]) for(int z=l;z<h;z++) {
        if(R[id][z]>level) continue;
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
// A whole strict direct-safe row proof discharges every threatened
// old-policy inverse subbox of that same row/rank. Cache only the
// exact result under a fixed verifier configuration, immutable flags,
// and empty initial duty. A failed direct check is NEVER an exclusion.
vector<uint32_t> full_seen,full_tried,full_good;
long long direct_trials=0,direct_good=0,direct_hits=0;
bool parents(const Path &x,const Path &y,int sw,const Flag& f) {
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
    for(int u=start;u<W && Wide(cuts[u*T])*den1<=max0;u++) {
        int pid=((isrc*N+jsrc)*2+parity)*W+u, k0=u-W;
        if(table[pid].empty()) continue;
        ++total;
        for(int j=mon?low:20;j<=(mon?complete[pid]:20);j++) {
            rank0=j;
            Query q{isrc,jsrc,parity,{{0,S},{0,S},{k0*T,(k0+1)*T}},0,0,{}};
            for(auto [l,h]:table[pid]) for(int a=l;a<h;a++) {
                if(mon && R[pid][a]!=j) continue;
                if(q.need.empty()||q.need.back().hi<a*Q) q.need.push_back({a*Q,(a+1)*Q});
                else q.need.back().hi=(a+1)*Q;
            }
            // A zero-count flag fires on *every* incoming hand. Such an
            // atom never uses the old policy, even when protected.
            for(auto &g:flags[pid]) if(g.count==0)
                erase_part(q.need,g.z*Q,(g.z+1)*Q);
            if(q.need.empty()) continue;
            ++requests;
            if(!local_proof && duty.empty() && getenv("DIRECT_PARENT_CACHE")){
                if(full_seen.empty()){full_seen.resize(table.size());full_tried.resize(table.size());full_good.resize(table.size());}
                uint32_t bit=uint32_t(1)<<j;
                if(full_good[pid]&bit){direct_hits++;continue;}
                if((full_seen[pid]&bit)&&!(full_tried[pid]&bit)){
                    full_tried[pid]|=bit;direct_trials++;
                    Query all=q;
                    if(all.proof(0)){full_good[pid]|=bit;direct_good++;continue;}
                }
            }
            Test test{x,y,sw?-1-k:k,z};
            bool ok=test.solve(std::move(q));
            if(!full_seen.empty()&&test.hit>=8)full_seen[pid]|=uint32_t(1)<<j;
            if(!ok) return false;
        }
    }
    return true;
}

bool replace_flag(const Flag& f) {
    int g=f.id/W/2,i=g/N,j=g%N,h=f.side;
    for(int a=f.count?f.count+1:0;a<=8;a++) for(auto x:into[h?j:i][a]) {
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

int prepare(int argc,char**argv,bool extend) {
    check(argc==5,"steer chart rows residual early");
    prep(argv[1],argv[2],argv[3],argv[4]);
    flags.resize(table.size());
    int id,z,h,n,i,count=0;
    string w;
    while(!(cin>>ws).eof()) {
        check(bool(cin>>id>>z>>h>>n>>i>>w) && 0<=id && id<int(table.size())
              && 0<=z && z<D && R[id][z] && (h==0||h==1) && 0<=n && n<=6,
              "invalid flag");
        check(id!=62405,"entry affected");
        if(w=="-") {
            check(n==0,"deletion");
            w.clear();
        } else {
            check(0<=i && i<34 && int(w.size())>n,"origin");
            for(char c:w) check('1'<=c && c<='3',"digit");
        }
        flags[id].push_back({id,z,h,n,signature(i,w.substr(0,n)),w.substr(n)});
        ++count;
    }
    if(extend) ending=tails;
    label();
    return count;
}

#ifndef STEER_AS_LIBRARY
int main(int argc,char**argv) try {
    int count=prepare(argc,argv,false);
    set<pair<int,int>> exceptions;
    for(const auto &v:flags) for(const auto& f:v) {
        if(exceptions.count({f.id,f.z}) || replace_flag(f)) continue;
        List job;
        for(auto &g:v) if(g.z==f.z) {
            check(!g.rest.empty(),"deletion needs a substitute");
            job.emplace_back(g.side,g.rest);
        }
        if(!protect(f.id,f.z,job)) {
            cerr<<"unresolved "<<f.id<<" "<<f.z<<"\n";
            return 1;
        }
        exceptions.emplace(f.id,f.z);
    }
    cout<<"{\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
        <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
        <<",\"tested\":"<<checked.size()<<",\"successes\":"<<good
        <<",\"protected\":[";
    bool comma=false;
    for(auto [id,z]:exceptions) {
        if(comma) cout<<",";
        cout<<"["<<id<<","<<z<<"]";
        comma=true;
    }
    cout<<"]}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
#endif
