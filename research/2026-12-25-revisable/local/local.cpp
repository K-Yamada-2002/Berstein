// Use the actual arrival geometry when an atom cannot be treated as a whole.
#define STEER_AS_LIBRARY
#include "../steer/steer.cpp"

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
        todo.emplace_back(f.side,f.rest);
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

int main(int argc,char**argv) try {
    int count=prepare(argc,argv,true);
    check(depth==8 && S==16 && !local_proof,"initialization");
    map<pair<int,int>,vector<Flag>> pending;
    int refused=0;
    for(const auto &v:flags) for(const auto &f:v) {
        check(f.rest.empty()||R[f.id][f.z]>int(f.rest.size()),"premise");
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].push_back(f);
        ++refused;
    }
    cout<<"{\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
        <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
        <<",\"refused\":"<<refused<<",\"cells\":"<<pending.size()<<",\"passes\":[";
    bool comma=false;
    for(auto [res,limit,stop,local]:vector<array<int,4>>{
          {16,8,6,0},{16,12,6,0},{16,12,4,0},{16,12,5,1},{32,14,4,1},{64,16,4,1}}) {
        if(comma) cout<<",";
        comma=true;
        refine(res);
        depth=limit;
        cutoff=stop;
        checked.clear();
        offers.clear();
        good=0;
        local_tests=local_success=empty_ratio=0;
        local_proof=local?repair:nullptr;
        cout<<"{\"resolution\":"<<S<<",\"depth\":"<<depth<<",\"cutoff\":"<<cutoff
            <<",\"local\":"<<local<<",\"verified\":[";
        bool used=false;
        for(auto it=pending.begin();it!=pending.end();) {
            auto [i,z]=it->first;
            bool ok=true;
            if(local) {
                for(auto &f:it->second) if(!replace_flag(f)) {ok=false;break;}
            } else {
                List job;
                for(auto &f:it->second) {
                    if(f.rest.empty()) {ok=false;break;}
                    job.emplace_back(f.side,f.rest);
                }
                if(ok) ok=protect(i,z,job);
            }
            if(!ok) {++it;continue;}
            if(used) cout<<",";
            used=true;
            cout<<"["<<i<<","<<z;
            for(auto &f:it->second) cout<<",["<<f.side<<","<<f.count<<",\""<<f.rest<<"\"]";
            cout<<"]";
            it=pending.erase(it);
        }
        cout<<"],\"tested\":"<<checked.size()<<",\"success\":"<<good
            <<",\"local_tests\":"<<local_tests<<",\"local_success\":"<<local_success
            <<",\"empty_ratio\":"<<empty_ratio<<",\"remaining\":"<<pending.size()<<"}";
    }
    for(auto &[key,v]:pending) cerr<<"unresolved "<<key.first<<" "<<key.second<<"\n";
    check(pending.empty(),"unresolved atoms");
    cout<<"]}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
