// Exploratory donor-priority mask from finite outer cylinder multiplicity.
// A preferred atom is NOT known covered. No atom is removed from allowed
// table. Only the exact post-search recursive verifier can certify anything.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;using I=int64_t;using X=__int128_t;
struct R{I l,h;}; struct S{array<int,3> e;I l,h,m0,m1,M0,M1;};
I Q;int N,W,D,T;
mpq_class q(I n){return mpq_class(n,Q);}
I scale(mpq_class v,bool up){v*=Q;mpz_class z;if(up)z=(v.get_num()+v.get_den()-1)/v.get_den();else z=v.get_num()/v.get_den();return z.get_si();}
mpq_class normal(mpq_class x,mpq_class m,mpq_class M,mpq_class r){
 return (x-m)*(1+r*M)/((M-m)*(1+r*x));
}
int main(int argc,char**argv)try{
 if(argc!=7)throw runtime_error("chart depth samples min-count preferred allowed");
 ifstream f(argv[1]);f>>N>>W>>D>>T>>Q;
 vector<S>st(N);for(auto&s:st){for(int&e:s.e)f>>e;f>>s.l>>s.h>>s.m0>>s.m1>>s.M0>>s.M1;}
 vector<I>cuts(W*T+1);for(auto&x:cuts)f>>x;
 int depth=stoi(argv[2]),samples=stoi(argv[3]),threshold=stoi(argv[4]);if(samples!=1&&samples!=3)throw runtime_error("samples");
 vector<vector<R>>A(N);
 for(int i=0;i<N;i++){
  auto&s=st[i];vector<int>word;mpq_class r=q(s.l+(s.h-s.l)/2);
  function<void(int,int)>dfs=[&](int j,int k){
   if(k==depth){
    mpq_class a=q(st[j].m0),b=q(st[j].M1);
    for(int p=(int)word.size()-1;p>=0;p--){mpq_class x=1/(word[p]+b),y=1/(word[p]+a);a=x;b=y;}
    mpq_class l=normal(a,q(s.m1),q(s.M1),r),h=normal(b,q(s.m0),q(s.M0),r);
    l=max(l,mpq_class(0));h=min(h,mpq_class(1));if(l>h)throw runtime_error("bounds");
    A[i].push_back({scale(l,false),scale(h,true)});return;
   }
   for(int d=1;d<=3;d++)if(st[j].e[d-1]>=0){word.push_back(d);dfs(st[j].e[d-1],k+1);word.pop_back();}
  };dfs(i,0);
 }
 vector<int> diff(2*D+2),all(2*D+1),current(D);
 ofstream out(argv[5]),allow(argv[6]);if(!out||!allow)throw runtime_error("output");
 long long total=0,positive=0,empty=0,pairs=0,hi=0,rows=2LL*N*N*W;map<int,long long> hist;
 auto start=chrono::steady_clock::now();
 // Use exact parent shape sample r at its midpoint and λ at one or
 // three dyadic cuts. Count each finite outer cylinder pair containing
 // the height atom midpoint. Multiplicity never asserts actual witnesses.
 for(int g=0;g<2*N*N;g++){
  int i=g/2/N,j=g/2%N,sign=g%2;
  for(int k=0;k<W;k++){
   fill(all.begin(),all.end(),INT_MAX);
   for(int s=0;s<samples;s++){
    int z=k*T+(samples==1?T/2:s*T/2);
    I lam=cuts[z];I denom=Q+lam;
    fill(diff.begin(),diff.end(),0);
    for(R x:A[i])for(R y:A[j]){
     if(sign)y={Q-y.h,Q-y.l};
     I l=I((X(Q)*x.l+X(lam)*y.l)/denom);
     I h=I((X(Q)*x.h+X(lam)*y.h+denom-1)/denom);
     // Find all atom midpoints contained in this outward hull.
     X a=X(2)*D*l,b=X(2)*D*h,scale=Q;
     int m=a<=0?0:int((a+scale-1)/scale);
     int n=b<0?-1:int(b/scale);
     if(m<=n&&m<=2*D&&n>=0){n=min(n,2*D);diff[m]++;diff[n+1]--; }
     pairs++;
    }
    int cur=0;
    for(int a=0;a<=2*D;a++){cur+=diff[a];all[a]=min(all[a],cur);}
   }
   for(int a=0;a<D;a++)current[a]=min({all[2*a],all[2*a+1],all[2*a+2]});int maxv=*max_element(current.begin(),current.end());int cut=max(threshold,(maxv+3)/4);
   bool e=true;
   for(int a=0;a<D;){hist[current[a]]++;if(current[a]<cut){a++;continue;}int b=a+1;while(b<D&&current[b]>=cut){hist[current[b]]++;b++;}
    out<<a<<" "<<b<<" ";total+=b-a;e=false;a=b;
   }
   out<<"\n";if(e)empty++;hi=max(hi,(long long)maxv);
   for(int a=0;a<D;){if(current[a]==0){a++;continue;}int b=a+1;while(b<D&&current[b]>0)b++;allow<<a<<" "<<b<<" ";positive+=b-a;a=b;}allow<<"\n";
  }
 }
 cout<<"{\"depth\":"<<depth<<",\"samples\":"<<samples<<",\"threshold\":"<<threshold<<",\"rows\":"<<rows<<",\"preferred_atoms\":"<<total<<",\"positive_three_point_atoms\":"<<positive<<",\"all_atoms\":"<<rows*D<<",\"empty\":"<<empty<<",\"pair_comparisons\":"<<pairs<<",\"maximum\":"<<hi<<",\"histogram\":{";
 bool b=false;for(auto x:hist){if(b)cout<<",";b=true;cout<<"\""<<x.first<<"\":"<<x.second;}cout<<"},\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
