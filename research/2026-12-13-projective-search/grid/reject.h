// Exact point test. X_i(x)=(ax+b)/(cx+d); on the second arm use s X_j(y).
// The parent equation is cXY + pX + (1-p)Y - t = 0.
using Wide = __int128;
constexpr int scale=1<<21, target=1<<23;
vector<int> cuts;
struct Mat {
    Wide a,b,c,d;
    Mat compose(const Map& l,const Map& r) const {
        Wide e=l.a*a+l.c*c, f=l.a*b+l.c*d;
        Wide g=l.b*a+l.d*c, h=l.b*b+l.d*d;
        return {e*r.a+f*r.c,e*r.b+f*r.d,g*r.a+h*r.c,g*r.b+h*r.d};
    }
    bool hits() const {
        Wide x=a+4*c, y=b+4*d, u=4*a+5*c, v=4*b+5*d;
        Wide p=x+4*y,q=4*x+5*y,r=u+4*v,s=4*u+5*v;
        return min(min(p,q),min(r,s))<=0 && max(max(p,q),max(r,s))>=0;
    }
};
int cap(int i,int j,int k) {
    auto cost=[&](I p){return (scale-p)*sides[i].rad+p*sides[j].rad;};
    I a=max(cost(cuts[k]),cost(cuts[k+1]));
    return int((a*106+999999999)/1000000000)+3;
}
struct Exact {
    long long failed=0,kept=0,nodes=0;
    bool has(int i,int j,int sign,Wide a,Wide p,Wide q,Wide d){
        Wide sum=p+q;
        // At most two closed bins can contain this coefficient.
        int lo=0,hi=W;
        while(lo<hi){
            int k=(lo+hi)/2;
            if(cuts[k+1]*sum<scale*p)lo=k+1;
            else hi=k;
        }
        for(int k=lo;k<W && cuts[k]*sum<=scale*p;k++){
            if(max(a,-a)*scale>cap(i,j,k)*sum)continue;
            const auto& row=tab[(index_of(i,j,sign)*W+k)];
            // A run consists of all consecutive intervals between knots.
            auto value=[&](double u) {
                int x=int(u*256);
                return (a*x+sum*256)*x+d*65536;
            };
            int m=0,n=int(row.size());
            while(m<n){
                int h=(m+n)/2;
                if(value(row[h].h)<0)m=h+1;
                else n=h;
            }
            if(m<int(row.size()) && value(row[m].l)<=0)return true;
        }
        return false;
    }
    bool recipient(int i,int j,Mat t) {
        Mat m=t.compose(sides[i].m.invert(),sides[j].m.invert());
        if(m.b==0 || m.c==0)return false;
        // Choose the sign of the second coordinate freely. Try both
        // orders on a tie. Multiplying the whole form by -1 is legal.
        int l=m.b>0 ? 1 : -1, r=m.c>0 ? 1 : -1;
        Wide p=l*m.b,q=r*m.c;
        if(p>=q && has(i,j,l*r,r*m.a,p,q,l*m.d))return true;
        return q>=p && has(j,i,l*r,l*m.a,q,p,r*m.d);
    }
    // Enumerate left digits first, then right digits. Only the two
    // final words matter. No intermediate table membership is imposed.
    bool any(int i,int j,Mat t,int depth,bool left) {
        ++nodes;
        if(!t.hits())return false;
        if(depth && recipient(i,j,t))return true;
        if(depth==M)return false;
        if(left)for(int e=1;e<=3;e++){
            int k=sides[i].next[e-1]; if(k<0)continue;
            Mat u{t.c,t.d,t.a+e*t.c,t.b+e*t.d};
            if(any(k,j,u,depth+1,true))return true;
        }
        for(int e=1;e<=3;e++){
            int k=sides[j].next[e-1]; if(k<0)continue;
            Mat u{t.b,t.a+e*t.b,t.d,t.c+e*t.d};
            if(any(i,k,u,depth+1,false))return true;
        }
        return false;
    }
    bool reject(int g,int k,int bit,int p,int a,int z){
        int i=g/2/N,j=g/2%N,s=1-2*(g%2);
        assert(0<=bit&&bit<512&&cuts[k]<=p&&p<=cuts[k+1]&&abs(a)<=cap(i,j,k));
        if(abs(z)>2*target)return false;
        auto offset=[&](I x){
            return (4*I(a)*x+I(target)*256)*x-I(z)*65536;
        };
        if(offset(bit-256)>0||offset(bit-255)<0)return false;
        Mat t{4*s*a,4*p,4*s*(scale-p),-z};
        if(any(i,j,t.compose(sides[i].m,sides[j].m),0,true)){
            ++kept;return false;
        }
        ++failed;return true;
    }
} exact;
void check_input() {
    assert(cin&&N==13 && W==26 && K==512 && D==1 && 1<=M && M<=5);
    for(auto s:sides){
        auto m=s.m;
        for(I v:{m.a,m.b,m.c,m.d})assert(abs(v)<65536);
        assert(m.a*m.d>m.b*m.c && m.a>abs(m.c));
        for(int v:{-1,1}){
            I n=v*m.d-m.b,b=m.a-v*m.c;
            assert(b<=4*n && 5*n<=4*b);
        }
        assert(s.rad>=0&&s.rad<100000);
        for(int j:s.next)assert(-1<=j&&j<N);
    }
    assert(cuts.front()==scale/2&&cuts.back()<scale*15/16);
    for(int k=0;k<W;k++)assert(cuts[k]<cuts[k+1]);
}
