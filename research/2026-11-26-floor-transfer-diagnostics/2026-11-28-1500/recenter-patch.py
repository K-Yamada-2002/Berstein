"""Limit only the newly added pair class to edges moving the entire image toward bin 0."""
from pathlib import Path
s=Path('cached-sweep.cpp').read_text()
s=s.replace(' struct Relative{int u,w,child,lo,hi;};',' struct Relative{int u,w,child,lo,hi;bool extra=false;};')
s=s.replace(' for(int a=0;a<S;a++)for(int b=0;b<S;b++){\n  auto&row=offsets[a*S+b];\n  for(auto pair:pairs){',''' int base_pairs=pairs.size();
 if(const char* v=getenv("V1_RECENTER_BASE"))base_pairs=stoi(v);
 for(int a=0;a<S;a++)for(int b=0;b<S;b++){
  auto&row=offsets[a*S+b];
  for(size_t p=0;p<pairs.size();++p){
   auto pair=pairs[p];bool extra=p>=size_t(base_pairs);''')
s=s.replace('row.push_back({u,w,g,0,0})','row.push_back({u,w,g,0,0,extra})').replace('row.push_back({u,w,g,lo,hi})','row.push_back({u,w,g,lo,hi,extra})')
s=s.replace('   for(const auto&rect:rectangles){\n    auto bits=child_band_bits(span,rect);','''   for(const auto&rect:rectangles){
    if(rect.extra){
      const int center=B/2;
      const int old_distance=abs(k-center);
      const int residual=max(abs(k+rect.lo-center),abs(k+rect.hi-center));
      if(residual+3>old_distance)continue;
    }
    auto bits=child_band_bits(span,rect);''')
assert 'base_pairs=stoi' in s and 'if(rect.extra)' in s
Path('cached-recenter.cpp').write_text(s)
