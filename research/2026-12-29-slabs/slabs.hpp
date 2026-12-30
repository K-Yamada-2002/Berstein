        // For each possible donor ratio interval, bound its preimage
        // in parent ratio. Positive cuts use the exact reciprocal.
        auto capcut=[&](int k,Int u,Int v,bool upper){
            Int c=cut(-abs(k)*T);
            Wide n=k>0?Wide(Q)*Q*u:Wide(c)*u;
            Wide d=k>0?Wide(c)*v:v;
            Wide bound=(n+(upper?d-1:0))/d;
            return Int(min(Wide(ratio.hi),max(Wide(ratio.lo),bound)));
        };
        check(F==1,"base bins");
        auto sweep=[&](auto&& self,int k,Int lo,Int hi)->void{
            if(k>h){
                erase_part(left,lo,hi);
                ++all.donations;
                return;
            }
            Range parent=ratio;
            if(l<h){
                parent.lo=capcut(k,a.lo,b.hi,false);
                parent.hi=capcut(k+1,a.hi,b.lo,true);
                check(parent.lo<=parent.hi,"preimage");
            }
            int id=(2*(k<0?i*N+j:j*N+i)+sg)*W+(k<0?W+k:W-1-k);
            bool rev=k<0?x.flip:y.flip;
            for(auto [p,q]:bands(id,cost)){
                int u=rev?D-q:p,v=rev?D-p:q;
                Int low=max(lo,project_at(knot(x,u,true),knot(y,u,true),true,parent));
                Int high=min(hi,project_at(knot(x,v,false),knot(y,v,false),false,parent));
                if(low>=high)continue;
                self(self,k+1,low,high);
                if(left.empty())return;
            }
        };
        Int bound=4*D*max(Q,Z);
        sweep(sweep,l,-bound,bound);
