from pathlib import Path
p=Path('normal.cpp')
s=p.read_text()
a='    int first=0,last=int(passes.size());'
b='''    int stage=stoi(getenv("SLICE_STAGE"));
    int lo=stoi(getenv("SLICE_LO")),hi=stoi(getenv("SLICE_HI"));
    check(0<=stage&&stage<int(passes.size()),"slice stage");
    const char* active_path=getenv("SLICE_ACTIVE");
    check(active_path,"missing active list");
    set<pair<int,int>> active;
    ifstream af(active_path);
    int line,v;
    while(af>>line>>v)check(active.emplace(line,v).second,"duplicate active");
    check(af.eof(),"active parsing");
    remaining.erase(remove_if(remaining.begin(),remaining.end(),[&](const Job&u){
        return !active.count({u.line,u.variant});
    }),remaining.end());
    check(remaining.size()==active.size()&&lo>=0&&lo<hi&&hi<=int(remaining.size()),"slice interval");
    int first=stage,last=stage+1;'''
assert s.count(a)==1
s=s.replace(a,b)
a='''        for(auto& u:remaining) {
            enhanced=u.variant;'''
b='''        for(int k=lo;k<hi;k++) {
            auto& u=remaining.at(k);
            enhanced=u.variant;'''
assert s.count(a)==1
s=s.replace(a,b)
a='''    check(remaining.empty(),"unresolved restarts");'''
b='''    cerr<<"slice complete "<<stage<<" "<<lo<<" "<<hi<<" active "<<active.size()<<endl;'''
assert s.count(a)==1
s=s.replace(a,b)
Path('supp-slice.cpp').write_text(s)
