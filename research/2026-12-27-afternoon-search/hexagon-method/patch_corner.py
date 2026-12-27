from pathlib import Path
import sys
for path in map(Path,sys.argv[1:]):
 s=path.read_text()
 s=s.replace('if (first==last || need.empty() || !(w.lo>0 && t.lo>0)) return;', 'if (need.empty() || !(w.lo>0 && t.lo>0) || (first==last && !getenv("CLIPPED_CORNERS"))) return;')
 marker='            some=true;'
 assert s.count(marker)==1
 s=s.replace(marker,'''            // Lu--Tang Lemma 4.2: hold pre-reorder child ratio fixed,
            // move ordered shape coordinates to a corner, and clip the
            // implied parent ratio to its original closed bin.  At the
            // corner evaluate both ends of the lambda interval.
            auto corner_ratio=[&](Segment a,Segment b) -> Range {
                Range c=a.width(),v=b.width();
                check(c.lo>0&&v.lo>0,"positive corner widths");
                Wide ln,ld,hn,hd;
                if(k<0){
                    ln=Wide(cut(k*(T/F)))*c.lo;ld=v.hi;
                    hn=Wide(cut((k+1)*(T/F)))*c.hi;hd=v.lo;
                }else{
                    ln=Wide(Q)*Q*c.lo;ld=Wide(cut(-k*(T/F)))*v.hi;
                    hn=Wide(Q)*Q*c.hi;hd=Wide(cut(-(k+1)*(T/F)))*v.lo;
                }
                auto clip=[&](Wide x){return Int(min(Wide(high),max(Wide(low),x)));};
                return {clip(ln/ld),clip((hn+hd-1)/hd)};
            };
            Range up{lo,hi},dn{lo,hi};
            if(getenv("CLIPPED_CORNERS")){
                up=corner_ratio(x1,y1);dn=corner_ratio(x0,y0);
            }
            some=true;''')
 s=s.replace('Int pl,ph,lo,hi;','Int pl,ph;Range up,dn;')
 s=s.replace('knot(y1,a,true),lo,hi,true','knot(y1,a,true),up.lo,up.hi,true')
 s=s.replace('knot(y0,b,false),lo,hi,false','knot(y0,b,false),dn.lo,dn.hi,false')
 s=s.replace('flip,left,right,lo,hi','flip,left,right,up,dn')
 s=s.replace('knot(y1,n,true),z.lo,z.hi,true','knot(y1,n,true),z.up.lo,z.up.hi,true')
 s=s.replace('knot(y0,n,false),z.lo,z.hi,false','knot(y0,n,false),z.dn.lo,z.dn.hi,false')
 path.write_text(s)
