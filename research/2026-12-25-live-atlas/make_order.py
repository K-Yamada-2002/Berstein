"""Discovery-only choice among exact legal-move traversal orders.
Retain successful capture with lexicographically least unproved/undemanded
donor volume. Proof success always uses original exact inequalities.
"""
from pathlib import Path
import sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
s=(src/'partial_reroute_verify.cpp').read_text()
s=s.replace('int donor_mode=0;','int donor_mode=0;\nint move_order=0;')
a=s.index('        if ((u||v) && -W*F<=first')
b=s.index('        auto restricted',a)
old=s[a:b]
s=s[:a]+'''        auto ordinary=[&](){
            if ((u||v) && -W*F<=first && first<=last && last<W*F && last-first<256) {
                donate(first,last,x,y,x0,x1,z0,z1);
                donate_conditioned(first,last,x,y,x0,x1,z0,z1,w,t);
            }
        };
        if(move_order<2){ordinary();if(!relevant())return;}
'''+s[b:]
a=s.index('        if (x.partial>=0) restricted')
b=s.index('    bool proof(int level)',a)
s=s[:a]+'''        auto menus=[&](){
            auto one=[&](int a,int b){restricted(a<0?x:tree[i][a],b<0?y:tree[j][b]);};
            if(move_order==1 ||move_order==2){
                if(x.second>=0&&y.second>=0)one(x.second,y.second);
                if(x.partial>=0&&y.second>=0)one(x.partial,y.second);
                if(x.second>=0&&y.partial>=0)one(x.second,y.partial);
                if(y.second>=0)one(-1,y.second);
                if(x.second>=0)one(x.second,-1);
                if(x.partial>=0&&y.partial>=0)one(x.partial,y.partial);
                if(y.partial>=0)one(-1,y.partial);
                if(x.partial>=0)one(x.partial,-1);
            }else{
                if(x.partial>=0)one(x.partial,-1);
                if(y.partial>=0)one(-1,y.partial);
                if(x.partial>=0&&y.partial>=0)one(x.partial,y.partial);
                if(x.second>=0)one(x.second,-1);
                if(y.second>=0)one(-1,y.second);
                if(x.second>=0&&y.partial>=0)one(x.second,y.partial);
                if(x.partial>=0&&y.second>=0)one(x.partial,y.second);
                if(x.second>=0&&y.second>=0)one(x.second,y.second);
            }
        };
        if(move_order!=3){menus();if(!relevant())return;}
        if(move_order==2){ordinary();if(!relevant())return;}
        auto extend_x=[&](){
            if (last<W*F && (!v || Wide(Q)*x0.width().hi <
                        Wide(low)*tree[j][y.prev].segments[box.y.a].width().hi)) {
                if(move_order==1||move_order==3)for(int a=x.end;a-->x.first;)visit(a,v);
                else for(int a=x.first;a<x.end;a++)visit(a,v);
            }
        };
        auto extend_y=[&](){
            if (first>=-W*F && (!u || Wide(low)*y0.width().hi <=
                           Wide(Q)*tree[i][x.prev].segments[box.x.a].width().hi)) {
                if(move_order==1||move_order==3)for(int b=y.end;b-->y.first;)visit(u,b);
                else for(int b=y.first;b<y.end;b++)visit(u,b);
            }
        };
        if(x.length+y.length<depth){
            if(move_order==1||move_order==3){extend_y();extend_x();}
            else {extend_x();extend_y();}
        }
        if(move_order==3){if(!relevant())return;menus();if(!relevant())return;ordinary();}
    }

'''+s[b:]
(out/'partial_reroute_verify.cpp').write_text(s)
s=(src/'sparse-focus.cpp').read_text()
s=s.replace('bool prove_raw(int id,const Row& bands){','bool prove_one(int id,const Row& bands){',1)
k=s.index('\nvector<unsigned char> preference_failed;')
s=s[:k]+'''
long long alternative_tries=0,alternative_wins=0,alternative_saved_missing=0,alternative_saved_volume=0;
using Score=array<long long,4>;
pair<Score,vector<Capture>> score_capture(vector<Capture> v){
 sort(v.begin(),v.end(),[](Capture a,Capture b){return a.row!=b.row?a.row<b.row:a.lo!=b.lo?a.lo<b.lo:a.hi<b.hi;});
 vector<Capture> out;
 for(auto z:v){if(!out.empty()&&out.back().row==z.row&&z.lo<=out.back().hi)out.back().hi=max(out.back().hi,z.hi);else out.push_back(z);}
 Score score{0,0,0,(long long)out.size()};
 for(auto z:out){score[0]+=row_missing(proven[z.row],z.lo,z.hi);score[1]+=row_missing(wanted[z.row],z.lo,z.hi);score[2]+=z.hi-z.lo;}
 return {score,move(out)};
}
bool prove_raw(int id,const Row& bands){
 int fixed=0;if(const char* p=getenv("HAZEL_FIXED_ORDER"))fixed=stoi(p);
 check(0<=fixed&&fixed<=3,"fixed move order");move_order=fixed;
 bool ok=prove_one(id,bands);
 const char* p=getenv("HAZEL_MIN_CAPTURE");
 // No acceptance by candidate score: try the alternate only after an
 // original exact success and keep a complete captured proof.
 if(!ok||!p||proved_only||preferred_only||fixed!=0)return ok;
 auto [best,dep]=score_capture(used_rows);long long threshold=stoll(p);
 if(best[0]<threshold){used_rows=move(dep);return true;}
 // Reverse traversal first; optional menus-first second order.
 auto old=best;int rounds=getenv("HAZEL_MIN_CAPTURE_TWO")?2:1;
 for(int t=0;t<rounds;t++){
  move_order=1+t;alternative_tries++;
  if(prove_one(id,bands)){auto [score,v]=score_capture(used_rows);if(score<best){best=score;dep=move(v);}}
 }
 if(best<old){alternative_wins++;alternative_saved_missing+=old[0]-best[0];alternative_saved_volume+=old[2]-best[2];}
 used_rows=move(dep);failure_need.clear();move_order=fixed;return true;
}
'''+s[k:]
# Report exact cumulative search diagnostic in progress and final lines.
s=s.replace('<<" elapsed "<<elapsed()', '<<" alt "<<alternative_wins<<"/"<<alternative_tries<<" saved_missing "<<alternative_saved_missing<<" saved_volume "<<alternative_saved_volume<<" elapsed "<<elapsed()')
(out/'sparse-focus.cpp').write_text(s);(out/'run-mask.hpp').write_bytes((src/'run-mask.hpp').read_bytes())
