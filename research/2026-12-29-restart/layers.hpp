// At a free parent we can also choose an old donation whose response
// is already justified. The blocked tests are fixed for an entire pass.
bool reuse_old=false;
bool distinguish=false;
Int distinct=0, separate=0, no_vertex=0;
bool accepts_tag(int n,int i){
    const auto &p=hist.paths.at(hist.which.at(n));
    return p.fits(n-p.base,i,false);
}
// The two histories must match at the same physical boundary.
// After the first digit the ordinary state is known even if the
// starting set has several members. Compare the shorter suffix.
bool common(int n,int m){
    if(n<0||m<0||n==m)return true;
    const auto& a=hist.paths.at(hist.which.at(n));
    const auto& b=hist.paths.at(hist.which.at(m));
    int k=n-a.base, t=m-b.base;
    if(k<t)return common(m,n);
    if(a.word.compare(k-t,t,b.word,0,t))return false;
    if(k>t)return b.starts.count(a.states[k-t]);
    for(int i:a.starts)if(b.starts.count(i))return true;
    return false;
}
bool allowed(int side,int t){
    if(t<0)return t==-1;
    if(!distinguish)return true;
    auto z=old_shape[side],r=hist.reach.at(t);
    if(r.hi<z.lo||r.lo>z.hi){++separate;return false;}
    if(side==origin_side&&!common(origin_tag,t)){++distinct;return false;}
    return true;
}
Int matched_old=0;
struct Need{int z,side,tag;long long bit;};
map<int,vector<Need>> open_flags;
map<vector<Int>,Row> certified;
const Row &resolved(int id,int bin,int u,int v,const Axis& x,const Axis& y){
    static const Row blank;
    if(x.length+y.length>8)return blank;
    auto a=P[isrc][u],b=P[jsrc][v];
    int m=x.length+y.length;
    int fee=max(a.charge,b.charge),limit=19;
    if(digit(isrc)||digit(jsrc)){
        if(rank0<max({a.follow+1,b.follow+1,m-3,1}))return blank;
        if(fee)limit=rank0-fee;
        if(limit<1)return blank;
    }
    // For this exact parent, list every cell that could trigger
    // an outstanding test. The cache key includes this entire list.
    auto found=open_flags.find(id);
    if(found==open_flags.end()&&complete[id]<=limit)return table[id];
    vector<Int> key{id,limit};
    if(found!=open_flags.end()){
        for(auto &x0:found->second){
            int side=x0.side^(bin>=0);
            if(!((side?tails[jsrc][v]:tails[isrc][u])&x0.bit))continue;
            Path p0=side?Path{jsrc,v,0}:Path{isrc,u,0};
            if(x0.tag>=0&&!allowed(side,hist.before(p0,x0.tag)))continue;
            key.push_back(x0.z);
        }
    }
    if(key.size()==2&&complete[id]<=limit)return table[id];
    auto [it,fresh]=certified.try_emplace(key);
    auto &row=it->second;
    if(fresh){
        for(auto [l,h]:table[id])for(int z=l;z<h;z++){
            if(R[id][z]>limit||find(key.begin()+2,key.end(),z)!=key.end())continue;
            if(row.empty()||row.back().b!=z)row.push_back({z,z+1});
            else row.back().b=z+1;
        }
    }
    return row;
}
