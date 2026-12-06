"""Try verified witnesses within the already-seen frontier first.
Never interpret a preference miss as rejection; use the original mask then.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('std::vector<uint64_t> elementary;','std::vector<uint64_t> elementary,preferred;')
a=s.index('        normalized_bound.resize')
s=s[:a]+'''        if(const char* f=std::getenv("PREFER_ATOMS")){
            std::ifstream input(f,std::ios::binary);
            std::vector<unsigned char> q(size);
            input.read(reinterpret_cast<char*>(q.data()),size);
            require(input.gcount()==std::streamsize(size)&&input.peek()==std::char_traits<char>::eof(),"bad preference mask");
            preferred.resize(elementary.size(),0);
            for(size_t a=0;a<size;++a){
                require(q[a]<=1,"bad preference bit");
                if(q[a])preferred[a/data.types]|=band_flags[a%data.types];
            }
        }
'''+s[a:]
s=s.replace('common_bands(int geometry,int first,int last) const','common_bands(int geometry,int first,int last,bool lean) const')
s=s.replace('        uint64_t z=row[first];\n        for(int g=first+1;g<=last&&z;++g)z&=row[g];','''        uint64_t z=row[first];
        const auto* P=lean?&preferred[std::size_t(geometry)*data.bins()]:nullptr;
        if(P)z&=P[first];
        for(int g=first+1;g<=last&&z;++g){z&=row[g];if(P)z&=P[g];}''')
s=s.replace('bool check(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result) const {','bool check_using(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result,bool lean) const {')
s=s.replace('common_bands(x.state*data.states+y.state,first,last)','common_bands(x.state*data.states+y.state,first,last,lean)')
a=s.index('    bool verify_cell(')
s=s[:a]+'''    bool check(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result) const {
        if(preferred.empty())return check_using(geometry,k,adopted,errors,result,false);
        std::ostringstream discarded_preference_diagnostic;
        CellResult trial;
        if(check_using(geometry,k,adopted,discarded_preference_diagnostic,trial,true)){
            result=std::move(trial);
            return true;
        }
        bool ok=check_using(geometry,k,trial.failed_atoms,errors,result,false);
        for(auto t:adopted)if(!trial.per_atom[t].empty())result.per_atom[t]=std::move(trial.per_atom[t]);
        return ok;
    }
'''+s[a:]
Path(sys.argv[2]).write_text(s)
