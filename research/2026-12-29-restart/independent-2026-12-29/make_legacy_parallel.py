"""Parallelize only the initial, weak-duty-free replace_flag scan.
No geometric predicate, later ordered protection pass or source input changes.
Counter and pending reconstruction must match the original receipt exactly.
"""
from pathlib import Path
from hashlib import sha256
import sys
src=Path(sys.argv[1])
target=Path(sys.argv[2])
s=src.read_text()
assert sha256(s.encode()).hexdigest()=="f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2"
needle='''    int refused=0,walked=0;
    for(const auto &v:flags) for(const auto &f:v) {
        if(++walked%25000==0)cerr<<walked<<" flags, "<<refused<<" deferred, "
                                    <<double(clock())/CLOCKS_PER_SEC<<"s\\n";
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].push_back(f);
        ++refused;
    }
    check(walked==count,"missing flag");'''
assert s.count(needle)==1
new=r'''    int refused=0,walked=0;
    vector<const Flag*> scan;
    for(const auto& v:flags) for(const auto& f:v) scan.push_back(&f);
    check(scan.size()==size_t(count),"scan order");
    check(!local_proof&&duty.empty()&&names.empty()&&checked.empty()&&offers.empty()
          &&enhanced==0&&good==0&&pairc==0&&invs==0&&total==0&&requests==0&&boxes==0&&work==0,
          "initial scan state");
    int workers=1,limit=count;
    bool probe=false;
    if(const char* e=getenv("RESTART_LEGACY_WORKERS")) workers=stoi(e);
    if(const char* e=getenv("RESTART_LEGACY_SAMPLE")) {probe=true;limit=stoi(e);}
    check(1<=workers&&workers<=16&&0<limit&&limit<=count,"worker controls");
    const char* dir=getenv("RESTART_LEGACY_DIR");
    check(dir!=nullptr,"shard result directory");
    auto part=[&](int i){return int(int64_t(limit)*i/workers);};
    vector<pid_t> pids;
    vector<string> outputs;
    for(int p=0;p<workers;++p) {
        string path=string(dir)+"/first-"+to_string(p)+".txt";
        outputs.push_back(path);
        if(ifstream(path)){check(getenv("RESTART_LEGACY_RESUME"),"refuse existing shard without checked binding");continue;}
        pid_t pid=fork();check(pid>=0,"fork");
        if(pid==0){
            try {
                vector<int> bad;
                for(int i=part(p);i<part(p+1);++i){
                    if(!replace_flag(*scan[i])) bad.push_back(i);
                    if((i-part(p)+1)%25000==0) cerr<<"initial shard "<<p<<" progress "<<i-part(p)+1
                            <<" of "<<part(p+1)-part(p)<<" deferred "<<bad.size()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                }
                check(duty.empty()&&checked.empty()&&names.empty()&&enhanced==0&&good==0,
                      "first scan must not create active protection state");
                ofstream f(path+".tmp");
                check(bool(f),"shard output");
                f<<part(p)<<" "<<part(p+1)<<" "<<bad.size()<<" "<<pairc<<" "<<invs<<" "<<total
                 <<" "<<requests<<" "<<boxes<<" "<<work<<"\\n";
                for(int i:bad)f<<i<<"\\n";
                f.flush();check(bool(f),"shard write");f.close();
                check(rename((path+".tmp").c_str(),path.c_str())==0,"shard rename");
                cerr<<"initial shard "<<p<<" complete "<<part(p+1)-part(p)
                    <<" deferred "<<bad.size()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                _exit(0);
            } catch(const exception& e){cerr<<"shard "<<p<<" "<<e.what()<<endl;_exit(1);}
        }
        pids.push_back(pid);
    }
    bool all=true;
    for(pid_t pid:pids){int status=0;pid_t got=waitpid(pid,&status,0);if(got!=pid||!WIFEXITED(status)||WEXITSTATUS(status)!=0)all=false;}
    check(all,"incomplete first scan");
    vector<int> bad_all;
    for(int p=0;p<workers;++p) {
        ifstream f(outputs[p]);check(bool(f),"shard result");
        int lo,hi,n;Int a,b,c,d,e,g;
        check(bool(f>>lo>>hi>>n>>a>>b>>c>>d>>e>>g),"shard header");
        check(lo==part(p)&&hi==part(p+1)&&0<=n&&n<=hi-lo&&min({a,b,c,d,e,g})>=0,"shard binding");
        walked+=hi-lo;pairc+=a;invs+=b;total+=c;requests+=d;boxes+=e;work+=g;
        int last=lo-1;
        for(int j=0;j<n;++j){int i;check(bool(f>>i)&&i>last&&i<hi,"shard pending index");
            last=i;const auto& flag=*scan[i];pending[{flag.id,flag.z}].push_back(flag);bad_all.push_back(i);++refused;}
        check((f>>ws).eof(),"shard trailing bytes");
    }
    check(walked==limit,"missing flag");
    check(is_sorted(bad_all.begin(),bad_all.end()),"pending order");
    if(probe){
        cout<<"{\\"tested\\":"<<walked<<",\\"deferred\\":"<<refused<<",\\"pairs\\":"<<pairc
            <<",\\"ratios\\":"<<invs<<",\\"bins\\":"<<total<<",\\"requests\\":"<<requests
            <<",\\"boxes\\":"<<boxes<<",\\"visits\\":"<<work<<",\\"bad\\":[";
        for(int i=0;i<int(bad_all.size());++i)cout<<(i?",":"")<<bad_all[i];
        cout<<"]}\\n";return 0;
    }
    check(walked==count,"missing full scan");'''
# raw string uses literal C++ escape sequences; normalize duplicate slash in inserted source.
new=new.replace('\\\\n','\\n').replace('\\\\"','\\"')
s=s.replace('#include <ctime>','#include <ctime>\n#include <sys/wait.h>\n#include <unistd.h>\n#include <cstdio>')
s=s.replace(needle,new)
target.write_text(s)
print(sha256(s.encode()).hexdigest())
