// Extra checks for a second visit at a free parent. This code has
// no role in selecting offers. Work from the original (flag,variant)
// records, before their reduction to lists of closed cells.
namespace repeat_check {
struct Waiting {
    int z,side,rule,count,variant;
};
map<int,vector<Waiting>> pending;
Int visits=0, comparisons=0, hits=0, whole=0;
constexpr int starts[7]={0,13,28,43,57,71,85};
constexpr int lengths[7]={2,4,4,3,3,3,1};

bool matches(const Waiting& f,int src,int u) {
    if(f.rule<0)return true;
    auto &r=rules.at(f.rule);
    if(!r.activated&&!f.count)return true;
    const string &w=word[src][u];
    int head=int(w.size())-f.count;
    if(head<=0||w.compare(head,f.count,r.core,0,f.count)!=0)return false;
    int j=src;
    for(int l=0;l<head-int(r.activated);++l)j=sides[j].next.at(w[l]-'1');
    if(!r.activated)return j==r.start;
    if(w[head-1]!=(r.start==21?'1':'2'))return false;
    for(int a:r.source)if(a==j||sides[a].partial==j)return true;
    return false;
}

// A route up to cut n consists of the indicated initial digits of
// its string. Test a suffix of this route against the hand backwards.
int reduce(int n,int src,int u){
    if(n<0)return -1;
    const auto &p=hist.paths.at(hist.which.at(n));
    const auto &w=word[src][u];
    int a=n-p.base,b=int(w.size());
    while(a&&b)if(p.word.at(--a)!=w.at(--b))return -2;
    int t=src;
    for(int i=0;i<b;i++)t=sides[t].next.at(w[i]-'1');
    for(int start:p.starts){
        int j=start;
        for(int i=0;i<a;i++)j=sides[j].next.at(p.word[i]-'1');
        if(t==j||(!b&&t==sides[j].partial))return b?-1:p.base+a;
    }
    return -2;
}

// Construct all possible ordinary states at the beginning of the
// shorter final segment of each of the two routes.
bool coexist(int n,int m) {
    if(m<0||n<0)return true;
    auto &p=hist.paths.at(hist.which.at(n)),&q=hist.paths.at(hist.which.at(m));
    int a=n-p.base,b=m-q.base;
    while(a&&b)if(p.word.at(--a)!=q.word.at(--b))return false;
    for(int u:p.starts){
        int i=u;
        for(int l=0;l<a;l++)i=sides[i].next.at(p.word[l]-'1');
        for(int v:q.starts){
            int j=v;
            for(int l=0;l<b;l++)j=sides[j].next.at(q.word[l]-'1');
            if(i==j)return true;
        }
    }
    return false;
}
void verify(int id,int bin,int u,int v,const Row& available){
    ++visits;
    if(available.empty())return;
    const auto& x=tree[isrc][u],&y=tree[jsrc][v];
    int len=x.length+y.length;
    check(len<=8&&(u||v),"unavailable hand");
    int a=x.state,b=y.state;
    if(bin>=0)swap(a,b);
    check(id/(2*W)==a*N+b,"reuse axes");
    auto &p=P[isrc][u], &q=P[jsrc][v];
    int limit=19;
    if(digit(isrc)||digit(jsrc)){
        check(rank0>p.follow&&rank0>q.follow&&rank0+3>=len,"reuse parent rank");
        int cost=max(p.charge,q.charge);
        if(cost)limit=rank0-cost;
    }
    if(limit<complete[id])
        for(auto [l,r]:available)for(int z=l;z<r;z++)
            check(0<R[id][z]&&R[id][z]<=limit,"reuse child rank");

    auto it=pending.find(id);
    if(it==pending.end())return;
    for(const auto& f:it->second){
        ++comparisons;
        bool in=false;
        for(auto [l,r]:available)if(l<=f.z&&f.z<r){in=true;break;}
        if(!in)continue;
        ++hits;
        int h=bin<0?f.side:1-f.side;
        int src=h?jsrc:isrc, j=h?v:u;
        if(!matches(f,src,j))continue;
        int n=f.rule==ban?f.count:-1;
        if(f.variant){
            int k=f.variant-1;
            check(0<=k&&k<7&&(f.rule==5||f.rule==8),"reuse variant");
            n=starts[k]+lengths[k]+1+f.count;
        }
        check(n>=0,"open alarm");
        n=reduce(n,src,j);
        if(n==-2)continue;
        check(n>=0&&distinguish,"open history");
        Range a=old_shape[h],b=hist.reach.at(n);
        if(max(a.lo,b.lo)>min(a.hi,b.hi))continue;
        check(h==origin_side&&!coexist(n,origin_tag),"open cell");
    }
}
void finish(){
    cerr<<"reuse audit "<<visits<<" "<<comparisons<<" "<<hits<<" "<<whole<<endl;
    check(visits&&comparisons&&hits&&whole,"no second visits");
}
} // namespace repeat_check
