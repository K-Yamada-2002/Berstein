from pathlib import Path
s=Path('src/exact-subshape.cpp').read_text()
m='  auto& A=v.data.sides[i];auto& B=v.data.sides[j];'
assert s.count(m)==1
s=s.replace('argc==9','argc==10').replace('center-mode output','center-mode output extensions')
s=s.replace(m,m+r'''
  std::ifstream Ext(argv[9]);
  std::vector<std::array<int64_t,4>> mats;
  for(int k=0;k<v.data.extensions;k++){std::array<int64_t,4>x{};for(auto& u:x)Ext>>u;audit::require(bool(Ext),"bad extension matrix");mats.push_back(x);}
  const auto a0=A.transitions,b0=B.transitions;
  std::int64_t tightened=0,elig=0;
  auto tighten=[&](audit::Side& P,const std::vector<audit::Transition>& old){
    using Z=audit::Integer;using D=__int128;const Z K=audit::unit;
    for(int k=1;k<int(old.size());k++){
     auto& E=P.transitions[k];E=old[k];if(E.state<0)continue;
     const auto& child=v.data.sides[E.state];const auto Y=child.tails[child.anchor];
     const auto X=P.tails[P.anchor];auto [a,b,c,d]=mats[k];audit::Range bound{K,0};
     for(Z r:{P.shape.lower,P.shape.upper}){
      const auto AX=audit::product({r,r},X),RY=audit::product({r,r},Y);
      D dl=D(d)*K+D(b)*r+D(c)*Y.lower+D(a)*RY.lower;
      D dh=D(d)*K+D(b)*r+D(c)*Y.upper+D(a)*RY.upper;
      audit::require(dl>0&&dh>=dl,"invalid scale denominator");
      auto lo=Z(D(K+AX.lower)*K/dh),hi=Z((D(K+AX.upper)*K+dl-1)/dl);
      const auto q=audit::product({lo,hi},{lo,hi});
      bound.lower=std::min(bound.lower,q.lower);
      bound.upper=std::max(bound.upper,q.upper);
     }
     audit::Range R{std::max(E.derivative.lower,bound.lower),std::min(E.derivative.upper,bound.upper)};
     audit::require(R.lower<=R.upper,"empty scale intersection");
     elig++;tightened+=(R.lower>E.derivative.lower||R.upper<E.derivative.upper);
     E.derivative=R;
    }
  };
''')
m='    audit::prepare_differences(A);audit::prepare_differences(B);'
assert s.count(m)==1;s=s.replace(m,m+'\n    tighten(A,a0);tighten(B,b0);')
s=s.replace('<<",\\"deps\\":"<<dep.size()', '<<",\\"tightened\\":"<<tightened<<",\\"eligible\\":"<<elig<<",\\"deps\\":"<<dep.size()')
Path('src/exact-subshape-ratio.cpp').write_text(s)
