"""Derive a bounded adaptive local subbox test from the independent arithmetic."""
from pathlib import Path
import json,sys
for stem in sys.argv[1:]:
    words=json.loads(Path(stem+".json").read_text())["ext"]
    lines=[]
    for w in words:
        a,b,c,d=1,0,0,1
        for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
        lines.append(f"{a} {b} {c} {d}")
    Path(stem+".dat.words").write_text("\n".join(lines)+"\n")
s=Path("split-audit.cpp").read_text()
s=s.replace('    Counts counts;', '    Counts counts;\n    std::vector<std::array<Integer,4>> word_matrices;')
p=s.index('        for(auto& side:data.sides)')
s=s[:p]+'''        std::ifstream words(input+".words");
        for(int e=0;e<data.extensions;++e){
           std::array<Integer,4> z{};
           for(auto& a:z) {words>>a;require(a>=0&&a<32768,"unexpected extension matrix size");}
           require(bool(words)&&((z[0]*z[3]-z[1]*z[2])==1||(z[0]*z[3]-z[1]*z[2])==-1),
                   "malformed extension matrix");
           word_matrices.push_back(z);
        }
'''+s[p:]
s=s.replace('bool verify_cell_on(int geometry,int k,Range ratio,std::ostream& errors) {','bool verify_cell_on(int geometry,int k,Range ratio,const Side& left,const Side& right,std::ostream& errors) {')
s=s.replace('        const auto& left=data.sides[geometry/data.states];\n        const auto& right=data.sides[geometry%data.states];\n','')
p=s.index('    bool verify_cell(int geometry,int k,')
q=s.index('    bool run(',p)
s=s[:p]+'''    Side narrow(int index,Range r){
        Side side=data.sides[index];
        side.shape=r;
        prepare_differences(side);
        const Range A=side.tails[side.anchor];
        for(std::size_t e=0;e<side.transitions.size();++e){
            auto& t=side.transitions[e];
            if(t.state<0||t.constant)continue;
            auto M=word_matrices[e];
            const auto& child=data.sides[t.state];
            Range Y=child.tails[child.anchor];
            auto enclosure=[&](Integer v) {
                Range c{M[2]*unit+M[0]*v,M[2]*unit+M[0]*v};
                Range d{M[3]*unit+M[1]*v,M[3]*unit+M[1]*v};
                auto f=quotient(sum({unit,unit},product({v,v},A)),sum(d,product(c,Y)));
                return product(f,f);
            };
            auto a=enclosure(r.lower), b=enclosure(r.upper);
            t.derivative.lower=std::max(t.derivative.lower,std::min(a.lower,b.lower));
            t.derivative.upper=std::min(t.derivative.upper,std::max(a.upper,b.upper));
            require(t.derivative.lower<=t.derivative.upper,"empty local derivative enclosure");
        }
        return side;
    }
    bool test_box(int g,int k,const Side& left,const Side& right,Range scale,int level,std::ostream& errors) {
        std::ostringstream here;
        if(verify_cell_on(g,k,scale,left,right,here))return true;
        if(level<=0){errors<<here.str();return false;}
        Range clips[3]={scale,left.shape,right.shape};
        int j=0;
        // Round-robin split avoids any dependence on floating comparisons.
        for(int x=0;x<3;++x){
            j=(12-level+x)%3;
            if(clips[j].upper-clips[j].lower>1)break;
        }
        auto a=clips[j];
        if(a.upper-a.lower<=1) {errors<<here.str();return false;}
        const Integer m=a.lower+(a.upper-a.lower)/2;
        for(Range t: {Range{a.lower,m},Range{m,a.upper}}){
            if(j==0){if(!test_box(g,k,left,right,t,level-1,errors))return false;}
            if(j==1){auto sub=narrow(g/data.states,t);if(!test_box(g,k,sub,right,scale,level-1,errors))return false;}
            if(j==2){auto sub=narrow(g%data.states,t);if(!test_box(g,k,left,sub,scale,level-1,errors))return false;}
        }
        return true;
    }
    bool verify_cell(int geometry,int k,std::ostream& errors) {
        const auto& left=data.sides[geometry/data.states];
        const auto& right=data.sides[geometry%data.states];
        Range scale{data.grid[k].lower,data.grid[k+1].upper};
        return test_box(geometry,k,left,right,scale,3,errors);
    }
'''+s[q:]
p=s.index('        int first=argc==5?')
s=s[:p]+'''        if(argc==6){
            int g=std::stoi(argv[3]), k=std::stoi(argv[4])-verifier.data.first,
                depth=std::stoi(argv[5]);
            audit::require(depth>=0&&depth<=12&&g>=0&&g<verifier.data.states*verifier.data.states&&
                           k>=0&&k<verifier.data.bins(),"invalid local test request");
            const auto& left=verifier.data.sides[g/verifier.data.states];
            const auto& right=verifier.data.sides[g%verifier.data.states];
            bool passed=verifier.test_box(g,k,left,right,{verifier.data.grid[k].lower,
                    verifier.data.grid[k+1].upper},depth,std::cerr);
            std::cout<<"local proof "<<g<<" "<<k+verifier.data.first<<" depth "<<depth<<" "
                     <<(passed?"PASS":"FAIL")<<" ("<<verifier.counts.cells<<" visited)"<<std::endl;
            return passed?0:1;
        }
'''+s[p:]
s=s.replace('argc==3 || argc==5','argc==3 || argc==5 || argc==6')
Path('shape-audit.cpp').write_text(s)
