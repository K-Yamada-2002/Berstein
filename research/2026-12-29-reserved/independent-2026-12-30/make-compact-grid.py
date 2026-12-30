"""Lossless memoized axis-grid representation: retain exact endpoints at eighths, reconstruct other nodes on demand."""
from pathlib import Path
s=Path('shard-resume-bounded.cpp').read_text()
a='struct Axis {\n';b='''struct GridSegments {
    int origin=-1,mesh=0;
    Range l{},r{};
    bool at_min=false,at_max=false;
    array<Segment,9> small{};
    Segment eval(int j) const {
        check(mesh==S && 0<=j && j<=mesh && origin>=0,"grid index");
        const auto& s=sides[origin];
        Int p=shape(s,j);
        return {at_min ? Range{0,0} : fraction(s,p,l),
                at_max ? Range{Q,Q} : fraction(s,p,r)};
    }
    Segment operator[](int j) const {
        check(mesh==S && 0<=j && j<=mesh && mesh%8==0,"grid index");
        const int step=mesh/8;
        return j%step==0 ? small[j/step] : eval(j);
    }
    void init(int i,Range left,Range right,bool lo,bool hi) {
        origin=i;mesh=S;l=left;r=right;at_min=lo;at_max=hi;
        check(mesh>=8 && mesh%8==0,"grid mesh");
        for(int j=0;j<=mesh;j+=mesh/8)small[j/(mesh/8)]=eval(j);
        // Preserve the original complete node validation, then independently
        // compare each reconstructed coordinate against its direct value.
        const auto& s=sides[i];
        for(int j=0;j<=mesh;j++) {
            Int p=shape(s,j);
            Segment z{lo ? Range{0,0} : fraction(s,p,left),
                      hi ? Range{Q,Q} : fraction(s,p,right)};
            check(0<=z.left.lo && z.left.lo<=z.left.hi &&
                  z.left.hi<z.right.lo && z.right.lo<=z.right.hi &&
                  z.right.hi<=Q,"axis too small");
            Segment y=(*this)[j];
            check(y.left.lo==z.left.lo&&y.left.hi==z.left.hi&&
                  y.right.lo==z.right.lo&&y.right.hi==z.right.hi,"grid equality");
        }
    }
};
struct Axis {
'''
assert s.count(a)==1;s=s.replace(a,b)
a='    vector<Segment> segments;';assert s.count(a)==1;s=s.replace(a,'    GridSegments segments;')
a='''        x.segments.reserve(S+1);
        for (int j=0;j<=S;j++) {
            Int p=shape(s,j);
            Segment z{x.at_min ? Range{0,0} : fraction(s,p,l),
                      x.at_max ? Range{Q,Q} : fraction(s,p,r)};
            check(0<=z.left.lo && z.left.lo<=z.left.hi &&
                  z.left.hi<z.right.lo && z.right.lo<=z.right.hi &&
                  z.right.hi<=Q, "axis too small");
            x.segments.push_back(z);
        }'''
assert s.count(a)==1;s=s.replace(a,'        x.segments.init(i,l,r,x.at_min,x.at_max);')
# All consumers indexed the vector; now they receive a value, no stored reference.
Path('shard-resume-compact-grid.cpp').write_text(s)
