from pathlib import Path
p=Path('union-search.cpp')
s=p.read_text().replace(' while(true){',' auto prev=span;\n while(true){',1)
q=s.index('   int g=cell/B,a=g/S,b=g%S,k=cell%B;vector<Vertex> vertices;')
s=s[:q]+'''   auto child_band_bits=[&](const auto& table,const Rect& rect){
     int lev=lg[rect.hi-rect.lo+1];
     return table[lev][rect.child*B+rect.lo]&table[lev][rect.child*B+rect.hi-(1<<lev)+1];
   };
   if(round>0&&!verification_only){
     bool differs=false;
     for(auto& rect:rects[cell])if(child_band_bits(span,rect)!=child_band_bits(prev,rect)){
       differs=true;break;
     }
     if(!differs)return;
   }
'''+s[q:]
s=s.replace('    int lev=lg[rect.hi-rect.lo+1];\n    auto bits=span[lev][rect.child*B+rect.lo]&span[lev][rect.child*B+rect.hi-(1<<lev)+1];','    auto bits=child_band_bits(span,rect);')
s=s.replace('  alive.swap(next);int total=', '  prev.swap(span);alive.swap(next);int total=')
Path('incremental-search.cpp').write_text(s)
