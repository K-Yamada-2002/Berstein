    // Prove the entire target on each pair of subcylinders, after
    // subtracting a parameter-dependent reference on both axes.
    bool pinpoint(Old x,Old y,Matrix f,int i,Matrix g,int j,int limit){
        if(nodes>=limit)return false;
        check(x.back==0&&y.back==0&&Z==Q&&shrink==1,"starting axes");
        if(marked){swap(f,g);swap(i,j);}
        ++centercount;
        Z=Q<<wide;
        auto pair=[&](Old& a,Matrix u,int v){
            Range q=image_H(u,{sides[v].m.lo,sides[v].M.hi});
            a.pivot=(q.lo+q.hi)/2;
            auto l=anchor(a,q.lo);
            include(l,anchor(a,q.hi));
            return l;
        };
        auto m=pair(x,f,i),n=pair(y,g,j);
        Int lo=project(Wide(D)*m.lo,Wide(D)*n.lo,false);
        Int hi=project(Wide(D)*m.hi,Wide(D)*n.hi,true);
        bool ok=false;
        if(lo<hi&&lo>=-3*D*Z&&hi<=3*D*Z){
            Pieces need{{lo,hi}};
            reach=limit;
            explore(x,y,Arm(x,x.v,0,one),Arm(y,y.v,0,one),need);
            ok=need.empty();
        }
        Z=Q;
        savedall+=ok;
        return ok;
    }
    void focus(const Old&x,const Old&y,Pieces&left,int fine,int level){
        if(!alert||alert->bit==1)return;
        check(alert->rule>=0&&rules.at(alert->rule).alternatives.empty(),"simple alarm");
        auto &xs=marked?y:x,&ys=marked?x:y;
        auto &u=marked?*py:*px,&v=marked?*px:*py;
        const auto& rule=rules.at(alert->rule);
        int skip=u.length()-alert->count-int(rule.activated);
        check(skip>=0,"underflow");
        int active=G.at(xs.v).i;
        for(int l=0;l<skip;l++)active=sides.at(active).next.at(word[u.src][u.u].at(l)-'1');
        check(active>=0,"actual source");
        Pieces keep;
        int count=0;
        int limit=min(cap,nodes+extend_cap),stop=left_limit;
        for(const auto& [source,tail]:after.at(alert->rule)){
            if(source!=active)continue;
            int i=u.x().state;
            Matrix fixed=u.x().f;
            string target=alert->rest+tail;
            check(u.length()+target.size()<=22,"focus length");
            bool legal=true;
            for(char c:target){
                i=sides[i].next.at(c-'1');
                if(i<0){legal=false;break;}
                fixed=append(fixed,c-'0');
            }
            if(!legal)continue;
            Range raw=interval(xs,fixed,i);
            auto endpoint=[&](Int a,Int b,bool hi){
                if(marked)swap(a,b);
                return project(Wide(D)*a,Wide(D)*b,hi);
            };

            auto go=[&](auto&& self,int j,Matrix m,int n)->void{
                auto q=interval(ys,m,j);
                Int l=endpoint(raw.lo,q.lo,false),h=endpoint(raw.hi,q.hi,true);
                ++count;
                for(auto r:left){
                    if(h<=r.lo)return;
                    if(l>=r.hi)continue;
                    if(n>=extend_start&&stop>0&&level%step_period==0&&nodes<limit){
                        --stop;
                        if(pinpoint(x,y,fixed,i,m,j,limit))return;
                    }
                    if(n>=fine||count>=240||h-l<16000||
                        (h-l>0 && endpoint(raw.hi,q.lo,true)-l>=9*(h-l)/10)){
                        keep.push_back({l,h});return;
                    }
                    for(int d=1;d<=3;d++){
                        int k=sides[j].next[d-1];if(k<0)continue;
                        self(self,k,append(m,d),n+1);
                    }
                    return;
                }
            };
            go(go,v.x().state,v.x().f,v.length());
        }
        sort(keep.begin(),keep.end(),[](auto a,auto b){return a.lo<b.lo;});
        Pieces part;
        for(auto r:keep) for(auto z:left){
            auto h=meet(r,z);
            if(h.lo>=h.hi)continue;
            if(part.empty()||part.back().hi<h.lo)part.push_back(h);
            else include(part.back(),h);
        }
        left.swap(part);
    }
