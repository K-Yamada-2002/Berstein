// A monotone sequence of intervals of allowed slopes.
// Inclusion outer test. A nonempty result does not certify avoidance.
#define LIP_SWEEP_LIBRARY
#include "sweep.cpp"

void join(Intervals& v,I t) {
    if (t.b<=t.a) return;
    if (!v.empty() && t.a<v.back().b) v.back().b=max(v.back().b,t.b);
    else v.push_back(t);
}

void add(const Intervals& first,const Intervals& second,Intervals& out) {
    size_t i=0,j=0;
    out.clear();
    while (i<first.size() || j<second.size()) {
        if (i<first.size() && (j==second.size() || first[i].a<second[j].a))
            join(out,first[i++]);
        else join(out,second[j++]);
    }
}

struct Monotone {
    vector<Intervals> M,Q;
    vector<I> slopes;
    Intervals gaps,T;
    Monotone(const Intervals& X,int k,int h,int b,bool decreasing) {
        check(1<=k && k<R && h>=1 && h<=1000 && 0<b && b<=100000);
        for (int j=0;j<h;++j) {
            Z a=R-k+Z(2*k)*j/h, c=R-k+(Z(2*k)*(j+1)+h-1)/h;
            slopes.push_back({a,c});
        }
        if (decreasing) reverse(slopes.begin(),slopes.end());
        Z end=-INF;
        for (I u:X) {
            gaps.push_back({end,u.a*R});
            end=u.b*R;
        }
        gaps.push_back({end,INF});
        Z start=X.front().a*R, radius=b*(D/1000000)*R;
        M.assign(h,{{start-radius,start+radius}});
        Q.resize(h);
    }
    void advance(Z w,bool on) {
        for (size_t i=0;i<slopes.size();i++) {
            const auto& v=M[i];
            if (v.empty()) { Q[i].clear(); continue; }
            Z l=slopes[i].a*w, h=slopes[i].b*w;
            T.clear();
            if (!on) {
                for (auto a:v) join(T,{a.a+l,a.b+h});
            } else {
                size_t p=upper_bound(gaps.begin(),gaps.end(),v[0].a,
                      [](Z z,I t){return z<t.b;})-gaps.begin();
                for (auto [left,right]:v) {
                    while (p<gaps.size() && gaps[p].b<=left) ++p;
                    while (p<gaps.size() && gaps[p].a<right) {
                        Z a=max(left,gaps[p].a), c=min(right,gaps[p].b);
                        if (a<c) join(T,{a+l,min(c+h,gaps[p].b)});
                        if (gaps[p].b<=right) ++p;
                        else break;
                    }
                }
            }
            if (i==0 || Q[i-1].empty()) T.swap(Q[i]);
            else add(Q[i-1],T,Q[i]);
        }
        M.swap(Q);
    }
    size_t stop(const Intervals& X) {
        Z prev=X.front().a;
        for (size_t i=0;i<X.size();i++) {
            advance(X[i].a-prev,false);
            advance(X[i].b-X[i].a,true);
            if (M.back().empty()) return i+1;
            prev=X[i].b;
        }
        return 0;
    }
};

int main(int argc,char** argv) {
    if (argc!=6) return 2;
    int d=stoi(argv[2]), k=stoi(argv[3]), b=stoi(argv[4]), h=stoi(argv[5]);
    check(5<=d && d<=31);
    Cover X{read_graph(argv[1]),{},d};
    X.split(12);
    X.order();
    cout << d<<" "<<k<<" "<<b<<" "<<h<<" "<<X.x.size();
    for (bool sign:{false,true}) {
        Monotone m(X.x,k,h,b,sign);
        auto n=m.stop(X.x);
        if (n) cout<<" "<<n;
        else cout<<" UNKNOWN";
    }
    cout<<"\n";
}
