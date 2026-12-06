from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('std::vector<Range> tails, ratios;', 'std::vector<Range> tails, ratios, ratios_hi;\n    Range span{};')
s=s.replace('Range z=product(sum(tails[x],negative(tails[y])),product(ratios[x],ratios[y]));', '''Range a=product(ratios[x],ratios_hi[y]), b=product(ratios[y],ratios_hi[x]);
        Range z=product(quotient(sum(tails[x],negative(tails[y])),span),
                        {std::max(a.lower,b.lower),std::min(a.upper,b.upper)});''')
s=s.replace('    std::vector<Range> ratios;\n    for(int i=', '''    int low=side.transitions[0].endpoint[side.parity?1:0];
    int high=side.transitions[0].endpoint[side.parity?0:1];
    side.span=sum(side.tails[high],negative(side.tails[low]));
    require(side.span.lower>0,"width normalization needs positive span");
    auto make=[&](int extremum) {
    std::vector<Range> ratios;
    for(int i=''',1)
s=s.replace('if(i==side.anchor) { ratios.push_back', 'if(i==extremum) { ratios.push_back',1)
s=s.replace('product({r,r},side.tails[side.anchor])','product({r,r},side.tails[extremum])',1)
s=s.replace('    side.ratios=std::move(ratios);', '''    return ratios;
    };
    side.ratios=make(low);
    side.ratios_hi=make(high);''',1)
a=s.index('            const auto& s=data.sides[i];');b=s.index('            for(int j=0;j<data.extensions',a)
s=s[:a]+'''            const auto& s=data.sides[i];
            auto z=[&](int id){
               auto p=s.delta(id,s.anchor);
               return mid(p);
            };
            auto bound=[&](int id){return s.delta(id,s.anchor);};
'''+s[b:]
Path(sys.argv[2]).write_text(s)
