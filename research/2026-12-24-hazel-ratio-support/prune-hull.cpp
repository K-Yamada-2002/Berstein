// Sound necessary pruning for uniform old-envelope product rows.
// Axis bounds are exact outward integer enclosures from classify-hull.py.
#include <bits/stdc++.h>
using namespace std;using I=int64_t;using Wd=__int128;
int main(int argc,char**argv)try{
 if(argc!=3)throw runtime_error("axis bounds candidate rows");
 ifstream a(argv[1]),f(argv[2]);int N,W,D;I Q;a>>N>>W>>D>>Q;
 if(!a||N<1||N>100||W<1||W>600||D<1||D>8192||Q!=(I(1)<<40))throw runtime_error("header");
 vector<pair<I,I>> axes(N);for(auto &[l,h]:axes){a>>l>>h;if(!a||l<0||l>=h||h>Q)throw runtime_error("axis");}
 vector<I> cuts(W+1);for(auto &v:cuts)a>>v;
 if(!a||cuts.front()<=0||cuts.back()!=Q||!is_sorted(cuts.begin(),cuts.end()))throw runtime_error("cuts");
 auto proj=[&](I x,I y,I r,bool upper){
  Wd z=Wd(Q)*x+Wd(r)*y;I den=Q+r;
  return I(upper?(z+den-1)/den:z/den);
 };
 long long before=0,after=0;string line;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int s=0;s<2;s++)for(int k=0;k<W;k++){
  auto [x,X]=axes[i];auto [y,Y]=axes[j];if(s){I t=y;y=Q-Y;Y=Q-t;}
  I lo=min(proj(x,y,cuts[k],false),proj(x,y,cuts[k+1],false));
  I hi=max(proj(X,Y,cuts[k],true),proj(X,Y,cuts[k+1],true));
  int l=(Wd(D)*lo+Q-1)/Q,h=Wd(D)*hi/Q;
  if(!getline(f,line))throw runtime_error("row count");istringstream p(line);
  int u,v,last=-1;while(!(p>>ws).eof()){
   p>>u>>v;if(!p||u<0||u>=v||v>D||u<=last)throw runtime_error("run");
   last=v;before+=v-u;int m=max(u,l),n=min(v,h);
   if(m<n){cout<<m<<" "<<n<<" ";after+=n-m;}
  }
  cout<<"\n";
 }
 if(f.peek()!=EOF)throw runtime_error("trailing rows");
 cerr<<"{\"before\":"<<before<<",\"after\":"<<after<<",\"removed\":"<<before-after<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
