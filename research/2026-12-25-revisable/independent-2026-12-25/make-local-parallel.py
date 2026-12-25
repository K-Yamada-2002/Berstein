"""Deterministic parallel first inverse-preimage pass of #127 local.cpp.
Original replace_flag/Query/geometry are unchanged. All later phases are
serial in the original order, with the original cache reset.
"""
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
s=s.replace('#include "../steer/steer.cpp"','#include "../steer/steer.cpp"\n#include <unistd.h>\n#include <sys/wait.h>\n#include <ctime>')
old='''    for(const auto &v:flags) for(const auto &f:v) {
        check(f.rest.empty()||R[f.id][f.z]>int(f.rest.size()),"premise");
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].push_back(f);
        ++refused;
    }
'''
new=r'''    vector<const Flag*> jobs;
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
'''
assert s.count(old)==1
s=s.replace(old,new)
Path(sys.argv[2]).write_text(s)
