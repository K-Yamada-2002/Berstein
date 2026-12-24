#define WIDTH_AS_LIBRARY
#include "hint_verify.hpp"
#include <numeric>
#include <chrono>
// Necessary finite-cover filter. At exact shape and ratio samples, replace each
// tail set by the union of its legal depth-p cylinder hulls, *outward rounded*.
// An atom not wholly covered by that finite union cannot be covered uniformly
// over the old parameter row by any exact child construction. This does not
// exclude a height from either global spectrum, or even a physical root at
// a different parameter inside the box.
int main(int argc,char**argv)try {
 check(argc==6,"usage chart rows depth output samples");
 S=2;depth=stoi(argv[3]);
 int samples=stoi(argv[5]);check(depth>=1&&depth<=5&&samples>=1&&samples<=10,"parameters");
 load(argv[1],argv[2]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 vector<vector<int>> leaves(N);
 for(int i=0;i<N;i++){
  auto rec=[&](auto&&self,int u)->void{
   auto& a=tree[i][u];
   if(a.length==depth){leaves[i].push_back(u);return;}
   for(int z=a.first;z<a.end;z++)self(self,z);
  };rec(rec,0);check(!leaves[i].empty(),"leaves");
 }
 // Ten samples: 5 shape pairs, at both ratio endpoints. Start with middle shapes.
 vector<pair<int,int>> xy={{1,1},{0,0},{2,2},{0,2},{2,0}};
 vector<Range> intervals; vector<unsigned char> keep(D),available(D);
 ofstream out(argv[4]);check(bool(out),"output");
 long long orig=0,surv=0,empty=0,cells=0,tested=0;
 vector<long long> deleted(samples);
 auto start=chrono::steady_clock::now();
 for(int id=0;id<int(table.size());id++){
   const Row& row=table[id];if(row.empty()){out<<"\n";continue;}cells++;
   fill(keep.begin(),keep.end(),0);int left=0;
   for(auto [a,b]:row){fill(keep.begin()+a,keep.begin()+b,1);left+=b-a;}
   orig+=left;
   int g=id/W,k=id%W-W,i=g/2/N,j=g/2%N,sign=g%2;
   for(int s=0;s<samples&&left;s++){
    int xs=xy[s/2].first,ys=xy[s/2].second;
    Int lambda=cut((k+(s%2))*T);
    auto combine=[&](Int x,Int y,bool upper){
      Wide num=Wide(Q)*x+Wide(lambda)*y;
      return upper?ceil_q(num,Q+lambda):floor_q(num,Q+lambda);
    };
    intervals.clear();
    for(int u:leaves[i])for(int v:leaves[j]){
      auto x=tree[i][u].segments[xs], y=tree[j][v].segments[ys];
      if(sign)y=y.reflect();
      intervals.push_back({combine(x.left.lo,y.left.lo,false),
                           combine(x.right.hi,y.right.hi,true)});
    }
    sort(intervals.begin(),intervals.end(),[](auto a,auto b){return a.lo<b.lo||(a.lo==b.lo&&a.hi<b.hi);});
    fill(available.begin(),available.end(),0);
    auto add=[&](Range z) {
     // An atom [a/D,(a+1)/D] is within [z.lo/Q,z.hi/Q].
     int a=ceil_q(Wide(D)*z.lo,Q),b=floor_q(Wide(D)*z.hi,Q);
     if(a<b)fill(available.begin()+a,available.begin()+b,1);
    };
    Range run=intervals.front();
    for(size_t q=1;q<intervals.size();q++){
      auto z=intervals[q];if(z.lo>run.hi){add(run);run=z;}else run.hi=max(run.hi,z.hi);
    }add(run);
    for(int a=0;a<D;a++)if(keep[a]&&!available[a]){keep[a]=0;left--;deleted[s]++;}
    tested++;
   }
   if(!left)empty++;surv+=left;
   for(int a=0;a<D;){if(!keep[a]){a++;continue;}int b=a+1;while(b<D&&keep[b])b++;out<<a<<" "<<b<<" ";a=b;}out<<"\n";
 }
 check(bool(out),"output");
 cout<<"{\"cells\":"<<cells<<",\"atoms_before\":"<<orig<<",\"atoms_after\":"<<surv<<",\"emptied\":"<<empty<<",\"samples\":"<<samples<<",\"tested\":"<<tested<<",\"deleted_by_sample\":[";
 for(int s=0;s<samples;s++)cout<<(s?",":"")<<deleted[s];
 cout<<"],\"elapsed\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
