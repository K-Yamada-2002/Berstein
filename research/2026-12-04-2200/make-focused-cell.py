from pathlib import Path
p=Path('repo/research/2026-11-29-evening-palindrome/src/audit-closure.cpp')
s=p.read_text()
old='    explicit Verifier(const std::string& input,const std::string& bits):data(read_input(input)) {'
new='''    int focus=-1,focus_bin=0;
    Range focus_rho{0,0};
    explicit Verifier(const std::string& input,const std::string& bits):data(read_input(input)) {
      if(const char* f=std::getenv("FOCUS_FILE")){
        std::ifstream f0(f);
        audit::require(bool(f0>>focus>>focus_bin),"missing focus descriptor");
        audit::require(0<=focus&&focus<data.states*data.states&&
                       data.first<=focus_bin&&focus_bin<=data.last,"invalid focus index");
        const auto i=focus/data.states,j=focus%data.states;
        audit::require(i!=j,"focus sides must be distinct");
        for(int m:{i,j}) {
         const Range n=read_range(f0),o=data.sides[m].shape;
         audit::require(o.lower<=n.lower&&n.upper<=o.upper,"shape domain outside source box");
         data.sides[m].shape=n;
        }
        focus_rho=read_range(f0);
        const int k=focus_bin-data.first;
        audit::require(data.grid[k].lower<=focus_rho.lower&&focus_rho.upper<=data.grid[k+1].upper,
                       "focused ratio outside source bin");
      }'''
assert s.count(old)==1;s=s.replace(old,new)
old='Range ratio{data.grid[k].lower,data.grid[k+1].upper};'
new='''Range ratio{data.grid[k].lower,data.grid[k+1].upper};
        if(focus>=0) {
          require(geometry==focus&&k+data.first==focus_bin,"only inspect the specified focus cell");
          ratio=focus_rho;
        }'''
assert s.count(old)==1;s=s.replace(old,new)
Path('focused-cell.cpp').write_text(s)
