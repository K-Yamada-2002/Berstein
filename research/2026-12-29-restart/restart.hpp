// A pass succeeds for an alarm/history pair only after every potentially
// contributing old parent has passed. Per-test limits can only defer.
namespace rescue {
struct Settings {
    int resolution, length, local;
    int cap, short_cap, groups, sub, depth, pivot_depth, turns;
    int back, start_back, trial, retry, late, trim, soon, priority;
    int max_boxes, max_visits;
    int stride=0,second=0,splitfirst=0,wide=0,dir=0,reverse_pick=0;
};
const vector<Settings> passes{
    {16,12,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3300,0},
    {16,12,0,16000,8500,1100,3,15,0,0,9,0,13000,0,0,300,1,6,1600,255000},
    {16,12,0,69000,10500,1700,8,19,15,1,10,0,47000,0,0,660,1,6,3400,480000,0,0,1},
    {16,12,0,96000,13000,2000,9,21,16,2,11,0,46000,12000,1,840,1,5,5200,960000,5,13500,1,10,0,1},
    {32,14,1,375000,16000,5000,16,27,18,3,16,0,93000,34000,1,920,1,4,13100,5540000,5,24000,1,11},
    {32,14,1,490000,16000,6000,18,27,18,3,16,0,93000,34000,1,920,1,4,41000,19500000,5,24000,1,11},
};
Settings params;
void setup(int j) {
    const auto& p=passes.at(j);
    params=p;
    refine(p.resolution);
    offers.clear();
    checked.clear();
    depth=p.length;
    local_proof=p.local?repair:nullptr;
    cutoff=4;
    cap=p.cap;
    maxpairs=p.groups;
    submax=p.sub;
    depthlim=p.depth;
    centerDepth=p.pivot_depth;
    turns=p.turns;
    back=p.back;
    firstsplit=p.start_back;
    early=p.trial;
    lastchance=p.retry;
    delay=p.late;
    trimmax=p.trim;
    soon=p.soon;
    priority=p.priority;
    tighten=true;
    distinguish=j>=1;
    stride=p.stride;
    second=p.second;
    splitfirst=p.splitfirst;
    wide=p.wide;
    dir=p.dir;
    reverse_pick=p.reverse_pick;
    check(back<=22&&cap<=2000000&&turns<=6&&wide<=12,"limits");
}

struct Job { int line; Flag flag; int variant; };
vector<Job> jobs(const char* path,const map<pair<int,int>,vector<Flag>>& exclusions) {
    ifstream input(path);
    check(bool(input),"open pending flags");
    int i,z,h,c,j,no=0;
    vector<Job> result;
    set<array<int,5>> seen;
    set<pair<int,int>> cells;
    while(!(input>>ws).eof()){
        check(bool(input>>i>>z>>h>>c>>j),"pending flag");
        check(seen.insert({i,z,h,c,j}).second,"duplicate flag");
        cells.emplace(i,z);
        ++no;
        const auto& list=j==ban?exclusions.at({i,z}):flags.at(i);
        int matches=0;
        for(const auto& f:list)if(f.z==z&&f.side==h&&f.count==c&&f.rule==j){
            ++matches;
            if(j==guarded_rule||j==8){
                for(int v=1;v<=7;v++)result.push_back({no,f,v});
            }else result.push_back({no,f,0});
        }
        check(matches==1,"unmatched flag");
    }
    check(no==3892&&cells.size()==1533&&result.size()==18028,"pending counts");
    return result;
}

// A successful restart proves coverage for the whole parent box after
// the history intersection. Use the entire input as key, including
// alert, history, paths and all components of the height set. There
// is no dependence on the source rank after q.need is computed.
set<vector<Int>> solved;
Int vacuous=0, attempts=0, successes=0, reused=0;
bool try_move(const Query& q,int side,int n,bool last,const Path& x,const Path& y,const Flag& alert) {
    ++attempts;
    Range a{shape(sides[q.i],q.box.x.a),shape(sides[q.i],q.box.x.b)};
    Range b{shape(sides[q.j],q.box.y.a),shape(sides[q.j],q.box.y.b)};
    if(n>=0){
        // As in parents(), the triggering history must have reached
        // the parent. Use its unrounded shape enclosure here.
        Range& src=side?b:a;
        src=meet(src,hist.reach.at(n));
        if(none(src)){++vacuous;return true;}
    }
    vector<Int> key{q.i,q.j,q.sign,a.lo,a.hi,b.lo,b.hi,q.low,q.high};
    key.insert(key.end(),{alert.rule,alert.count,alert.side,alert.id,alert.z,side,x.u,y.u,n});
    for(auto r:q.need) {
        key.push_back(r.lo);
        key.push_back(r.hi);
    }
    if(solved.count(key)){++reused;return true;}
    Task task;
    task.px=&x;task.py=&y;task.alert=&alert;task.marked=side;task.tag=n;
    int saved=cap;
    if(!last)cap=min(cap,params.short_cap);
    bool ok=task.cover(q.i,q.j,q.sign,a,b,{q.low,q.high},q.need);
    cap=saved;
    spent+=task.nodes;
    successes+=ok;
    if(ok&&solved.size()<180000)solved.insert(std::move(key));
    return ok;
}

void stats(){
    cout<<"\"ordinary_responses\":"<<matched_old<<",\"incompatible\":"<<distinct
        <<",\"separated\":"<<separate<<",\"omitted_vertices\":"<<no_vertex<<",";
    cout<<"\"trials\":"<<attempts<<",\"empty\":"<<vacuous<<",\"reused\":"<<reused<<",\"tasks\":"<<all.calls
        <<",\"covered\":"<<all.whole<<",\"groups\":"<<all.groups
        <<",\"visits\":"<<all.visits<<",\"offers\":"<<all.moves
        <<",\"intervals\":"<<all.donations<<",\"leaves\":"<<all.leaves
        <<",\"rewind_trials\":"<<tries_back<<",\"rewind_passed\":"<<worked
        <<",\"max_back\":"<<all.back<<",\"max_split\":"<<all.depth
        <<",\"centers\":"<<pivots<<",\"centered_passed\":"<<mapped;
    check(all.whole==successes&&attempts==all.calls+vacuous+reused,"accounting");
}

void level(const vector<Job>&remaining){
    open_flags.clear();certified.clear();
    for(auto &job:remaining){
        const auto &f=job.flag;
        int n=f.rule==ban?f.count:(job.variant?hist.extended(job.variant-1,f.count):-1);
        open_flags[f.id].push_back({f.z,f.side,n,f.bit});
    }
}
void supplement(const map<pair<int,int>,vector<Flag>>& exclusions,const char* path){
    vertices();starts();
    fast();
    shape_hulls();
    auto remaining=jobs(path,exclusions);

    int first=0,last=int(passes.size());
    cout<<"{\"jobs\":"<<remaining.size()<<",\"rounds\":[";
    for(int j=first;j<last&&!remaining.empty();j++){
        if(j!=first)cout<<",";
        setup(j);level(remaining);
        solved.clear();
        vector<Job> next;
        int tested=0;
        Int before=all.visits;
        for(auto& u:remaining) {
            enhanced=u.variant;
            spent=0;
            bool ok=replace_flag(u.flag);
            ++tested;
            if(!ok) {
                next.push_back(u);
                cerr<<"defer "<<j<<" "<<u.line<<" "<<u.variant<<" "<<spent<<" "
                    <<double(clock())/CLOCKS_PER_SEC<<endl;
            }
            if(tested%100==0)cerr<<"pass "<<j<<" "<<tested<<" of "<<remaining.size()
                <<" pending "<<next.size()<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
        cout<<"{\"mesh\":"<<S<<",\"tested\":"<<tested<<",\"remaining\":"<<next.size()
            <<",\"visits\":"<<all.visits-before<<"}"<<flush;
        cerr<<"end pass "<<j<<" "<<tested<<" pending "<<next.size()
            <<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
        remaining=std::move(next);
    }
    cout<<"],\"remaining\":"<<remaining.size()<<",\"pairs\":"<<pairc
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes
        <<",\"ordinary_visits\":"<<work<<",\"local_tests\":"<<local_tests
        <<",\"local_success\":"<<local_success<<",";
    stats();
    cout<<"}"<<endl;
    check(remaining.empty(),"unresolved restarts");
}
} // namespace rescue

bool substitute(const Query& q,int side,int n,bool last,int hit,const Path& x,const Path& y,const Flag& alert){
    if(!rescue::cap||(!last&&hit>6&&hit%3!=1))return false;
    return rescue::try_move(q,side,n,last,x,y,alert);
}
bool over_limit(int hit){
    return hit>rescue::params.max_boxes||spent>rescue::params.max_visits;
}
