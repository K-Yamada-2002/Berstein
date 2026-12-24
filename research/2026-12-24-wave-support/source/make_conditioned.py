"""Integrate previously proved conditional parent-ratio donor projection
as a rescue only when ordinary exact coverage fails. It can use the same
global desired/proved priority. Each conditional projection records its
own child row/ratio bin; per-target-chunk capture remains supported.
Source formula: 2026-12-23-wave-conditioned/verify.patch and capture.patch.
"""
from pathlib import Path
h=Path('chunk_verify.hpp').read_text();s=Path('chunk.cpp').read_text()
h=h.replace('int capture_chunk=0;','''int capture_chunk=0;
bool allow_conditioned=false;
long long cond_calls=0,cond_useful=0;''')
i=h.index('    // Traversal and early returns only omit possible moves.')
h=h[:i]+r'''
    // Condition parent ratio on each possible child bin. The projected
    // parent bands guaranteed under that condition need not come from
    // the same normalized child runs. Their union is intersected across
    // every possible child bin. This is the existing rigorous formula.
    void conditioned(int first,int last,const Axis& x,const Axis& y,
        Segment x0,Segment x1,Segment y0,Segment y1,Range w,Range t) {
        if(!allow_conditioned||first==last||need.empty()||!(w.lo>0&&t.lo>0))return;
        cond_calls++;
        int parity=sign^((x.length+y.length)&1);
        auto project_on=[&](Int a,Int b,Int lo,Int hi,bool upper) {
            Int r=(upper==(b>a))?hi:lo;
            Wide z=Wide(Q)*a+Wide(r)*b;
            return upper?ceil_q(z,Q+r):floor_q(z,Q+r);
        };
        Pieces common{{0,Int(D)*Q}};
        struct Proj { int id,a,b;bool flip;Int pl,ph,lo,hi; };
        vector<Proj> projection;
        bool some=false;
        for(int k=first;k<=last;k++){
            Wide ln,ld,hn,hd;
            if(k<0){
                ln=Wide(cut(k*(T/F)))*w.lo;ld=t.hi;
                hn=Wide(cut((k+1)*(T/F)))*w.hi;hd=t.lo;
            }else{
                ln=Wide(Q)*Q*w.lo;ld=Wide(cut(-k*(T/F)))*t.hi;
                hn=Wide(Q)*Q*w.hi;hd=Wide(cut(-(k+1)*(T/F)))*t.lo;
            }
            Wide rawlo=ln/ld,rawhi=(hn+hd-1)/hd;
            if(rawlo>high||rawhi<low)continue;
            Int lo=Int(max(Wide(low),rawlo)),hi=Int(min(Wide(high),rawhi));
            check(lo<=hi,"conditioned parent ratio");
            some=true;
            int ab=k<0?x.state*N+y.state:y.state*N+x.state;
            int id=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
            bool flip=bool((x.length%2)^(parity&&k>=0));
            Pieces bins;
            for(auto [a,b]:(donor_phase==1?certified[id]:table[id])){
                if(flip){int tmp=a;a=D-b;b=D-tmp;}
                Int left=project_on(knot(x1,a,true),knot(y1,a,true),lo,hi,true);
                Int right=project_on(knot(x0,b,false),knot(y0,b,false),lo,hi,false);
                if(left<right){bins.push_back({left,right});if(capture)projection.push_back({id,a,b,flip,left,right,lo,hi});}
            }
            sort(bins.begin(),bins.end(),[](Range a,Range b){return a.lo<b.lo;});
            Pieces joined;
            for(auto v:bins){if(!joined.empty()&&v.lo<=joined.back().hi)joined.back().hi=max(joined.back().hi,v.hi);else joined.push_back(v);}
            Pieces next;size_t p=0,q=0;
            while(p<common.size()&&q<joined.size()){
                Int l=max(common[p].lo,joined[q].lo),h=min(common[p].hi,joined[q].hi);
                if(l<h)next.push_back({l,h});
                if(common[p].hi<=joined[q].hi)p++;else q++;
            }
            common.swap(next);if(common.empty())return;
        }
        if(!some)return;
        for(auto p:common){
            bool useful=any_of(need.begin(),need.end(),[&](Range q){return q.hi>p.lo&&q.lo<p.hi;});
            if(useful){
                cond_useful++;
                if(capture)for(auto z:projection){
                    Int lo=max(p.lo,z.pl),hi=min(p.hi,z.ph);
                    if(lo>=hi)continue;
                    auto record=[&](Int pmin,Int pmax,int group){
                        auto Plo=[&](int n){return project_on(knot(x1,n,true),knot(y1,n,true),z.lo,z.hi,true);};
                        auto Phi=[&](int n){return project_on(knot(x0,n,false),knot(y0,n,false),z.lo,z.hi,false);};
                        int al=z.a,ah=z.b,bl=z.a,bh=z.b;
                        while(al+1<ah){int m=(al+ah)/2;if(Plo(m)<=pmin)al=m;else ah=m;}
                        while(bl+1<bh){int m=(bl+bh)/2;if(Phi(m)>=pmax)bh=m;else bl=m;}
                        check(z.a<=al&&al<bh&&bh<=z.b&&Plo(al)<=pmin&&pmax<=Phi(bh),"conditioned narrowing");
                        used_rows.push_back({z.id,z.flip?D-bh:al,z.flip?D-al:bh,group});
                    };
                    if(!capture_chunk){
                        Int a=hi,b=lo;
                        for(auto q:need)if(q.lo<hi&&lo<q.hi){a=min(a,max(lo,q.lo));b=max(b,min(hi,q.hi));}
                        if(a<b)record(a,b,-1);
                    }else{
                        int group=-1;Int mn=hi,mx=lo,unit=Int(capture_chunk)*Q;
                        for(auto q:need)if(q.lo<hi&&lo<q.hi){
                            Int l=max(lo,q.lo),h=min(hi,q.hi);
                            int first=l/unit,last=(h-1)/unit;
                            for(int g=first;g<=last;g++){
                                if(g!=group){if(group>=0)record(mn,mx,group);group=g;mn=hi;mx=lo;}
                                Int a=max(l,Int(g)*unit),b=min(h,Int(g+1)*unit);
                                check(a<b,"conditioned chunk overlap");mn=min(mn,a);mx=max(mx,b);
                            }
                        }
                        if(group>=0)record(mn,mx,group);
                    }
                }
            }
            erase_part(need,p.lo,p.hi);
        }
    }

'''+h[i:]
a='            donate(first,last,x,y,x0,x1,z0,z1);'
assert h.count(a)==1
h=h.replace(a,a+'\n            conditioned(first,last,x,y,x0,x1,z0,z1,w,t);')
a='''            if (-W*F<=start && start<=end && end<W*F && end-start<256)
                donate(start,end,a,b,l0,l1,v0,v1);'''
assert h.count(a)==1
h=h.replace(a,'''            if (-W*F<=start && start<=end && end<W*F && end-start<256){
                donate(start,end,a,b,l0,l1,v0,v1);
                conditioned(start,end,a,b,l0,l1,v0,v1,w,t);
            }''')
s=s.replace('#include "chunk_verify.hpp"','#include "condition_verify.hpp"')
start=s.index('bool prove(int id,const Row& bands){')
end=s.index('\nvoid refresh_proven',start)
s=s[:start]+r'''
bool rescue_conditioned=false;
long long rescued=0,rescue_attempts=0;
bool prove(int id,const Row& bands){
 auto run=[&](bool cond){
  allow_conditioned=cond;prefer_certified=false;prefer_proven=false;donor_phase=0;
  used_rows.clear();failed_leaf.clear();checks++;
  int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
  for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
  return q.proof(0);
 };
 if(run(false))return true;
 if(!rescue_conditioned)return false;
 rescue_attempts++;
 if(run(true)){rescued++;return true;}
 return false;
}
'''+s[end:]
a=' if(const char*p=getenv("BERSTEIN_CHUNK"))capture_chunk=stoi(p);'
assert s.count(a)==1
s=s.replace(a,a+'\n rescue_conditioned=getenv("BERSTEIN_CONDITIONED")!=nullptr;')
a='  if(pops%4096==0&&global_priority)cout<<"reuse "'
assert s.count(a)==1
s=s.replace(a,'  if(pops%4096==0&&rescue_conditioned)cout<<"conditioned "<<rescue_attempts<<" "<<rescued<<" "<<cond_calls<<" "<<cond_useful<<endl;\n'+a)
Path('condition_verify.hpp').write_text(h);Path('condition.cpp').write_text(s)
