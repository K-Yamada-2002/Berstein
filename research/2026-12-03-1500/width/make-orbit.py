from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
p=s.index("  v.parents.assign(N,0);")
s=s[:p]+'''  const size_t S=v.data.states;
  const char* flip_file=std::getenv("WIDTH_PARITY_FLIP");
  audit::require(flip_file,"set the independently audited WIDTH_PARITY_FLIP");
  std::ifstream fflip(flip_file);
  std::vector<size_t> flip(S);
  for(auto& j:flip){fflip>>j;audit::require(bool(fflip)&&j<S,"invalid flip entry");}
  for(size_t i=0;i<S;++i)audit::require(flip[i]!=i&&flip[flip[i]]==i,"not a parity involution");
  auto orbit=[&](size_t a)->std::array<size_t,4>{
    size_t cell=a/T,g=cell/stride,k=cell%stride,l=g/S,r=g%S,t=a%T;
    int rev=-(int(k)+v.data.first)-1-v.data.first;
    auto encode=[&](size_t i,size_t j,int bin,size_t atom){return ((i*S+j)*stride+bin)*T+atom;};
    auto out=std::array<size_t,4>{a,encode(flip[l],flip[r],k,T-1-t),N,N};
    if(rev>=0&&rev<stride){
      out[2]=encode(r,l,rev,t);
      out[3]=encode(flip[r],flip[l],rev,T-1-t);
    }
    return out;
  };
  auto canon=[&](size_t a){const auto v=orbit(a);return *std::min_element(v.begin(),v.end());};
  for(size_t a=0;a<N;++a)for(auto b:orbit(a))if(b==N||!v.alive[b]){v.alive[a]=0;break;}
  const auto orig_root=root;
  std::fill(root.begin(),root.end(),0);
  std::fill(v.elementary.begin(),v.elementary.end(),0);
  for(size_t a=0;a<N;++a){
    if(v.alive[a])v.elementary[a/T]|=uint64_t(1)<<(a%T);
    if(orig_root[a]){audit::require(v.alive[a],"root outside symmetric data");root[canon(a)]=1;}
  }
'''+s[p:]
s=s.replace('v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);hit|=root[a];','''for(auto member:orbit(a)){
        audit::require(member<N,"missing orbit element");
        v.alive[member]=0;v.elementary[member/T]&=~(uint64_t(1)<<(member%T));
      }
      hit|=root[a];''')
s=s.replace('      auto& d=job.result.per_atom[a%T];','      auto& d=job.result.per_atom[a%T];\n      for(auto& b:d)b=canon(b);')
s=s.replace('  for(auto a:reach)std::cout<<"root-survived "<<a<<\'\\n\';','  for(size_t a=0;a<N;++a)if(orig_root[a]&&v.alive[a])std::cout<<"original-root-survived "<<a<<\'\\n\';\n  for(auto a:reach)std::cout<<"root-survived "<<a<<\'\\n\';')
s=s.replace('  std::ofstream out(filename,std::ios::binary);','  for(auto a:reach)for(auto b:orbit(a))if(b<N)used[b]=1;\n  std::ofstream out(filename,std::ios::binary);')
Path(sys.argv[2]).write_text(s)
