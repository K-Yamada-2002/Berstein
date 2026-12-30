// Independent enumeration: direct primitive polynomial, directed rational root
// evaluations, depth-first matrix products, direct cylinder comparisons.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;
using I=long; using W=__int128_t; using B=mpz_class;
struct Cand {I A,l,n,s,t,e; int sign;};
struct Mid{I q,r;string word;};
map<I,vector<Cand>> candidates;
map<I,vector<Mid>> middles;
I hist[2][5]{};
W isqrt(W z) {W a=0,b=1;while(b*b<=z)b*=2;while(b-a>1){W c=(a+b)/2;if(c*c<=z)a=c;else b=c;}return a;}
bool radical_gt(I p,I e,I D,I denom,const B& a,const B& b){
    B R=B(denom)*a-B(p)*b; B sq=B(D)*b*b;
    if(e>0)return R<0||sq>R*R;
    return R<0&&sq<R*R;
}
bool ternary(I p,I e,I d,I D){
    B a=1,b=0,c=0,f=1;
    if(!radical_gt(p,e,D,d,0,1)||radical_gt(p,e,D,d,1,1))return false;
    for(int i=0;i<64;i++){
        bool odd=(i%2);bool ok=false;
        for(I u=1;u<=3;u++){
            bool gt1=radical_gt(p,e,D,d,a+b*u,c+f*u);
            bool gt2=radical_gt(p,e,D,d,a+b*(u+1),c+f*(u+1));
            if(gt1==odd&&gt2!=odd){
                B aa=b,bb=a+b*u,cc=f,ff=c+f*u;a=aa;b=bb;c=cc;f=ff;
                ok=true;break;
            }
        }
        if(!ok)return false;
    }
    return true;
}
bool root_ok(I t,I e,I D,I l,I s,int sig){
    // Bound Z=sU with outward integer dyadics; b=(Z+sig/Z)/s.
    W scale=65536, F=isqrt(W(D)*scale*scale);
    W L=W(t)*scale+(e>0?F:-F-1), H=L+1, v=2*W(l)*scale;
    if(H<=3*v*s || L>=5*v*s)return false;
    auto sign_at=[&](W x,I a,I b){return b*(x*x+sig*v*v)-a*x*v*s;};
    // Need b in (41/10,108/25), monotone at Z>1.
    if(sign_at(H,41,10)<=0 ||sign_at(L,108,25)>=0)return false;
    if(L>3*v*s && H<5*v*s && sign_at(L,41,10)>0&&sign_at(H,108,25)<0)return true;
    // Exact fallback using a different algebraic comparison at uncertain bounds.
    B den=2*B(l), dd=D;
    // Z vs 3s or 5s.
    if(!radical_gt(t,e,D,2*l,3*s,1)||radical_gt(t,e,D,2*l,5*s,1))return false;
    // (Z^2+sig)-a/b*s*Z. Substitute Z^2=(t/l)Z-n/l
    // via D=t^2-4ln. Equivalent (b*t-a*s*l) Z + b*(sig*l-n)>0.
    I n=(t*t-D)/(4*l);
    auto exact=[&](I a,I b){
       B k=B(b)*t-B(a)*s*l, h=B(b)*(sig*l-n);
       B q=k*t+2*B(l)*h, r=k*e;
       if(r==0)return q>0;
       if(r>0)return q>=0||r*r*dd>q*q;
       return q>0&&q*q>r*r*dd;
    };
    return exact(41,10)&&!exact(108,25);
}
void generate(I a,I b,I c,I d,string &w,I limit){
    int sg=(w.size()%2)?-1:1;
    I key=sg*d;
    auto it=candidates.find(key);
    if(it!=candidates.end()&&b<=c)middles[key].push_back({b,c,w});
    for(int k=1;k<=3;k++){
        I d2=c+k*d;if(d2>limit)break;
        w.push_back(char('0'+k));generate(b,a+k*b,d,d2,w,limit);w.pop_back();
    }
}
int main(int argc,char**argv){
 I N=argc==2?atol(argv[1]):512; assert(N<=512);
 for(I A=1;A<=N;A++){
  for(I l=1;l<=A;l++)if(A%l==0){
   I d=A/l;
   for(I nn=1;nn<=d;nn++)if(d%nn==0 && nn!=l){
    I h=d/nn;
    for(I n: {nn,-nn})for(int sig:{1,-1}){
      if(n<0&&(sig<0||n<=-l))continue;
      int z=sig==1?0:1;I M=h*labs(n*n-l*l);
      if(!M)continue;
      vector<I> divisors;
      for(I j=1;j*j<=M;j++)if(M%j==0){divisors.push_back(j);if(j*j!=M)divisors.push_back(M/j);}
      for(I s:divisors){
       I ss=s*s;if(ss%h)continue;hist[z][0]++;
       I step=s/gcd(s,h*(n+sig*l));
       I lo=3*l*s-labs(n)/(3*s)-2,hi=5*l*s+labs(n)/(3*s)+2;
       for(I t=lo+(step-lo%step)%step;t<=hi;t+=step){
         I C=l*l+n*n+sig*(t*t-2*l*n);
         if((W(C)*h)%ss)continue;
         I PB=-s*t*(n+sig*l),PA=ss*l*n;
         if(labs(PA)/gcd(PA,gcd(PB,C))!=A||gcd(l,gcd(n,t))!=1)continue;
         I D=t*t-4*l*n;if(D<=0)continue;
         I f=isqrt(D);if(f*f==D)continue;
         for(I e:{1,-1})if(root_ok(t,e,D,l,s,sig)){
           hist[z][1]++;candidates[sig*s].push_back({A,l,n,s,t,e,sig});
         }
       }
      }
    }
   }
  }
 }
 I mx=0;for(auto &[k,v]:candidates)mx=max(mx,labs(k));cerr<<"candidate keys "<<candidates.size()<<" max "<<mx<<endl;
 string w;generate(1,0,0,1,w,mx);
 for(auto &[key,v]:candidates){
  int z=key>0?0:1;
  for(auto &c:v)for(auto &m:middles[key]){
   hist[z][2]++;I p=c.t-2*c.l*(3*c.s+m.q),q=c.t-2*c.l*(3*c.s+m.r),den=2*c.l*c.s,D=c.t*c.t-4*c.l*c.n;
   if(!ternary(p,c.e,den,D))continue;hist[z][3]++;
   if(!ternary(q,c.e,den,D))continue;hist[z][4]++;
   cout<<c.A<<' '<<c.l<<' '<<c.n<<' '<<c.s<<' '<<c.t<<' '<<c.e<<' '<<(m.word.empty()?".":m.word)<<'\n';
  }
 }
 for(auto& row:hist){for(I x:row)cerr<<x<<' ';cerr<<'\n';}
}
