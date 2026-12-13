// Requires the V1 geometry audit, including extension IDs 1,2,3 for
// single digits. Fractions are dyadic, scaled by unit = 2^48.
// Each side uses its own coordinates. A child takes its knots with it.
inline Integer fraction(const Side& s,int j) {
    return (16*j+(s.parity?1:-1)*min(j,64-j))*(unit/1024);
}
// Upper bounds for a one-sided gap in units of the derivative at the anchor.
vector<int> initial_levels(const Input& chart){
    int n=chart.states,width=chart.last;
    auto weight=[&](int i){return 2+chart.sides[i].parity;};
    vector<int> terminal;
    vector<Integer> gap(n),widthLo(n);
    for(int i=0;i<n;i++){
        const auto& s=chart.sides[i];
        int hi=s.transitions[0].endpoint[1];
        widthLo[i]=s.delta(hi,s.anchor).lower;
        gap[i]=s.delta(hi,s.anchor).upper;
        require(widthLo[i]>0 && gap[i]<=unit,"width");
    }
    // A gap lies between two children or is internal to one child.
    for(int pass=0;pass<6;pass++){
        auto prev=gap;
        for(int i=0;i<n;i++) {
            const auto& s=chart.sides[i];
            int last=s.anchor;
            Integer g=0;
            for(int d=1;d<=3;d++){
                const auto& u=s.transitions[s.parity?d:4-d];
                if(u.state<0) continue;
                g=max(g,s.delta(u.endpoint[0],last).upper);
                g=max(g,ceil_quotient(Wide(prev[u.state])*u.derivative.upper,unit));
                last=u.endpoint[1];
            }
            require(last==s.transitions[0].endpoint[1],"digit order");
            gap[i]=g;
        }
    }
    // Gap(A+B) <= max(gap(A)-diam(B),gap(B)), also with A,B reversed.
    // Here both sides are measured in units of the left derivative.
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<width;k++){
        auto a=chart.grid[k].lower,b=chart.grid[k+1].upper;
        Integer v=ceil_quotient(Wide(b)*gap[j],unit);
        Integer h=min(max(gap[i]-floor_quotient(Wide(a)*widthLo[j],unit),v),
                      max(v-widthLo[i],gap[i]));
        require(h>0,"bad gap bound");
        Wide z=Wide(h)*h, limit=4*Wide(a)*unit*weight(i)*weight(j);
        require(z<=limit,"base missing");
        int t=0;
        while(2*z<=limit){z*=2;t++;}
        terminal.push_back(t);
    }
    return terminal;
}
