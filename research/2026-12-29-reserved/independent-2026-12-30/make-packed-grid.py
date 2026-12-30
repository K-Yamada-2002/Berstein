"""Pack the four nonnegative 41-bit grid endpoints losslessly into three 64-bit words."""
from pathlib import Path
s=Path('shard-resume-bounded.cpp').read_text()
a='struct Axis {\n';b='''struct PackedSegment {
    array<uint64_t,3> w{};
    static constexpr uint64_t mask=(uint64_t(1)<<41)-1;
    explicit PackedSegment(Segment v) {
        uint64_t a=v.left.lo,b=v.left.hi,c=v.right.lo,d=v.right.hi;
        check(v.left.lo>=0 && v.right.hi<=Q && a<=mask&&b<=mask&&c<=mask&&d<=mask,"segment pack range");
        w={a|(b<<41),(b>>23)|(c<<18)|(d<<59),d>>5};
    }
    Segment unpack() const {
        Int a=w[0]&mask,b=((w[0]>>41)|((w[1]&((uint64_t(1)<<18)-1))<<23))&mask;
        Int c=(w[1]>>18)&mask,d=((w[1]>>59)|(w[2]<<5))&mask;
        return {{a,b},{c,d}};
    }
};
static_assert(sizeof(PackedSegment)==24,"packed segment size");
struct PackedGrid {
    vector<PackedSegment> data;
    void reserve(size_t n){data.reserve(n);}
    void push_back(Segment z){
        data.emplace_back(z);auto q=data.back().unpack();
        check(z.left.lo==q.left.lo&&z.left.hi==q.left.hi&&z.right.lo==q.right.lo&&z.right.hi==q.right.hi,"packed exact equality");
    }
    Segment operator[](size_t i)const{return data.at(i).unpack();}
};
struct Axis {
'''
assert s.count(a)==1;s=s.replace(a,b)
a='    vector<Segment> segments;';assert s.count(a)==1;s=s.replace(a,'    PackedGrid segments;')
Path('shard-resume-packed-grid.cpp').write_text(s)
