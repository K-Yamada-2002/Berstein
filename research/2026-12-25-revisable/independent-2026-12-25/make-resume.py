"""Construct an experimental checkpoint loader; no changes to actual cover test."""
from pathlib import Path
src=Path("research/2026-12-25-revisable/branch/branch.cpp")
s=src.read_text()
s=s.replace('check(argc==6 || argc==7,"branch chart table limit first_depth residual [early]");','check(argc==9,"branch chart table limit first_depth residual early completed-passes prefix-records");')
s=s.replace('ofstream residual(argv[5]), early;\n    if(argc==7) early.open(argv[6]);','ofstream residual(argv[5],ios::app), early(argv[6],ios::app);')
s=s.replace('if(pass>=5 || argc==7) {','{')
needle='const int start_rows=int(todo.size());\n    auto start=clock();'
insert=r'''const int start_rows=int(todo.size());
    const int completed=stoi(argv[7]);
    check(0<=completed && completed<=limit,"resume count");
    // Loader receives only complete, previously generated layers. Every
    // retained run is checked to lie inside the previous residual and to
    // progress monotonically. This reconstructs complete/earned from task.left
    // exactly as the unmodified cover loop does after each full pass.
    ifstream resume(argv[8]); check(bool(resume),"resume file");
    string line;
    bool more=bool(getline(resume,line));
    for(int rank=1;rank<=completed;rank++) {
        vector<Task> next;
        earned.emplace_back(start_rows);
        int previous_id=-1; long long missing=0;
        for(auto &task:todo){
            Row left;
            int here=-1, layer=-1;
            if(more){ istringstream tmp(line); check(bool(tmp>>layer>>here),"resume header"); }
            if(more && layer==rank && here==task.id){
                check(here>previous_id,"resume sorted"); previous_id=here;
                istringstream in(line);int rr,id,l,h;in>>rr>>id;
                while(in>>l){check(bool(in>>h)&&0<=l&&l<h&&h<=D&&(left.empty()||left.back().b<l),"resume interval");left.push_back({l,h});}
                check(in.eof()&&!left.empty(),"resume run");
                more=bool(getline(resume,line));
            } else if(more) {
                check(layer>rank || (layer==rank && here>task.id),"stale/inconsistent resume row");
            }
            // A layer is authoritative only when matched to a completed run.
            // Its residual must be subset of the previous unresolved set.
            for(auto [l,h]:left){
                bool valid=false;for(auto [a,b]:task.left)if(a<=l&&h<=b){valid=true;break;}
                check(valid,"resume nonmonotone"); missing+=h-l;
            }
            task.left=std::move(left);
            int position=index_of[task.id];
            if(task.left.empty()){complete[position]=rank;continue;}
            Row& dest=earned.back()[position];int pos=0;
            for(auto [a,b]:table[task.id]){
                while(pos<int(task.left.size())&&task.left[pos].a<b){
                    auto [l,h]=task.left[pos++];check(a<=l&&h<=b,"resume bad residual");
                    if(a<l)dest.push_back({a,l});a=h;
                }
                if(a<b)dest.push_back({a,b});
            }
            check(pos==int(task.left.size()),"resume unaccounted");
            next.push_back(std::move(task));
        }
        todo.swap(next);
        if(rank>=9)vector<Row>().swap(earned[rank-8]);
        cerr<<"RESTORED layer "<<rank<<" incomplete "<<todo.size()<<" missing "<<missing<<endl;
    }
    check(!more,"resume trailing rows");
    pass=completed;
    auto start=clock();'''
assert needle in s
s=s.replace(needle,insert)
s=s.replace('if(pass>1) cout<<",";','if(pass>completed+1) cout<<",";')
# Diagnostic only: initial layers omitted in JSON; subsequent exact output checked
out=src.with_name("branch-resume.cpp")
out.write_text(s)
