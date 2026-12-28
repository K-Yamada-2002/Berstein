// Project only proved finite bands. A failure to find an advance is unknown.
#pragma once
#include "combine.hpp"

namespace mesh {
inline I divdown(W x,W d) {
    return I(x>=0?x/d:-((-x+d-1)/d));
}
inline I divup(W x,W d) {
    return -divdown(-x,d);
}
struct Box { I lo,hi; };
struct Node {
    // (a t+b)/(c t+d), read outwards from the mark.
    I a,b,c,d;
    const State &s;
    int tag;
    bool flip;
    Box left,right;
    I w0,w1,t0,t1;
    array<Node*,3> child{};
    Node(I a,I b,I c,I d,const State &s,I outer):a(a),b(b),c(c),d(d),s(s) {
        check(0<d && d<(I(1)<<26) && a>=0 && b>=0 && c>=0 &&
              a<=d && b<=d && c<=d,"matrix");
        I det=a*d-b*c;
        check(abs(det)==1,"determinant");
        flip=det<0;
        auto at=[&](I x,bool high)->I {
            W num=V*(W(a)*x+W(b)*U);
            W den=W(c)*x+W(d)*U;
            I y=high?divup(num,den):divdown(num,den);
            if(!outer) return y;
            // Optional P_r(y)=y/(1+r y), r=outer/V. Round the denominator
            // in the opposite direction, after enclosing the argument.
            I z=high?divdown(W(outer)*y,V):divup(W(outer)*y,V);
            return high?divup(W(y)*V,V+z):divdown(W(y)*V,V+z);
        };
        if(!flip) {
            left={at(s.m0,false),at(s.m1,true)};
            right={at(s.M0,false),at(s.M1,true)};
        } else {
            left={at(s.M1,false),at(s.M0,true)};
            right={at(s.m1,false),at(s.m0,true)};
        }
        w0=right.lo-left.hi;w1=right.hi-left.lo;
        tag=s.tag;
        // The lower row of the composition with P_r is (c+r a,d+r b).
        W A=W(c)*V+W(a)*outer, D=W(d)*V+W(b)*outer;
        if(A*U<D*s.s0 || A*U>D*s.s1 || w0<=0) tag=-1;
        t0=t1=0;
        if(tag<0) return;
        I l=I(A*U/D),h=I((A*U+D-1)/D),mu=s.s0+s.s1;
        auto correction=[&](I r,I m,I M,bool high)->I {
            // den in [p*q, (p+1)*(q+1)] / U^2.  Work at Z accuracy.
            I p=U+I(W(r)*m/U), q=U+I(W(mu)*M/(2*U));
            W num=W(2*r-mu)*(M-m)*Z;
            int z=high!=(num>=0);
            W den=W(2)*(p+z)*(q+z);
            return I(high?(num>=0?(num+den-1)/den:num/den):
                          (num>=0?num/den:-((-num+den-1)/den)));
        };
        t0=Z;t1=-Z;
        for(I m:{s.m0,s.m1}) for(I M:{s.M0,s.M1}) {
            t0=min(t0,correction(l,m,M,false));
            t1=max(t1,correction(h,m,M,true));
        }
        check(-Z/16<t0 && t0<=t1 && t1<Z/16,"root shape");
    }
    I at(int x,bool high) const {
        I t=(high!=flip)?t1:t0;
        I p=Z*(Z-x), q=(Z+t)*x;
        const Box &a=flip?right:left, &b=flip?left:right;
        W num=W(p)*(high?a.hi:a.lo)+W(q)*(high?b.hi:b.lo);
        return I((num+(high?p+q-1:0))/(p+q));
    }
};

struct Projector {
    const Proof &proof;
    const I outer;
    const bool wide_first;
    deque<Node> pool;
    vector<pair<Node*,Node*>> origin;
    vector<I> hist,entries;
    vector<int> lookup;
    I front=0,best=0,calls=0,trials=0,attempts=0;
    int visits=0,winner=-1,chosen=-1,quota=0;
    I margin=0,lower=0,enough=0;
    uint64_t progress=0;
    Node *stem(const string &w,int i) {
        I a=1,b=0,c=0,d=1;
        check(outer || w!="-","empty unscaled word");
        if(w!="-") for(char r:w) {
            int j=r-'0';
            check(1<=j && j<=3 && d<(I(1)<<24),"word");
            a+=j*b;c+=j*d;swap(a,b);swap(c,d);
        }
        pool.emplace_back(a,b,c,d,proof.nodes.at(i),outer);
        return &pool.back();
    }
    Node *follow(Node *x,int j) {
        int i=x->s.edge[j-1];
        if(i<0 || x->d>=(I(1)<<24)) return nullptr;
        Node *&q=x->child[j-1];
        if(!q) {
            check(pool.size()<680000,"node budget");
            pool.emplace_back(x->b,x->a+j*x->b,x->d,x->c+j*x->d,proof.nodes.at(i),outer);
            q=&pool.back();
        }
        return q;
    }
    explicit Projector(const Proof &p,I r=0,bool wide=false):proof(p),outer(r),wide_first(wide),hist(p.H+1),
            entries(p.roots.size()),lookup(65537) {
        check(0<=outer && outer<=V,"outer shape");
        for(auto &x:p.roots) {
            Node *a=stem(x.x,x.i), *b=stem(x.y,x.j);
            origin.emplace_back(a,b);
        }
        margin=V/p.B;
        for(int k=0;k<65537;k++) {
            int i=0;
            while(i+1<p.K && k*(Z/65536)<p.cut[i+1]) i++;
            lookup[k]=i;
        }
    }
    bool attempt(Node *x,Node *y) {
        if(x->tag<0 || y->tag<0) return false;
        if(x->w1<y->w1)swap(x,y);
        if(x->w1>16*y->w0)return false;
        W area=W(x->w1)*y->w1;
        if(area>proof.level.back().max_area) return false;
        ++trials;
        int k=lookup[I((W(y->w1)*65536)/x->w1)];
        // A tie, like any other ratio, must lie in the closed bin.
        // If uncertain, decline this particular move.
        while(k>0 && W(y->w1)*Z>W(x->w0)*proof.cut[k])--k;
        if(W(y->w1)*Z>W(x->w0)*proof.cut[k] || W(y->w0)*Z<W(x->w1)*proof.cut[k+1])return false;
        int a=proof.H+1-proof.ring,b=proof.H;
        while(a<b) {
            int m=(a+b)/2;
            if(area<=proof.level[m].max_area)b=m;
            else a=m+1;
        }
        int row=proof.key(x->tag,y->tag,k,x->flip!=y->flip);
        auto &slice=proof.layers[a%proof.ring];
        bool ok=false;
        for(int j=0;j<slice.used[row];j++) {
            const Run &r=slice.records[row*proof.keep+j];
            Point l=x->flip?r.h:r.l,h=x->flip?r.l:r.h;
            // Coarse filters can discard valid offers but do not accept any.
            I xp=x->flip?Z-l.x:l.x,yp=y->flip?Z-l.y:l.y;
            I xq=x->flip?Z-h.x:h.x,yq=y->flip?Z-h.y:h.y;
            if(W(xp-Z/64)*x->w1+W(yp-Z/64)*y->w1>W(front-x->left.lo-y->left.lo+margin)*Z) continue;
            if(W(xq+Z/64)*x->w1+W(yq+Z/64)*y->w1<W(best-x->left.lo-y->left.lo-margin)*Z) continue;
            I L=x->at(l.x,true)+y->at(l.y,true)+I((W(x->w1)*l.e+Z-1)/Z)-margin;
            if(L>front) continue;
            I R=x->at(h.x,false)+y->at(h.y,false)-I((W(x->w1)*h.e+Z-1)/Z)+margin;
            if(R>best) {
                best=R;chosen=a;ok=true;
            }
        }
        return ok;
    }
    void walk(Node *x,Node *y) {
        if(++visits>quota) return;
        I l=x->left.lo+y->left.lo,h=x->right.hi+y->right.hi;
        if(l>front || h<=best || h-l<1) return;
        if(lower==margin && h-l<=2*margin && x->left.hi+y->left.hi-margin<=front &&
           x->right.lo+y->right.lo+margin>best) {
            // Hull endpoints are actual heights. Their two collars meet.
            best=x->right.lo+y->right.lo+margin;
            chosen=0;
            return;
        }
        if(attempt(x,y))return;
        if(h-l<lower || h-l<4*(best-front))return;
        bool left=x->w1>=y->w1;
        auto *p=left?x:y;
        for(int j=1;j<=3;j++) {
            Node *u=follow(p,p->flip?j:4-j);
            if(!u)continue;
            walk(left?u:x,left?y:u);
            if(best>front && (visits>(wide_first?300:360) || best-front>=enough))return;
            if(visits>quota)return;
        }
    }
    bool try_range(int depth,int limit) {
        quota=limit;
        lower=margin*(I(1)<<depth);
        enough=margin*(I(1)<<18);
        for(int i=0;i<int(origin.size());i++) {
            auto [x,y]=origin[i];
            if(x->left.lo+y->left.lo>front || x->right.hi+y->right.hi<=front)continue;
            visits=0;
            walk(x,y);
            calls+=visits;
            if(best>front) {winner=i;return true;}
        }
        return false;
    }
    bool run(I low,I high,I budget) {
        check(low>(outer?0:V) && low<high && high<2*V && margin>0 && margin<V/(I(1)<<21),"target");
        front=low;
        while(front<high && attempts<budget) {
            best=front;
            if(!try_range(wide_first?21:15,2400) && !try_range(8,12000) && !try_range(0,40000))break;
            if(best<=front)break;
            ++hist.at(chosen);
            ++entries.at(winner);
            // Unsigned rolling checksum only for reproducibility, no proof role.
            progress=progress*1099511628211ULL+uint64_t(best);
            ++attempts;
            front=best;
        }
        cout<<"join "<<low<<" "<<high<<" "<<front<<" "<<attempts<<" "<<calls
            <<" "<<trials<<" "<<pool.size()<<" "<<progress<<"\n";
        cout<<"entries";
        for(I x:entries)cout<<" "<<x;
        cout<<"\nlevels";
        for(I x:hist)cout<<" "<<x;
        cout<<"\n"<<flush;
        return front>=high;
    }
};
}
