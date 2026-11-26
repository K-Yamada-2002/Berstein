from pathlib import Path
from os import environ
fast=Path(environ.get('FAST_SRC','fast.cpp')).read_text()
# Use union within each child ratio bin, then intersection across all possible bins.
# Sparse range AND gives precisely the intersection of their elementary knot segments.
p=fast.index(' while(true){')
q=fast.index('  next=alive;',p)
fast=fast[:p]+''' if(knots.size()<2||knots.size()>65)throw runtime_error("need 1..64 elementary bands");
 int J=int(knots.size())-1;
 vector<uint64_t> bandflags;
 for(auto[lo,hi]:band_indices){
   uint64_t bits=0;for(int p=lo;p<hi;++p)bits|=uint64_t(1)<<p;
   bandflags.push_back(bits);
 }
 vector<int> lg(B+1,0);for(int i=2;i<=B;++i)lg[i]=lg[i/2]+1;
 vector<vector<uint64_t>> span(lg[B]+1,vector<uint64_t>(N));
 while(true){
  for(int cell=0;cell<N;++cell){
   uint64_t bits=0;
   for(int t=0;t<T;++t)if(alive[cell*T+t])bits|=bandflags[t];
   span[0][cell]=bits;
  }
  for(int lev=1;lev<=lg[B];++lev)for(int g=0;g<S*S;++g)
   for(int k=0;k+(1<<lev)<=B;++k)
     span[lev][g*B+k]=span[lev-1][g*B+k]&span[lev-1][g*B+k+(1<<(lev-1))];
'''+fast[q:]
p=fast.index('    vector<I> available;')
q=fast.index('    for(I band:joined)',p)
fast=fast[:p]+'''    int lev=lg[rect.hi-rect.lo+1];
    auto bits=span[lev][rect.child*B+rect.lo]&span[lev][rect.child*B+rect.hi-(1<<lev)+1];
    vector<I> joined;
    for(int j=0;j<J;){
       if(!((bits>>j)&1)){++j;continue;}
       int k=j+1;
       while(k<J&&((bits>>k)&1))++k;
       joined.push_back({knots[j],knots[k]});j=k;
    }
'''+fast[q:]
p=fast.index('   if(cell==root){\n    root_certificate')
q=fast.index('\n  };',p)
fast=fast[:p]+fast[q:]
fast=fast.replace('vector<unsigned char> alive(N*T,1),next;vector<int> prefix(S*S*T*(B+1));',
                  'vector<unsigned char> alive(N*T,1),next;')
Path('union-search.cpp').write_text(fast)
# Separate audit uses exact interval sweeps. It neither uses elementary masks
# nor the sparse table, and retains pinned outward dyadic endpoint arithmetic.
audit=Path(environ['PINNED_AUDIT_SRC']).read_text()
p=audit.index('    bool available(')
q=audit.index('    bool mapped_bins(',p)
audit=audit[:p]+'''    std::vector<Range> common_bands(int geometry,int first,int last) const {
        require(first>=0 && first<=last && last<data.bins(),"invalid child-bin range");
        std::vector<Range> common{{0,unit}};
        for(int k=first;k<=last&&!common.empty();++k){
            std::vector<Range> row;
            for(int t=0;t<data.types;++t)if(alive[index(geometry,k,t)])row.push_back(data.bands[t]);
            std::sort(row.begin(),row.end(),[](Range a,Range b){return a.lower<b.lower;});
            std::vector<Range> union_row;
            for(Range a:row) {
                if(!union_row.empty()&&a.lower<=union_row.back().upper) {
                    union_row.back().upper=std::max(union_row.back().upper,a.upper);
                } else union_row.push_back(a);
            }
            std::vector<Range> next;
            for(std::size_t i=0,j=0;i<common.size()&&j<union_row.size();){
                auto a=common[i], b=union_row[j];
                auto lo=std::max(a.lower,b.lower), hi=std::min(a.upper,b.upper);
                // An isolated endpoint may be discarded conservatively.
                if(lo<hi)next.push_back({lo,hi});
                if(a.upper<b.upper)++i;else ++j;
            }
            common.swap(next);
        }
        return common;
    }
'''+audit[q:]
p=audit.index('            std::vector<Range> permitted;')
q=audit.index('            for(Range band:merged)',p)
audit=audit[:p]+'''            auto merged=common_bands(x.state*data.states+y.state,first,last);
'''+audit[q:]
p=audit.index('        unavailable_prefix.resize(')
q=audit.index('        for(auto band:data.bands)',p)
audit=audit[:p]+audit[q:]
audit=audit.replace('    std::vector<int> unavailable_prefix;\n','')
Path('union-audit.cpp').write_text(audit)
