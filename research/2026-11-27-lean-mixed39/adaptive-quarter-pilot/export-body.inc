void Box::emit(const vector<Hop>& path) const {
    auto end = [&](Point a, Point b) {
        Integer t=a.knot*(unit/atoms), s=b.knot*(unit/atoms);
        cout << endpoint_difference(left,{a.u,t},{b.u,s}).lower << ' '
             << endpoint_difference(right,{a.v,t},{b.v,s}).lower;
    };
    cout<<"piece "<<start<<' '<<stop<<' '<<ratio.lower<<' '<<ratio.upper<<'\n';
    Point front{0,0,28};
    for(auto h:path) {
        auto p=c.data.pairs[h.pair_id];
        auto x=left.transitions[p.left], y=right.transitions[p.right];
        int a=h.first_bin*c.parts-start, b=(h.last_bin+1)*c.parts-stop;
        auto lo=c.cut(a), hi=c.cut(b);
        cout<<"hop "<<h.pair_id<<' '<<p.left<<' '<<p.right<<' '<<p.spine<<' '
            <<x.state<<' '<<y.state<<' '<<x.spine<<' '<<y.spine<<' '
            <<x.constant<<' '<<y.constant<<' '
            <<h.first_bin<<' '<<h.last_bin<<' '<<h.begin<<' '<<h.end<<' '
            <<x.derivative.lower<<' '<<x.derivative.upper<<' '
            <<y.derivative.lower<<' '<<y.derivative.upper<<' '
            <<a<<' '<<lo.upper<<' '<<b<<' '<<hi.lower<<' ';
        end(front,{p.left,p.right,h.begin});
        for(int j=h.first_bin;j<=h.last_bin;j++)cout<<' '<<c.row(x.state*c.n+y.state,j);
        cout<<'\n';
        front={p.left,p.right,h.end};
    }
    cout<<"end ";end(front,{0,0,29});cout<<'\n';
}
int main(int argc,char**argv) {
    require(argc==4,"graph powers mask");
    Chart c(argv[1],argv[2],argv[3]); require(c.parts==4,"quarter pieces");
    auto offers=menu(c,0);
    Mask want=Mask(1)<<28;
    require(!cover(Box(c,0,-102,0,4),offers,want),"control unexpectedly passed");
    for(int i=0;i<4;i++){
        Box b(c,0,-102,i,i+1);
        require((cover(b,offers,want)|0) || retry(b,offers,28),"missing piece");
    }
}
