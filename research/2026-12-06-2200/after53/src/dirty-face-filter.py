"""Build an equivalent but cheaper 'potential child changed' screen.

Do not re-map trailing geometry moves whose child geometry has no
deletion at any bin. When a move can meet a changed child, hand the
whole, original layout to the original coverage check.
"""
from pathlib import Path
import sys
p,o=map(Path,sys.argv[1:]);s=p.read_text()
def rep(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
rep("""       for(size_t p=next.fetch_add(32);p<N/T;p=next.fetch_add(32)){
         for(size_t c=p;c<std::min(p+32,N/T);c++){""","""       struct DirtyMove {int child; const audit::Transition* left; const audit::Transition* right;};
       std::vector<DirtyMove> dirty_menu;
       const bool phase=(loop>1 || resumed);
       const bool cross=std::getenv("DIRTY_CROSSCHECK")!=nullptr;
       for(size_t p=next.fetch_add(P);p<N/T;p=next.fetch_add(P)){
         const auto pg=p/P;
         dirty_menu.clear();
         if(phase && std::any_of(v.elementary.begin()+p,v.elementary.begin()+std::min(p+P,N/T),
            [](uint64_t z){return z!=0;})){
           const auto& a=v.data.sides[v.left_index(pg)].transitions;
           const auto& b=v.data.sides[v.right_index(pg)].transitions;
           for(uint16_t item:v.legal_menu[pg]){
             auto m=v.data.pairs[item]; const auto& l=a[m.left]; const auto& r=b[m.right];
             int child=v.child_index(l.state,r.state);
             if(change[child*(P+1)+P])dirty_menu.push_back({child,&l,&r});
           }
         }
         for(size_t c=p;c<std::min(p+P,N/T);c++){""")
rep("""           const auto layout=v.layout(G,k);
           if((loop>1||resumed) && std::none_of(layout.begin(),layout.end(),[&](const auto& p){
               const auto i=p.child*(P+1);
               return change[i+p.last+1]>change[i+p.first];
           }))continue;""","""           if(phase){
             const bool active=std::any_of(dirty_menu.begin(),dirty_menu.end(),[&](const DirtyMove& m){
               int lo,hi;
               if(!v.mapped_bins(k,*m.left,*m.right,lo,hi))return false;
               const auto i=m.child*(P+1);
               return change[i+hi+1]>change[i+lo];
             });
             if(cross && (c%13==0)){
               const auto control=v.layout(G,k);
               bool original=std::any_of(control.begin(),control.end(),[&](const auto& m){
                 auto i=m.child*(P+1);return change[i+m.last+1]>change[i+m.first];
               });
               audit::require(active==original,"dirty face filter mismatch");
             }
             if(!active)continue;
           }
           const auto layout=v.layout(G,k);""")
o.write_text(s)
