from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('    std::vector<Range> tails, differences;', '''    std::vector<Range> tails, differences, center_values, secant_slopes;
    Range shape_offset{};
''')
s=s.replace('    side.differences.resize(count*count);', '''    // Exactly H(r)=H(r0)+(r-r0)S(r), with
    // H=(x-a)(1+ra)/(1+rx), S=-(x-a)^2/((1+rx)(1+r0x)).
    // The same shape offset multiplies the signed sum of all S terms.
    const Integer r0=side.shape.lower+(side.shape.upper-side.shape.lower)/2;
    side.shape_offset={side.shape.lower-r0,side.shape.upper-r0};
    side.center_values.resize(count);
    side.secant_slopes.resize(count);
    for(int i=0;i<count;++i) {
        if(i==side.anchor)continue;
        Range x=side.tails[i],a=side.tails[side.anchor];
        auto d=sum(x,negative(a));
        auto sq=product(d,d);
        sq.lower=std::max<Integer>(sq.lower,0);
        auto f=[&](Range r,Range v){return sum({unit,unit},product(r,v));};
        auto C=product(d,quotient(f({r0,r0},a),f({r0,r0},x)));
        auto S=negative(quotient(sq,product(f(side.shape,x),f({r0,r0},x))));
        side.center_values[i]=side.parity?negative(C):C;
        side.secant_slopes[i]=side.parity?negative(S):S;
    }
    side.differences.resize(count*count);''')
s=s.replace('    require(result.lower<=result.upper,"inconsistent endpoint bounds");','''    Range cen{},drv{};
    for(int j=0;j<used;j++)if(coefficient[j]){
      Range w{coefficient[j],coefficient[j]};
      cen=sum(cen,product(w,side.center_values[id[j]]));
      drv=sum(drv,product(w,side.secant_slopes[id[j]]));
    }
    const auto extra=sum(cen,product(drv,side.shape_offset));
    result.lower=std::max(result.lower,extra.lower);
    result.upper=std::min(result.upper,extra.upper);
    require(result.lower<=result.upper,"inconsistent endpoint bounds");''')
Path(sys.argv[2]).write_text(s)
