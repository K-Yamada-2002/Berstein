"""Apply after the existing make_order.py to also try alternative legal
traversals after an exact first failure; restore the original failure if
none succeeds. A complete exact accepted capture alone is returned."""
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
a='if(!ok||!p||proved_only||preferred_only||fixed!=0)return ok;'
b='''if(!p||proved_only||preferred_only||fixed!=0)return ok;
 if(!ok){
   if(!getenv("HAZEL_ORDER_FALLBACK"))return false;
   auto save_need=failure_need;auto save_used=used_rows;
   for(int t=1;t<=3;t++){
     move_order=t;alternative_tries++;
     if(prove_one(id,bands)){alternative_wins++;move_order=fixed;return true;}
   }
   failure_need=move(save_need);used_rows=move(save_used);move_order=fixed;return false;
 }'''
assert s.count(a)==1;p.write_text(s.replace(a,b))
