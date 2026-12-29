// Geometry, table, and history variables are defined in geometry.hpp.
namespace rescue {
int turns,trimmax,soon,early,lastchance,firstsplit,delay,priority;
int stride=0,second=0,dir=0,reverse_pick=0,alt=0,wide=0,splitfirst=0,history_cut=0;
Int tries_back=0,worked=0;
bool tighten=false;

// Further outer bounds for the possible shape of a past. Close short
// gaps only by enlarging. Each pass includes both initial stems.
vector<vector<Range>> hulls;
void shape_hulls() {
    hulls.resize(G.size());
    for(size_t i=0;i<G.size();i++)if(!none(G[i].shape))
        hulls[i].push_back(G[i].shape);
    for(int k=0;k<9;k++){
        vector<vector<Range>> next(G.size());
        for(int i=0;i<int(G.size());i++){
            vector<Range> in;
            Range start=base_range(i);
            if(!none(start))in.push_back(start);
            for(auto [v,d]:G[i].prev)
                for(auto u:hulls[v])in.push_back(apply_digit(u,d));
            sort(in.begin(),in.end(),[](Range a,Range b){return a.lo<b.lo;});
            for(auto u:in){
                if(next[i].empty()||next[i].back().hi+256<u.lo)next[i].push_back(u);
                else include(next[i].back(),u);
            }
        }
        hulls=std::move(next);
    }
}
bool narrow(Old& x) {
    const auto& z=hulls[x.v];
    auto first=lower_bound(z.begin(),z.end(),x.r.lo,
                           [](Range a,Int m){return a.hi<m;});
    auto end=upper_bound(z.begin(),z.end(),x.r.hi,
                         [](Int m,Range a){return m<a.lo;});
    if(first==end)return false;
    x.r=meet(x.r,{first->lo,(end-1)->hi});
    return !none(x.r);
}
struct Task{
    int nodes=0,groups=0,reach=0;
    Range ratio;
    // x and y are in D*Z units. Residuals use D*Q and are always
    // in [-3,3]. Saturating a projected endpoint farther away has no
    // effect on intersections with these residuals.
    Int project(Wide x,Wide y,bool upper)const{
        Int t=upper==(y>x)?ratio.hi:ratio.lo;
        Wide value=Wide(Q)*x+Wide(t)*y;
        if(value<=-Wide(4*D*Z)*(Q+t))return -4*D*max(Q,Z);
        if(value>=Wide(4*D*Z)*(Q+t))return 4*D*max(Q,Z);
        if(Q>Z)value*=Q/Z;
        return upper?up(value,Q+t):down(value,Q+t);
    }
    static Wide knot(const Arm& x,int v,bool high){
        return high?Wide(D-v)*x.l.hi+Wide(v)*x.h.hi:Wide(D-v)*x.l.lo+Wide(v)*x.h.lo;
    }
    void offer(const Arm& x,const Arm& y,Pieces& left){
        int cost=min(x.cost,y.cost);
        if(!cost)return;
        Range a=x.w,b=y.w;
        // Outward rounding, common factor cancels in the ratio.
        while(max(a.hi,b.hi)>Q){
            a={a.lo/2,(a.hi+1)/2};b={b.lo/2,(b.hi+1)/2};
        }
        if(min(a.lo,b.lo)<=0)return;
        int l=locate(ratio.lo,a.hi,b.lo,false);
        int h=locate(ratio.hi,a.lo,b.hi,true);
        if(l>h||l< -W||h>=W||h-l>32)return;
        ++all.moves;
        int i=x.i,j=y.i;
        int sg=x.flip^y.flip;
        // Intersect all possible normalized bands, including those
        // from the other arm order when the widths can cross.
        auto sweep=[&](auto&&self,int k,int lo,int hi)->void{
            if(k>h){
                Int u=project(knot(x,lo,true),knot(y,lo,true),true);
                Int v=project(knot(x,hi,false),knot(y,hi,false),false);
                erase_part(left,u,v);
                ++all.donations;
                return;
            }
            int id=(2*(k<0?i*N+j:j*N+i)+sg)*W+(k<0?W+k:W-1-k);
            bool rev=k<0?x.flip:y.flip;
            for(auto [a,b]:bands(id,cost)){
                int u=max(a,rev?D-hi:lo),e=min(b,rev?D-lo:hi);
                if(u>=e)continue;
                self(self,k+1,rev?D-e:u,rev?D-u:e);
                if(left.empty())return;
            }
        };
        sweep(sweep,l,0,D);
    }
    // The scheduling decision only changes which candidate words
    // are visited before the node limit. It never removes a target.
    void one_pair(const Old& a,const Old& b,const Arm& x,const Arm& y,Pieces& left){
        if(!x.valid||!y.valid||++nodes>cap||nodes>reach)return;
        ++all.visits;
        // This relevance test can only skip possible offers.
        Int l=project(Wide(D)*x.l.hi,Wide(D)*y.l.hi,true);
        Int h=project(Wide(D)*x.h.lo,Wide(D)*y.h.lo,false);
        if(l>=h)return;
        auto miss=[&](){
            for(auto z:left){
                if(z.lo>=h)return true;
                if(z.hi>l)return false;
            }
            return true;
        };
        if(miss())return;
        int p=x.n-a.back,q=y.n-b.back;
        // Compare weights before testing any terminal, partial or full.
        if(x.mass+y.mass>a.mass+b.mass){
            offer(x,y,left);
            if(miss())return;
            int t=sides[x.i].partial,u=sides[y.i].partial;
            if(t>=0){
                Arm c(a,x.v,x.n,x.V,t,x.mass);
                if(c.valid){
                    offer(c,y,left);
                    if(miss())return;
                    if(u>=0){
                        Arm d(b,y.v,y.n,y.V,u,y.mass);
                        if(d.valid)offer(c,d,left);
                        if(miss())return;
                    }
                }
            }
            if(u>=0){
                Arm d(b,y.v,y.n,y.V,u,y.mass);
                if(d.valid)offer(x,d,left);
                if(miss())return;
            }
        }
        if(p+q>=(a.pivot<0?min(depthlim,14):depthlim))return;
        auto child=[&](const Arm& i,const Arm& j) {
            if(a.pivot<0&&!splitfirst)one_pair(a,b,i,j,left);
            else add(i,j);
        };
        bool first=Wide(Q)*x.w.hi>Wide(ratio.hi)*y.w.hi;
        if(first){
            if(x.n>=22)return;
            for(int d=1;d<=3;d++){
                int v=G[x.v].next[d-1];if(v<0)continue;
                child(Arm(a,v,x.n+1,append(x.V,d),-1,x.mass+weight(x.v,d)),y);
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
        }else{
            if(y.n>=22)return;
            for(int d=1;d<=3;d++){
                int v=G[y.v].next[d-1];if(v<0)continue;
                child(x,Arm(b,v,y.n+1,append(y.V,d),-1,y.mass+weight(y.v,d)));
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
        }
    }
    deque<pair<Arm,Arm>> queue;
    void add(const Arm&x,const Arm&y){
        if(x.valid&&y.valid&&queue.size()<3500)queue.emplace_back(x,y);
    }
    void explore(const Old& a,const Old& b,const Arm& x,const Arm& y,Pieces& left){
        if(a.pivot<0&&!splitfirst)return one_pair(a,b,x,y,left);
        queue.clear();add(x,y);
        while(!queue.empty()&&!left.empty()&&nodes<cap&&nodes<reach){
            one_pair(a,b,queue.front().first,queue.front().second,left);
            queue.pop_front();
        }
    }
    // pick() merely chooses points for a translation of coordinates.
    // They need not be actual continued fractions.
    Int ox,oy;
    int tries=0,goal=14;
    bool pick(const Old& a,const Old& b,const Arm&x,const Arm&y,Int z){
        if(!x.valid||!y.valid||++tries>310)return false;
        Int l=project(Wide(D)*x.l.lo,Wide(D)*y.l.lo,false);
        Int h=project(Wide(D)*x.h.hi,Wide(D)*y.h.hi,true);
        if(z<l||z>h)return false;
        if(x.n+y.n-a.back-b.back>=goal||max(x.n,y.n)>=21){
            ox=x.center;oy=y.center;return true;
        }
        bool first=Wide(Q)*x.w.hi>Wide(ratio.hi)*y.w.hi;
        if(first){
            for(int k=1;k<=3;k++){int d=reverse_pick?4-k:k;
                int v=G[x.v].next[d-1];if(v<0)continue;
                if(pick(a,b,Arm(a,v,x.n+1,append(x.V,d),-1,x.mass+weight(x.v,d)),y,z))return true;
            }
        }else{
            for(int k=1;k<=3;k++){int d=reverse_pick?4-k:k;
                int v=G[y.v].next[d-1];if(v<0)continue;
                if(pick(a,b,x,Arm(b,v,y.n+1,append(y.V,d),-1,y.mass+weight(y.v,d)),z))return true;
            }
        }
        return false;
    }
    Range anchor(const Old&x,Int pos){
        auto a=image_H(x.U,sides[x.i].m),b=image_H(x.U,sides[x.i].M);
        if(x.back%2)swap(a,b);
        Range p{pos,pos};
        if(x.pivot>=0){
            Range c{x.pivot,x.pivot};
            Range v=product(product(over(diff(p,c),diff(b,a)),factor(x.r,a,c)),factor(x.r,b,p));
            if(x.flip^(x.back%2))v={-v.hi,-v.lo};
            return v;
        }
        Range u=product(over(diff(p,a),diff(b,a)),factor(x.r,b,p));
        if(x.flip^(x.back%2))u={Z-u.hi,Z-u.lo};
        return u;
    }
    const Path *px=nullptr,*py=nullptr;
    const Flag *alert=nullptr;
    int marked=0;
    Range interval(const Old& x,Matrix f,int i) {
        check(!x.back&&x.pivot<0&&Z==Q,"starting frame");
        auto z=image_H(f,{sides[i].m.lo,sides[i].M.hi});
        auto a=anchor(x,z.lo),b=anchor(x,z.hi);
        include(a,b);
        return a;
    }
    // After narrowing a parameter, intersect again with the original
    // hand. All of these endpoint tests face OUTWARDS.
    void original(const Old& x,const Old& y,Pieces& left) {
        if(!alert)return;
        auto axis=[&](const Old& u,const Path& a){
            int i=a.x().state;
            auto lo=image_H(a.x().f,sides[i].m);
            auto hi=image_H(a.x().f,sides[i].M);
            auto at=[&](Range z){
                auto b=anchor(u,z.lo);include(b,anchor(u,z.hi));return b;
            };
            auto m=at(lo),M=at(hi);
            if(u.flip^(a.length()&1))swap(m,M);
            return Segment{m,M};
        };
        auto X=axis(x,*px),Y=axis(y,*py);
        int k=alert->id%W-W;
        int sw=alert->side^marked;
        int bin=sw?-1-k:k;
        auto a=X.width(),b=Y.width();
        if(min(a.lo,b.lo)>0){
            if(bin<locate(ratio.lo,a.hi,b.lo,true)||bin>locate(ratio.hi,a.lo,b.hi,false)){
                left.clear();return;
            }
        }
        int parity=(alert->id/W)&1;
        int z=((px->length()&1)^(parity&&sw))?D-1-alert->z:alert->z;
        auto p=project(Query::knot(X,z,false),Query::knot(Y,z,false),false);
        auto q=project(Query::knot(X,z+1,true),Query::knot(Y,z+1,true),true);
        if(p>0)erase_part(left,0,p);
        if(q<D*Q)erase_part(left,q,D*Q);
    }
    // There is no need to prohibit a residual if even the original
    // table, with unrestricted Hazel continuations, cannot realize
    // the target with that residual. Always keep compulsory alarms.
    void focus(const Old&x,const Old&y,Pieces&left,int fine){
        if(!alert||alert->bit==1)return;
        check(alert->rule>=0&&rules.at(alert->rule).alternatives.empty(),"simple alarm");
        auto &xs=marked?y:x,&ys=marked?x:y;
        auto &u=marked?*py:*px,&v=marked?*px:*py;
        int i=u.x().state;
        Matrix fixed=u.x().f;
        // Test a common prefix of all new specializations of the
        // source obligation, including its old post. An empty family
        // imposes no duty. Keep every possible triggering origin.
        const auto& cases=after.at(alert->rule);
        if(cases.empty()){left.clear();return;}
        string suffix=cases.front().second;
        for(auto& c:cases)while(c.second.compare(0,suffix.size(),suffix))suffix.pop_back();
        string rest=alert->rest+suffix;
        check(u.length()+rest.size()<=22,"focus length");
        for(char c:rest){
            i=sides[i].next.at(c-'1');
            if(i<0){left.clear();return;}
            fixed=append(fixed,c-'0');
        }
        Range raw=interval(xs,fixed,i);
        auto endpoint=[&](Int a,Int b,bool hi){
            if(marked)swap(a,b);
            return project(Wide(D)*a,Wide(D)*b,hi);
        };
        Pieces keep;int count=0;
        auto go=[&](auto&& self,int j,Matrix m,int n)->void{
            auto q=interval(ys,m,j);
            Int l=endpoint(raw.lo,q.lo,false),h=endpoint(raw.hi,q.hi,true);
            ++count;
            for(auto r:left){
                if(h<=r.lo)return;
                if(l>=r.hi)continue;
                if(n>=fine||count>=240||h-l<16000||
                    (h-l>0 && endpoint(raw.hi,q.lo,true)-l>=9*(h-l)/10)){
                    keep.push_back({l,h});return;
                }
                for(int d=1;d<=3;d++){
                    int k=sides[j].next[d-1];if(k<0)continue;
                    self(self,k,append(m,d),n+1);
                }
                return;
            }
        };
        go(go,v.x().state,v.x().f,v.length());
        sort(keep.begin(),keep.end(),[](auto a,auto b){return a.lo<b.lo;});
        Pieces part;
        for(auto r:keep) for(auto z:left){
            auto h=meet(r,z);
            if(h.lo>=h.hi)continue;
            if(part.empty()||part.back().hi<h.lo)part.push_back(h);
            else include(part.back(),h);
        }
        left.swap(part);
    }
    bool offset(Old x,Old y,Range r,int turn=0){
        if(nodes>=cap||turn>=turns)return false;
        check(x.back==0&&y.back==0&&Z>=Q,"centered scale");
        goal=centerDepth+turn*6;
        tries=0;
        if(!Arm(x,x.v,0,one).valid||!Arm(y,y.v,0,one).valid)return false;
        if(!pick(x,y,Arm(x,x.v,0,one),Arm(y,y.v,0,one),(r.lo+r.hi)/2))return false;
        auto a=anchor(x,ox),b=anchor(y,oy);
        if(a.lo< -Z||a.hi>2*Z||b.lo< -Z||b.hi>2*Z)return false;
        Int l=project(Wide(D)*a.lo,Wide(D)*b.lo,false);
        Int h=project(Wide(D)*a.hi,Wide(D)*b.hi,true);
        x.pivot=ox;y.pivot=oy;
        if(r.lo-h< -3*D*Z||r.hi-l>3*D*Z)return false;
        Pieces left{{r.lo-h,r.hi-l}};
        ++pivots;
        explore(x,y,Arm(x,x.v,0,one),Arm(y,y.v,0,one),left);
        if(turn+1<turns&&!left.empty()) {
            for(auto d:left)if(!offset(x,y,d,turn+1))return false;
            ++mapped;
            return true;
        }
        if(left.empty())++mapped;
        return left.empty();
    }
    // Try earlier cuts. Each call to group() with history=true
    // must cover all incoming letters, plus a possible fixed root.
    bool previous(Old x,Old y,Range t,Pieces left,int limit){
        if(back==0||limit<=0)return false;
        ++tries_back;
        Task sub;
        int saved=cap;
        cap=min(limit,cap-nodes);
        bool ok=sub.group(x,y,t,left,0,true);
        cap=saved;
        nodes+=sub.nodes;
        if(ok)++worked;
        return ok;
    }
    bool group(Old x,Old y,Range t,Pieces left,int level,bool history=false){
        if(++groups>maxpairs||nodes>cap)return false;
        all.groups++;
        all.back=max(all.back,max(x.back,y.back));all.depth=max(all.depth,level);
        ratio=t;
        if(tighten&&(!narrow(x)||!narrow(y)))return true;
        if(impossible(x,y,t))return true;
        Z=Q;
        if(max(x.back,y.back)>4){
            Int v=min(spanH(x).lo,spanH(y).lo);
            while(Z>1024&&Z/2>=v)Z/=2;
        }
        if(!history) {
            original(x,y,left);
            if(left.empty())return true;
            focus(x,y,left,level==0?10:15);
            if(left.empty())return true;
        }
        reach=min(cap,nodes+(max(x.back,y.back)?trimmax:cap));
        if(!history||max(x.back,y.back)>=max(1,soon)){
            if(history && max(x.back,y.back)>=(history_cut?history_cut:11)){
                shrink=min(x.U.d,y.U.d);
                Z=Q;
                Pieces target{{0,scale_down(D*Q).hi}};
                explore(x,y,Arm(x,x.v,0,one),Arm(y,y.v,0,one),target);
                shrink=1;
                if(target.empty()){++all.leaves;return true;}
            }else explore(x,y,Arm(x,x.v,0,one),Arm(y,y.v,0,one),left);
        }
        if(!history&&centerDepth>0)
            left.erase(remove_if(left.begin(),left.end(),
                         [&](Range r){
            int count=0,first=reverse_pick;
            if(wide)Z=Q<<wide;
            Int u=Z/Q;
            r={r.lo*u,r.hi*u};
            int base=centerDepth;
            bool ok;
            do {
                ok=offset(x,y,r);
                ++count;
                if(ok||alt<count||nodes>=cap)break;
                reverse_pick=first^(count&1);
                centerDepth=base+(count/2)*4;
            }while(true);
            Z=Q;reverse_pick=first;centerDepth=base;
            return ok;
        }),left.end());
        if(left.empty()){all.leaves++;return true;}
        if(!history&&(level==firstsplit||(stride&&level>firstsplit&&(level-firstsplit)%stride==0&&level<submax))
            &&previous(x,y,t,left,level==firstsplit?early:second))return true;
        bool xx=!x.origin&&x.back<back,yy=!y.origin&&y.back<back;
        if(history&&(xx||yy)){
            // Every actual ancestor is either the fixed root of this
            // arm or the end of one of the enumerated incoming edges.
            bool change=xx&&(!yy||take_x(x,y,t,dir));
            auto &u=change?x:y;
            Old src=u;
            auto z=meet(src.r,base_range(src.v));
            if(!none(z)){
                u.r=z;u.origin=true;
                if(!group(x,y,t,left,level,true))return false;
            }
            check(src.r.lo>0,"positive shape");
            for(auto [v,d]:G[src.v].prev){
                Range r={floor_q(Wide(Q)*Q,src.r.hi)-Q*d,ceil_q(Wide(Q)*Q,src.r.lo)-Q*d};
                r=meet(r,G[v].shape);if(none(r))continue;
                u={src.i,v,src.back+1,src.flip,r,prepend(d,src.U)};
                u.mass=src.mass+weight(v,d);
                if(!group(x,y,t,left,level,true))return false;
            }
            return true;
        }
        if(level>=(history?delay:submax)){
            if(!history&&previous(x,y,t,left,lastchance))return true;
            return false;
        }
        Range* p=&t;
        auto length=[](Range r){return r.hi-r.lo;};
        if(length(x.r)>priority*length(*p))p=&x.r;
        if(length(y.r)>(p==&t?priority:1)*length(*p))p=&y.r;
        if(length(*p)<2)return false;
        Range cur=*p;
        p->hi=(cur.lo+cur.hi)/2;
        if(!group(x,y,t,left,level+1,history))return false;
        *p={p->hi,cur.hi};
        return group(x,y,t,left,level+1,history);
    }
    bool legal(int v,const Path* u){
        if(!u)return true;
        for(char c:word[u->src][u->u]){
            v=G[v].next[c-'1'];if(v<0)return false;
        }
        return true;
    }
    int tag=-1;
    bool accepts(int v,int side){
        if(!distinguish||side!=marked)return true;
        if(tag>=0&&!accepts_tag(tag,G[v].i)){++no_vertex;return false;}
        if(alert->rule>=0){
            auto& r=rules.at(alert->rule);
            if(r.activated&&alert->count+1==(side?py:px)->length()&&
               !r.source.count(G[v].i)){++no_vertex;return false;}
        }
        return true;
    }
    // Check every reachable ordinary vertex represented by either
    // menu. The q.need intervals are allowed to be disjoint.
    bool cover(int i,int j,int sign,Range a,Range b,Range t,const Pieces& left){
        ++all.calls;
        for(int v=0;v<int(G.size());v++){
            if(G[v].i!=i&&sides[G[v].i].partial!=i)continue;
            Range x=meet(a,G[v].shape);if(none(x)||!legal(v,px)||!accepts(v,0))continue;
            for(int w=0;w<int(G.size());w++){
                if(G[w].i!=j&&sides[G[w].i].partial!=j)continue;
                Range y=meet(b,G[w].shape);if(none(y)||!legal(w,py)||!accepts(w,1))continue;
                if(!group({i,v,0,0,x,one},{j,w,0,sign,y,one},t,left,0))return false;
            }
        }
        ++all.whole;
        return true;
    }
};
} // namespace rescue
