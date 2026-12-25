"""Experimental deterministic per-layer parallel runner for checkpoint replay.
Parent state and all donor reads from earlier layers remain unchanged.
Children evaluate disjoint tasks in isolated processes, then parent restores
sorted task outputs, checks subset/row binding, and aggregates exact counts.
This is not an accepted certificate until matched against original output.
"""
from pathlib import Path
src=Path('research/2026-12-25-revisable/branch/branch-resume.cpp')
s=src.read_text().replace('#include <ctime>','#include <ctime>\n#include <sys/wait.h>\n#include <unistd.h>')
first=s.index('        for(auto& task:todo) {\n            if(++walked')
end=s.index('        earned.emplace_back(start_rows);',first)
body=s[first:end]
start=body.index('            int id=task.id')
stop=body.rindex('        }')
inner=body[start:stop]
replacement='''        auto run_task=[&](Task &task,Int &outstanding,Int &boxes){
'''+inner+'''
        };
        int workers=1;
        if(const char* e=getenv("BRANCH_WORKERS"))workers=stoi(e);
        check(1<=workers&&workers<=16,"parallel worker count");
        if(workers==1){
            for(auto& task:todo){
                if(++walked%100000==0)
                    cerr<<"pass "<<pass<<" rows "<<walked<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
                run_task(task,outstanding,boxes);
            }
        }else{
            int count=int(todo.size());
            workers=min(workers,max(1,count));
            vector<pid_t> pids;
            vector<string> paths;
            auto part=[&](int p){return int((int64_t(count)*p)/workers);};
            for(int p=0;p<workers;p++){
                string path=string(argv[5])+".layer-"+to_string(pass)+".part-"+to_string(p)+"."+to_string(getpid());
                paths.push_back(path);
                pid_t pid=fork();check(pid>=0,"fork");
                if(pid==0){
                    try{
                        Int miss=0,bx=0;
                        for(int i=part(p);i<part(p+1);i++)run_task(todo[i],miss,bx);
                        ofstream f(path,ios::binary);check(bool(f),"worker output");
                        auto put=[&](auto a){f.write(reinterpret_cast<char*>(&a),sizeof(a));};
                        put(miss);put(bx);
                        int num=part(p+1)-part(p);put(num);
                        for(int i=part(p);i<part(p+1);i++){
                            auto &t=todo[i];put(t.id);
                            int k=t.left.size();put(k);
                            for(auto b:t.left){put(b.a);put(b.b);}
                        }
                        f.flush();check(bool(f),"worker output flush");
                        f.close();
                        cerr<<"DONE pass "<<pass<<" shard "<<p<<" rows "<<num
                            <<" boxes "<<bx<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
                        _exit(0);
                    } catch(const exception& e){cerr<<"worker "<<p<<" failed "<<e.what()<<endl;_exit(1);}
                }
                pids.push_back(pid);
            }
            bool ok=true;
            for(pid_t p:pids){int status=0;pid_t got=waitpid(p,&status,0);if(got!=p||!WIFEXITED(status)||WEXITSTATUS(status)!=0)ok=false;}
            check(ok,"worker failed; discard this entire incomplete layer");
            for(int p=0;p<workers;p++){
                ifstream f(paths[p],ios::binary);check(bool(f),"worker file");
                auto get=[&](auto& a){f.read(reinterpret_cast<char*>(&a),sizeof(a));check(bool(f),"worker short read");};
                Int miss,bx;int num;get(miss);get(bx);get(num);
                check(miss>=0&&bx>=0&&num==part(p+1)-part(p),"worker header");
                Int recount=0;
                for(int i=part(p);i<part(p+1);i++){
                    auto& t=todo[i];int id,k;get(id);get(k);
                    check(id==t.id && 0<=k && k<=D,"worker row binding");
                    Row row;
                    for(int j=0;j<k;j++){int l,h;get(l);get(h);
                        check(0<=l&&l<h&&h<=D&&(row.empty()||row.back().b<l),"worker row");
                        bool valid=false;for(auto [a,b]:t.left)if(a<=l&&h<=b){valid=true;break;}
                        check(valid,"worker nonmonotone residual");row.push_back({l,h});recount+=h-l;
                    }
                    t.left=move(row);
                }
                check(f.peek()==EOF&&recount==miss,"worker count or trailing data");
                outstanding+=miss;boxes+=bx;
                f.close();check(remove(paths[p].c_str())==0,"remove shard");
            }
        }
'''
s=s[:first]+replacement+s[end:]
out=src.with_name('branch-parallel.cpp');out.write_text(s)
