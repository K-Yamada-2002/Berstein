from pathlib import Path
s=Path("cache-search.cpp").read_text()
p=s.index(' vector<pair<int,int>> band_indices;')
s=s[:p]+''' vector<I> exact_points(size_t(S)*E*knots.size());
 for(int ss=0;ss<S;++ss){
   const auto& side=sides[ss];
   auto A=side.tails[side.anchor];
   auto val=[&](int j){
     if(j==side.anchor)return I{0,0};
     auto X=side.tails[j], n=mul(side.r,A), d=mul(side.r,X);
     auto z=mul({X.l-A.h,X.h-A.l},divi({D+n.l,D+n.h},{D+d.l,D+d.h}));
     return side.parity?I{-z.h,-z.l}:z;
   };
   for(int e=0;e<E;++e)if(ext[ss][e].child>=0){
     I l=val(ext[ss][e].x[0]),h=val(ext[ss][e].x[1]);
     for(int j=0;j<(int)knots.size();++j)
       exact_points[(size_t(ss)*E+e)*knots.size()+j]=mix(l,h,knots[j]);
   }
 }
'''+s[p:]
p=s.index('    Z aa=diff_lo(')
s=s[:p]+'''    auto pv=[&](int s,int e,Z t){
       auto j=t_to_i.find(t);assert(j!=t_to_i.end());
       return exact_points[(size_t(s)*E+e)*knots.size()+j->second];
    };
    I al=pv(a,x.u,x.t), ar=pv(a,y.u,y.t), bl=pv(b,x.w,x.t), br=pv(b,y.w,y.t);
    Z low=bl.l-br.h,high=bl.h-br.l;
    if(W(al.l-ar.h)*D+W(low)*(low>=0?scale.l:scale.h)>=0)return true;
    if(W(al.h-ar.l)*D+W(high)*(high>=0?scale.h:scale.l)<0)return false;
'''+s[p:]
Path('faster-cache.cpp').write_text(s)
