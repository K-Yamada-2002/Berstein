"""Same ordinary exact reverse checker, grouping contiguous height cells
with the same row, side, rule and trigger-prefix count. Group success proves
every constituent; failure is split, never credited. Initial pass only.
"""
from pathlib import Path
from shutil import copytree
from hashlib import sha256
src=Path('shape-tree');dst=Path('span-tree');copytree(src,dst,dirs_exist_ok=True)
p=dst/'research/2026-12-25-revisable/reroute/replace.hpp';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('    int b,z;','    int b,z,zh;')
rep('Query::knot(x1,z+1,true),Query::knot(y1,z+1,true)','Query::knot(x1,zh,true),Query::knot(y1,zh,true)')
rep('if(local_proof && (hit>2||!(dx||dy||dk))','if(local_proof && zh==z+1 && (hit>2||!(dx||dy||dk))')
p.write_text(s)
p=dst/'research/2026-12-28-escape/pair-full.cpp';s=p.read_text()
rep('int good=0, cutoff=6; long long evictions=0;','int good=0, cutoff=6; long long evictions=0;\nint bundle_hi=-1,bundle_rank=-1;long long bundle_tests=0,bundle_accept=0,bundle_split=0;')
rep('cost?int(R[id][f.z])+cost:1','cost?(bundle_rank<0?int(R[id][f.z]):bundle_rank)+cost:1')
rep('int z=flip?D-1-f.z:f.z;','int finish_z=bundle_hi<0?f.z+1:bundle_hi;\n    int z=flip?D-finish_z:f.z, zh=flip?D-f.z:finish_z;check(0<=z&&z<zh&&zh<=D,"bundle endpoints");')
rep('Query::knot(x1,z+1,true), yhi=Query::knot(y1,z+1,true)','Query::knot(x1,zh,true), yhi=Query::knot(y1,zh,true)')
rep('Test test{x,y,sw?-1-k:k,z};','Test test{x,y,sw?-1-k:k,z,zh};')
a=s.index('    for(const auto &v:flags) for(const auto &f:v) {',s.index('int main('));b=s.index('    check(walked==count&&active.empty(),"missing flag");',a)
code='''    if(!getenv("PAIR_RESUME_FILE")) {
        check(!local_proof,"bundle initial only");
        vector<Flag> row;
        // Capture all flags on each receiver row, order by exact grouping
        // fields, then by contiguous height cells. No flag is omitted.
        auto discharge=[&](auto&& self,const vector<Flag>& q,size_t a,size_t b)->void {
            check(a<b,"bundle nonempty");
            trim_memo();
            const auto& f=q[a];bundle_hi=q[b-1].z+1;bundle_rank=19;
            for(size_t k=a;k<b;++k){const auto& g=q[k];check(g.id==f.id&&g.side==f.side&&g.count==f.count&&g.rule==f.rule&&g.bit==f.bit&&(k==a||g.z>q[k-1].z),"bundle exact constituents");bundle_rank=min(bundle_rank,int(R[g.id][g.z]));}
            ++bundle_tests;
            bool ok=replace_flag(f);
            bundle_hi=bundle_rank=-1;
            if(ok){++bundle_accept;cerr<<"bundle accept "<<f.id<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<" "<<f.z<<" "<<q[b-1].z+1<<"\\n";return;}
            if(b-a==1){pending[{f.id,f.z}].push_back(f);++refused;cerr<<"initial fail "<<f.id<<" "<<f.z<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<"\\n";return;}
            ++bundle_split;size_t m=a+(b-a)/2;self(self,q,a,m);self(self,q,m,b);
        };
        for(const auto& v:flags){
            if(v.empty())continue;
            walked+=v.size();
            if(v.front().id<LO||v.front().id>=HI)continue;
            selected+=v.size();row=v;
            sort(row.begin(),row.end(),[](const Flag&a,const Flag&b){return tie(a.side,a.count,a.rule,a.z)<tie(b.side,b.count,b.rule,b.z);});
            size_t a=0;
            while(a<row.size()){
                size_t b=a+1;
                while(b<row.size()&&row[b].side==row[a].side&&row[b].count==row[a].count&&row[b].rule==row[a].rule&&row[b].z-row[a].z<32)++b;
                discharge(discharge,row,a,b);a=b;
            }
            if(selected%10000<v.size())cerr<<"bundle progress "<<v.front().id<<" "<<selected<<" "<<refused<<" "<<double(clock())/CLOCKS_PER_SEC<<"s\\n";
        }
        cerr<<"bundle census "<<bundle_tests<<" "<<bundle_accept<<" "<<bundle_split<<"\\n";
    } else {
'''+s[a:b]+'''    }
'''
s=s[:a]+code+s[b:];rep('++pass;if(pass<resume)continue;','++pass;if(pass<resume || getenv("PAIR_INITIAL_ONLY"))continue;');p.write_text(s)
for p in (p,dst/'research/2026-12-25-revisable/reroute/replace.hpp'):print(sha256(p.read_bytes()).hexdigest(),p)
