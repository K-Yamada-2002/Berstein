// Use the actual arrival geometry when an atom cannot be treated as a whole.
#define STEER_AS_LIBRARY
#include "steer.cpp"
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


// Disjoint complete-row subset of failed first-pass flags. The first pass
// receipts externally bind which flags were refused; this driver does NOT
// claim any first-pass acceptance or completeness beyond that subset.
int main(int argc,char**argv)try{
 check(argc==8,"chart rows bres lowres failed-ids first-row end-row");
 int count=prepare(5,argv,true);check(depth==8&&S==16&&!local_proof,"init");
 int lo=stoi(argv[6]),hi=stoi(argv[7]);check(0<=lo&&lo<hi&&hi<=int(table.size()),"row interval");
 vector<const Flag*> jobs;for(auto &v:flags)for(auto &f:v){check(f.rest.empty()||R[f.id][f.z]>int(f.rest.size()),"premise");jobs.push_back(&f);}
 check(jobs.size()==size_t(count),"flag count");
 map<pair<int,int>,vector<Flag>> pending;ifstream ids(argv[5]);check(bool(ids),"failed input");int ix,prev=-1,refused=0;
 while(ids>>ix){check(prev<ix&&ix<count&&lo<=jobs[ix]->id&&jobs[ix]->id<hi,"failed id");prev=ix;auto f=*jobs[ix];pending[{f.id,f.z}].push_back(f);refused++;}
 check(ids.eof(),"ids parse");int workers=1;if(auto p=getenv("LOCAL_PHASE_WORKERS"))workers=stoi(p);check(1<=workers&&workers<=12,"workers");
 const char* outdir=getenv("LOCAL_PHASE_DIR");check(outdir&&*outdir,"phase dir");
 cerr<<"SUBSET rows ["<<lo<<","<<hi<<") flags "<<refused<<" cells "<<pending.size()<<" full flags "<<count<<"\n";
 int phase=0;
 for(auto [res,limit,stop,local]:vector<array<int,4>>{{16,8,6,0},{16,12,6,0},{16,12,4,0},{16,12,5,1},{32,14,4,1},{64,16,4,1}}){
  phase++;if(pending.empty())break;refine(res);depth=limit;cutoff=stop;checked.clear();offers.clear();good=0;local_tests=local_success=empty_ratio=0;local_proof=local?repair:nullptr;
  vector<pair<int,int>> cells;for(auto &p:pending)cells.push_back(p.first);
  auto run=[&](int s,string path){
   ofstream f(path+".tmp");check(bool(f),"shard output");long n=0,okn=0;
   // Resume only an externally hash-bound snapshot consisting of complete
   // newline-terminated records. The old native work counters for the
   // prefix are not reconstructed; counts of cell identities are exact.
   if(getenv("LOCAL_PHASE_RESUME_PARTIAL")){
    ifstream old(path+".partial");
    if(old){string line;while(getline(old,line)){istringstream q(line);int k,i,z,ok;check(bool(q>>k>>i>>z>>ok)&&(q>>ws).eof()&&k==s+n*workers&&0<=k&&k<int(cells.size())&&cells[k]==make_pair(i,z)&&(ok==0||ok==1),"partial identity");f<<line<<"\n";n++;okn+=ok;}check(old.eof(),"partial parse");}
   }
   for(int k=s+n*workers;k<int(cells.size());k+=workers){
    auto [i,z]=cells[k];auto &v=pending.at(cells[k]);bool ok=true;
    if(local){for(auto &flag:v)if(!replace_flag(flag)){ok=false;break;}}
    else{List job;for(auto &flag:v){if(flag.rest.empty()){ok=false;break;}job.emplace_back(flag.side,flag.rest);}if(ok)ok=protect(i,z,job);}
    f<<k<<" "<<i<<" "<<z<<" "<<ok<<"\n";n++;okn+=ok;
    if(n%100==0)f.flush();if(n%100==0)cerr<<"phase "<<phase<<" shard "<<s<<" "<<n<<" accepted "<<okn<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
   }
   f<<"END "<<n<<" "<<okn<<" "<<checked.size()<<" "<<good<<" "<<local_tests<<" "<<local_success<<" "<<empty_ratio<<"\n";f.flush();check(bool(f),"shard flush");f.close();check(rename((path+".tmp").c_str(),path.c_str())==0,"shard rename");
  };
  vector<pid_t> ps;vector<string> paths;
  for(int s=0;s<workers;s++){
   string path=string(outdir)+"/phase"+to_string(phase)+".part"+to_string(s)+".txt";paths.push_back(path);
   // Checkpointed complete shard files are externally hash-bound before
   // use; never treat stray partial files or logs as accepted.
   if(getenv("LOCAL_PHASE_RESUME")&&ifstream(path).good())continue;
   pid_t child=fork();check(child>=0,"fork");if(child==0){try{run(s,path);_exit(0);}catch(exception&e){cerr<<"shard "<<s<<" "<<e.what()<<"\n";_exit(1);}}ps.push_back(child);
  }
  bool all=true;for(pid_t p:ps){int st=0;if(waitpid(p,&st,0)!=p||!WIFEXITED(st)||WEXITSTATUS(st)!=0)all=false;}check(all,"incomplete phase");
  vector<pair<int,int>> accepted;long tn=0,okall=0,tc=0,gc=0,lt=0,ls=0,er=0;
  for(int s=0;s<workers;s++){
   ifstream f(paths[s]);check(bool(f),"read shard");long n=0,okn=0;string line;bool ended=false;
   while(getline(f,line)){istringstream q(line);string token;q>>token;
    if(token=="END"){long a,b,c,d,e,g,h;check(bool(q>>a>>b>>c>>d>>e>>g>>h)&&a==n&&b==okn&&c>=0&&d>=0&&e>=0&&g>=0&&h>=0&&((q>>ws).eof()),"shard summary");tn+=a;okall+=b;tc+=c;gc+=d;lt+=e;ls+=g;er+=h;ended=true;check(f.peek()==EOF,"shard trailing");break;}
    int k=stoi(token),i,z,ok;check(bool(q>>i>>z>>ok)&&(q>>ws).eof()&&k==s+n*workers&&0<=k&&k<int(cells.size())&&cells[k]==make_pair(i,z)&&(ok==0||ok==1),"shard identity");n++;okn+=ok;if(ok)accepted.emplace_back(i,z);
   }
   check(ended&&s+n*workers>=int(cells.size()),"missing shard row");
  }
  check(tn==long(cells.size())&&okall==long(accepted.size()),"phase partition");sort(accepted.begin(),accepted.end());check(adjacent_find(accepted.begin(),accepted.end())==accepted.end(),"duplicates");
  string base=string(outdir)+"/phase"+to_string(phase)+".json";ofstream out(base+".tmp");check(bool(out),"phase report");
  out<<"{\"phase\":"<<phase<<",\"resolution\":"<<S<<",\"depth\":"<<depth<<",\"cutoff\":"<<cutoff<<",\"local\":"<<local<<",\"input_cells\":"<<cells.size()<<",\"stats_prefix_may_be_partial\":"<<(getenv("LOCAL_PHASE_RESUME_PARTIAL")?"true":"false")<<",\"verified\":[";bool comma=false;
  for(auto [i,z]:accepted){if(comma)out<<",";comma=true;out<<"["<<i<<","<<z;for(auto &v:pending.at({i,z}))out<<",["<<v.side<<","<<v.count<<",\""<<v.rest<<"\"]";out<<"]";pending.erase({i,z});}
  out<<"],\"tested\":"<<tc<<",\"success\":"<<gc<<",\"local_tests\":"<<lt<<",\"local_success\":"<<ls<<",\"empty_ratio\":"<<er<<",\"remaining\":"<<pending.size()<<"}\n";out.close();check(rename((base+".tmp").c_str(),base.c_str())==0,"phase report rename");
  cerr<<"COMPLETE phase "<<phase<<" tried "<<tn<<" accepted "<<okall<<" remaining "<<pending.size()<<"\n";
 }
 ofstream out(string(outdir)+"/remaining.txt");for(auto &[k,v]:pending)out<<k.first<<" "<<k.second<<"\n";
 cerr<<"FINAL subset unprocessed "<<pending.size()<<" cells\n";return pending.empty()?0:2;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
