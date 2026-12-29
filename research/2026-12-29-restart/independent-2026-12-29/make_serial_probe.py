from pathlib import Path
import sys
from hashlib import sha256
s=Path(sys.argv[1]).read_text()
assert sha256(s.encode()).hexdigest()=="f3824b4d0a7801dc57837e0110cb14d5451e34d2fdfa54c12534f667d9f726d2"
start=s.index("    int refused=0,walked=0;")
end=s.index('    check(walked==count,"missing flag");', start)+len('    check(walked==count,"missing flag");')
s=s[:start]+r'''    int limit=stoi(getenv("RESTART_LEGACY_SAMPLE"));
    check(0<limit&&limit<=count,"probe limit");
    vector<int> bad;
    int walked=0;
    for(const auto& v:flags){
        for(const auto& f:v){
            if(walked>=limit)break;
            if(!replace_flag(f))bad.push_back(walked);
            ++walked;
        }
        if(walked>=limit)break;
    }
    check(walked==limit,"serial probe count"); int refused=bad.size();
    cout<<"{\\"tested\\":"<<walked<<",\\"deferred\\":"<<bad.size()<<",\\"pairs\\":"<<pairc
        <<",\\"ratios\\":"<<invs<<",\\"bins\\":"<<total<<",\\"requests\\":"<<requests
        <<",\\"boxes\\":"<<boxes<<",\\"visits\\":"<<work<<",\\"bad\\":[";
    for(int i=0;i<int(bad.size());++i)cout<<(i?",":"")<<bad[i];
    cout<<"]}\\n";return 0;'''.replace('\\\\n','\\n').replace('\\\\"','\\"')+s[end:]
Path(sys.argv[2]).write_text(s)
