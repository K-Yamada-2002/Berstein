// A tile keeps the side state, tail endpoints and legal moves.
// Only the parent shape and the derivative bounds are localized.
struct Bottom { int c,d; };
vector<Bottom> read_words(const Chart& chart, const char *filename) {
    ifstream input(filename);
    vector<Bottom> out;
    for(int i=0; i<chart.data.extensions; ++i) {
        string w;
        require(bool(getline(input,w)) && w.size()<=10,"extension");
        int c=0,d=1;
        for(char v : w){
            require('1'<=v && v<='3',"digit");
            int next=c+(v-'0')*d;
            c=d;
            d=next;
        }
        out.push_back({c,d});
    }
    require(input.peek()==EOF,"extra extension");
    return out;
}

Range hull(Range a, Range b) {
    return {min(a.lower,b.lower),max(a.upper,b.upper)};
}

Side tile(const Chart& chart,const vector<Bottom>& words,int id,int i,int parts) {
    const Side &s=chart.data.sides[id];
    auto cut=[&](int j) {
        return s.shape.lower+(s.shape.upper-s.shape.lower)*j/parts;
    };
    Side r;
    r.anchor=s.anchor;
    r.parity=s.parity;
    r.shape={cut(i),cut(i+1)};
    r.tails=s.tails;
    r.transitions=s.transitions;
    // Each quotient is monotone in the shape for fixed tails.
    for (int k=0; k<int(s.tails.size()); k++) {
        auto at=[&](Integer x){
            Range one{unit,unit},v{x,x};
            return quotient(sum(one,product(v,s.tails[s.anchor])),
                            sum(one,product(v,s.tails[k])));
        };
        Range q=k==s.anchor ? Range{unit,unit} : hull(at(cut(i)),at(cut(i+1)));
        r.factors.push_back(q);
    }
    for (int k=0; k<int(r.transitions.size()); k++) {
        auto& t=r.transitions[k];
        if (t.state<0 || t.constant) continue;
        const auto& child=chart.data.sides[t.state];
        auto [c,d]=words.at(k);
        Range a=child.tails[child.anchor];
        Wide den=Wide(d)*unit;
        Range inv{floor_quotient(Wide(unit)*unit,den+Wide(c)*a.upper),
                  ceil_quotient(Wide(unit)*unit,den+Wide(c)*a.lower)};
        Range ratio=product(inv,r.factors.at(t.endpoint[0]));
        Range sq=product(ratio,ratio);
        t.derivative.lower=max(t.derivative.lower,sq.lower);
        t.derivative.upper=min(t.derivative.upper,sq.upper);
        require(0<t.derivative.lower && t.derivative.lower<=t.derivative.upper,"empty derivative");
    }
    return r;
}
