// Use the actual arrival geometry when an atom cannot be treated as a whole.
#define STEER_AS_LIBRARY
#include "../steer/steer.cpp"
#include <unistd.h>
#include <sys/wait.h>
#include <ctime>

Int local_tests=0, local_success=0, empty_ratio=0;
ofstream arrivalLog,localJobLog,contextLog;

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
    if(s==e) {++empty_ratio;arrivalLog<<"EMPTY\n";return true;}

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
    Int before_l=l,before_r=r;
    if(flip) {Int u=l;l=D*Q-r;r=D*Q-u;}
    contextLog << local_tests+1 << " " << q.i << " " << q.j << " " << q.sign << " " << rank0 << " " << q.box.k.a << " " << q.box.k.b << " " << S << "\n";
    arrivalLog << z << " " << before_l << " " << before_r << " " << l << " " << r
      << " " << q.need.front().lo << " " << q.need.back().hi
      << " " << q.low << " " << q.high
      << " " << x0.left.lo << " " << x0.right.lo << " " << y0.left.lo << " " << y0.right.lo
      << " " << x1.left.hi << " " << x1.right.hi << " " << y1.left.hi << " " << y1.right.hi
      << " " << w.lo << " " << w.hi << " " << t.lo << " " << t.hi
      << " " << k << " " << s << " " << e << " " << sw << " " << flip
      << " " << x.src << " " << x.x().state << " " << y.src << " " << y.x().state
      << " " << q.box.x.a << " " << q.box.x.b << " " << q.box.y.a << " " << q.box.y.b
      << " " << px.a << " " << px.b << " " << py.a << " " << py.b
      << " " << (word[x.src][x.u].empty()?"-":word[x.src][x.u])
      << " " << (word[y.src][y.u].empty()?"-":word[y.src][y.u]) << "\n";

    check(zz*Q<=l && l<r && r<=(zz+1)*Q,"landing height");
    auto prev=make_tuple(isrc,jsrc,rank0,duty);
    duty=todo;isrc=sw?b:a;jsrc=sw?a:b;rank0=R.at(id).at(zz);
    Query p{isrc,jsrc,parity,{px,py,{s,e}},0,0,{{l,r}}};
    ++local_tests;
    bool ok=p.proof(0);
    if(ok){
      localJobLog << local_tests << " " << id << " " << zz << " " << rank0
        << " " << px.a << " " << px.b << " " << py.a << " " << py.b << " " << s << " " << e
        << " " << l << " " << r << " " << todo.size();
      for(auto [side,w]:todo)localJobLog<<" "<<side<<" "<<w;
      localJobLog<<"\n";
    }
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
    arrivalLog.open(getenv("ARRIVAL_LOG"));check(bool(arrivalLog),"arrival receipt output");
    localJobLog.open(getenv("LOCAL_JOB_LOG"));check(bool(localJobLog),"local job output");
    contextLog.open(getenv("ARRIVAL_CONTEXT_LOG"));check(bool(contextLog),"arrival context output");
    int count=prepare(argc,argv,true);
    check(depth==8 && S==16 && !local_proof,"initialization");
    map<pair<int,int>,vector<Flag>> pending;
    int refused=0;
    vector<const Flag*> jobs;
    for(const auto &v:flags) for(const auto &f:v) {
        check(f.rest.empty()||R[f.id][f.z]>int(f.rest.size()),"premise");
        jobs.push_back(&f);
    }
    check(jobs.size()==size_t(count),"flag count");
    vector<int> failed;
    int workers=1;
    if(const char* v=getenv("LOCAL_WORKERS")) workers=stoi(v);
    check(1<=workers&&workers<=16,"worker count");
    workers=min(workers,max(1,int(jobs.size())));
    const char* receipt=getenv("LOCAL_FIRST_RECEIPT");
    bool resumed=getenv("LOCAL_RESUME_FIRST")!=nullptr;
    if(resumed){
        check(receipt&&*receipt,"missing first receipt");ifstream f(receipt,ios::binary);check(bool(f),"receipt input");
        auto get=[&](auto &x){f.read(reinterpret_cast<char*>(&x),sizeof(x));check(bool(f),"receipt short");};
        int n,p;get(n);get(p);check(n==count&&p==int(prefix.size()),"receipt input dimensions");
        for(Int *v:{&pairc,&invs,&total,&requests,&boxes,&work}){get(*v);check(*v>=0,"receipt counter");}
        int k,prev=-1;get(k);check(0<=k&&k<=count,"receipt fail count");
        for(int j=0;j<k;j++){int i;get(i);check(prev<i&&i<count,"receipt failed identity");failed.push_back(i);prev=i;}
        check(f.peek()==EOF,"receipt trailing data");
        cerr<<"RESUMED externally hash-bound first inverse pass"<<endl;
    }else if(workers==1) {
        for(int i=0;i<int(jobs.size());i++)
            if(!replace_flag(*jobs[i]))failed.push_back(i);
    }else{
        check(!local_proof && duty.empty() && checked.empty() && offers.empty(),"first pass is independent");
        vector<pid_t> pids;
        vector<string> files;
        for(int s=0;s<workers;s++){
            string path="local-first-shard-"+to_string(getpid())+"-"+to_string(s)+".bin";
            files.push_back(path);pid_t child=fork();check(child>=0,"fork");
            if(child==0){
                try{
                    vector<int> bad;int walked=0;
                    for(int i=s;i<int(jobs.size());i+=workers){
                        if(!replace_flag(*jobs[i]))bad.push_back(i);
                        if(++walked%500==0)cerr<<"shard "<<s<<" flags "<<walked<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                    }
                    check(duty.empty()&&checked.empty(),"unexpected protected recursion in first pass");
                    ofstream f(path,ios::binary);check(bool(f),"shard output");
                    auto put=[&](auto x){f.write(reinterpret_cast<char*>(&x),sizeof(x));};
                    for(Int a:{pairc,invs,total,requests,boxes,work})put(a);
                    int n=bad.size();put(n);for(int i:bad)put(i);
                    f.flush();check(bool(f),"shard output write");f.close();
                    cerr<<"DONE first shard "<<s<<" flags "<<walked<<" failed "<<n<<" boxes "<<boxes<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                    _exit(0);
                }catch(const exception& e){cerr<<"local shard "<<s<<" "<<e.what()<<endl;_exit(1);}
            }
            pids.push_back(child);
        }
        bool ok=true;
        for(pid_t p:pids){int status=0;pid_t got=waitpid(p,&status,0);if(got!=p||!WIFEXITED(status)||WEXITSTATUS(status)!=0)ok=false;}
        check(ok,"first inverse pass incomplete; no receipt");
        check(pairc==0&&invs==0&&total==0&&requests==0&&boxes==0&&work==0,"parent counts");
        for(int s=0;s<workers;s++){
            ifstream f(files[s],ios::binary);check(bool(f),"shard read");
            auto get=[&](auto &x){f.read(reinterpret_cast<char*>(&x),sizeof(x));check(bool(f),"short shard file");};
            for(Int *v:{&pairc,&invs,&total,&requests,&boxes,&work}){Int a;get(a);check(a>=0,"counter");*v+=a;}
            int n,prev=-1;get(n);check(0<=n&&n<=int(jobs.size()),"fail count");
            for(int k=0;k<n;k++){int i;get(i);check(prev<i&&i<int(jobs.size())&&i%workers==s,"failed flag identity");failed.push_back(i);prev=i;}
            check(f.peek()==EOF,"shard trailing bytes");f.close();check(remove(files[s].c_str())==0,"remove shard");
        }
        sort(failed.begin(),failed.end());
        check(adjacent_find(failed.begin(),failed.end())==failed.end(),"duplicate flag");
    }
    if(receipt&&*receipt&&!resumed){
        string tmp=string(receipt)+".tmp";ofstream f(tmp,ios::binary);check(bool(f),"receipt output");
        auto put=[&](auto a){f.write(reinterpret_cast<char*>(&a),sizeof(a));};
        put(count);put(int(prefix.size()));for(Int a:{pairc,invs,total,requests,boxes,work})put(a);
        put(int(failed.size()));for(int i:failed)put(i);
        f.flush();check(bool(f),"receipt write");f.close();check(rename(tmp.c_str(),receipt)==0,"receipt rename");
    }
    for(int i:failed){const auto& f=*jobs[i];pending[{f.id,f.z}].push_back(f);++refused;}
    if(getenv("LOCAL_FIRST_ONLY")){
        cout<<"{\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
            <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
            <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
            <<",\"refused\":"<<refused<<",\"cells\":"<<pending.size()<<",\"failed\":[";
        for(size_t i=0;i<failed.size();i++){if(i)cout<<",";cout<<failed[i];}
        cout<<"]}"<<endl;return 0;
    }
    cout<<"{\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
        <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
        <<",\"refused\":"<<refused<<",\"cells\":"<<pending.size()<<",\"passes\":[";
    bool comma=false;
    vector<pair<vector<pair<int,int>>,int>> skip;
    if(const char* path=getenv("LOCAL_SKIP_VERIFIED")){
        ifstream f(path);int n;check(f>>n&&0<=n&&n<=6,"skip count");
        for(int z=0;z<n;z++){
            int phase,k,left;check(f>>phase>>k>>left&&phase==z+1&&k>=0&&left>=0,"skip header");
            vector<pair<int,int>> a;for(int t=0;t<k;t++){int i,j;check(bool(f>>i>>j),"skip cell");a.emplace_back(i,j);}
            check(is_sorted(a.begin(),a.end())&&adjacent_find(a.begin(),a.end())==a.end(),"skip order");
            skip.push_back({move(a),left});
        }
        check((f>>ws).eof(),"skip trailing");
    }
    int phase=0;
    for(auto [res,limit,stop,local]:vector<array<int,4>>{
          {16,8,6,0},{16,12,6,0},{16,12,4,0},{16,12,5,1},{32,14,4,1},{64,16,4,1}}) {
        refine(res);
        phase++;
        if(phase<=int(skip.size())){
            for(auto [i,j]:skip[phase-1].first)check(pending.erase({i,j})==1,"skip missing cell");
            check(int(pending.size())==skip[phase-1].second,"skip remaining");
            cerr<<"RESUMED measured phase "<<phase<<" remaining "<<pending.size()<<endl;
            if(phase==int(skip.size())&&getenv("LOCAL_STOP_AFTER_SKIP")){cout<<"]}"<<endl;return 0;}
            continue;
        }
        if(comma) cout<<",";
        comma=true;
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
        if(const char* stop_phase=getenv("LOCAL_STOP_AFTER_PHASE")){
            if(phase==stoi(stop_phase)){cout<<"],\"partial\":true}\n";return 0;}
        }
    }
    for(auto &[key,v]:pending) cerr<<"unresolved "<<key.first<<" "<<key.second<<"\n";
    check(pending.empty(),"unresolved atoms");
    cout<<"]}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
