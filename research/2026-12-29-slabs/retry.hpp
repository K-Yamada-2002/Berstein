    // Solve the very same continuous input with a different order of
    // trying earlier cuts. No changes to the table, tags, ranks or graph.
    if(last&&!ok&&retry_boxes){
        auto knobs=tie(cap,maxpairs,submax,depthlim,centerDepth,turns,back,firstsplit,
                       early,lastchance,delay,trimmax,soon,priority,stride,second,
                       dir,reverse_pick,alt,wide,splitfirst,history_cut);
        auto prior=std::apply([](auto... v){return make_tuple(v...);},knobs);
        knobs=make_tuple(1980000,12000,20,26,18,1,14,0,680000,155000,0,18000,
                         1,4,0,0,0,0,0,11,1,11);
        ++attempts;
        ++redone;
        Task next;
        next.px=&x;next.py=&y;next.alert=&alert;next.marked=side;next.tag=n;
        ok=next.cover(q.i,q.j,q.sign,a,b,{q.low,q.high},q.need);
        spent+=next.nodes;
        knobs=prior;
        retried_ok+=ok;
    }
