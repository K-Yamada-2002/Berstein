// Use the actual arrival geometry when an atom cannot be treated as a whole.
#define STEER_AS_LIBRARY
#include "mixed-duty-steer.cpp"
#include <unistd.h>
#include <sys/wait.h>
#include <ctime>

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
    auto prev=make_tuple(isrc,jsrc,rank0,duty,duty_clock);
    duty=todo;isrc=sw?b:a;jsrc=sw?a:b;rank0=R.at(id).at(zz);duty_clock=clock_max;
    Query p{isrc,jsrc,parity,{px,py,{s,e}},0,0,{{l,r}}};
    ++local_tests;
    cerr<<"landing "<<id<<":"<<zz<<" rank "<<rank0<<" shape "<<px.a<<":"<<px.b<<" "<<py.a<<":"<<py.b<<" ratio "<<s<<":"<<e<<" height "<<l<<":"<<r<<" duties "<<todo.size()<<"\n";
    bool ok=p.proof(0);
    local_success+=ok;
    tie(isrc,jsrc,rank0,duty,duty_clock)=prev;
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


int main(int argc,char**argv)try{
 check(argc==9,"chart rows bres lowres S depth cutoff countdown");
 int n=prepare(5,argv,true);int res=stoi(argv[5]),lim=stoi(argv[6]);refine(res);check(S%16==0,"shape refinement");depth=lim;cutoff=stoi(argv[7]);clock_max=stoi(argv[8]);duty_clock=clock_max;duty.clear();
 isrc=22;jsrc=3;rank0=1;int a=S/16;
 Query q{22,3,0,{{2*a,3*a},{0,a},{-6208,-6207}},0,0,{{49831961136242,49832004302591}}};q.low=cut(q.box.k.a);q.high=cut(q.box.k.b);
 Path x{22,2,tails[22][2]},y{3,0,tails[3][0]};check(word[22][2]=="2"&&word[3][0]=="","selected hand");
 auto x0=x.x().segments[q.box.x.a],x1=x.x().segments[q.box.x.b],y0=y.x().segments[q.box.y.a],y1=y.x().segments[q.box.y.b];
 auto w=span(x0,x1,shape(sides[22],q.box.x.b)-shape(sides[22],q.box.x.a));
 auto t=span(y0,y1,shape(sides[3],q.box.y.b)-shape(sides[3],q.box.y.a));
 bool ok=repair(x,y,192,31,q,w,t,x0,x1,y0,y1);
 cerr<<"RESULT "<<ok<<" flags "<<n<<" checked "<<checked.size()<<" good "<<good<<" rank_drop "<<mixed_drop_rank<<" illegal_drop "<<mixed_drop_illegal<<" countdown "<<mixed_countdown<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
