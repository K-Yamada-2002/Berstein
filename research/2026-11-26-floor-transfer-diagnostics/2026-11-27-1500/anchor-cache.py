"""Discovery-only acceleration; fixed-mask independent check still required."""
from pathlib import Path
s=Path('cache-search.cpp').read_text()
a=s.index(' vector<pair<int,int>> band_indices;')
s=s[:a]+''' const int K=knots.size();
 const bool equal_knots=all_of(knots.begin(),knots.end(),[&](Z p){return knots[&p-&knots[0]]==p;});
 const bool uniform=[&](){ for(int j=0;j<K;++j)if(knots[j]!=W(D)*j/(K-1))return false;return D%(K-1)==0; }();
 auto knot_id=[&](Z t)->int {
   if(uniform)return t/(D/(K-1));
   auto j=t_to_i.find(t);assert(j!=t_to_i.end());return j->second;
 };
 auto absolute_id=[&](int s,int e,int t){return (size_t(s)*E+e)*K+t;};
 auto anchor_id=[&](int s,int e,int t,int h){return absolute_id(s,e,t)*K+h;};
 vector<I> abs_delta(size_t(S)*E*K);
 vector<I> anchor_delta(size_t(S)*E*K*K);
 for(int s=0;s<S;s++)for(int e=0;e<E;e++)if(ext[s][e].child>=0)
 for(int t=0;t<K;++t) {
   for(int h=0;h<K;++h)anchor_delta[anchor_id(s,e,t,h)]={
     diff_lo(sides[s],ext[s][e],knots[t],ext[s][0],knots[h]),
     -diff_lo(sides[s],ext[s][0],knots[h],ext[s][e],knots[t])
   };
   abs_delta[absolute_id(s,e,t)]=anchor_delta[anchor_id(s,e,t,0)];
 }
'''+s[a:]
s=s.replace(' const bool equal_knots=all_of(knots.begin(),knots.end(),[&](Z p){return knots[&p-&knots[0]]==p;});\n','')
a=s.index('   auto ge=[&](End x,End y){')
b=s.index('   sort(vertices.begin()',a)
s=s[:a]+'''   auto ge=[&](End x,End y){
    auto sig=[&](Z aa,Z bb){return W(aa)*D+W(bb)*(bb>=0?scale.l:scale.h)>=0;};
    const int ix=knot_id(x.t),iy=knot_id(y.t);
    if(x.u==0&&x.w==0)return sig(-anchor_delta[anchor_id(a,y.u,iy,ix)].h,-anchor_delta[anchor_id(b,y.w,iy,ix)].h);
    if(y.u==0&&y.w==0)return sig(anchor_delta[anchor_id(a,x.u,ix,iy)].l,anchor_delta[anchor_id(b,x.w,ix,iy)].l);
    const auto aa=abs_delta[absolute_id(a,x.u,ix)].l-abs_delta[absolute_id(a,y.u,iy)].h;
    const auto bb=abs_delta[absolute_id(b,x.w,ix)].l-abs_delta[absolute_id(b,y.w,iy)].h;
    if(sig(aa,bb))return true;
    return sig(diff_lo(sides[a],ext[a][x.u],x.t,ext[a][y.u],y.t),diff_lo(sides[b],ext[b][x.w],x.t,ext[b][y.w],y.t));
   };
   const long double mid_ratio=(scale.l+scale.h)/(2.L*D);
   for(const auto&rect:rectangles){
    auto bits=child_band_bits(span,rect);
    while(bits){
     const auto j=__builtin_ctzll(bits);
     auto k1=j+1;while(k1<J&&((bits>>k1)&1))++k1;
     bits=k1<64?bits&(~uint64_t(0)<<k1):0;
     const auto raw=[&](int t){return point_cache[absolute_id(a,rect.u,t)]+mid_ratio*point_cache[absolute_id(b,rect.w,t)];};
     vertices.push_back({rect.u,rect.w,knots[j],knots[k1],raw(j),raw(k1),0,0,rect.child,k+rect.lo,k+rect.hi});
    }
   }
'''+s[b:]
Path('cached-anchors.cpp').write_text(s)
