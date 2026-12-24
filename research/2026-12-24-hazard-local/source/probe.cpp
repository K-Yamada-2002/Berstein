#define WIDTH_AS_LIBRARY
#include "context-verify.cpp"
#include <set>
#include <map>
#include <random>
#include <chrono>
using namespace std;
int main(int argc,char**argv)try{
 check(argc==6,"chart rows contexts max-sample report");S=16;depth=8;load(argv[1],argv[2]);tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 ifstream f(argv[3]);int b;f>>b;vector<string>bans(b);for(auto &w:bans)f>>w;int n;f>>n;check(n==N,"context state count");
 history_filters.resize(N);universal_index.resize(N);vector<vector<vector<string>>> classes(N);
 for(int i=0;i<N;i++){
  int k;f>>k;check(k>0,"empty contexts");vector<unsigned char> all(tree[i].size(),1);
  // all-legal filter is index 0 (it can be used for a neutral comparison).
  history_filters[i].push_back(all);classes[i].push_back({});
  for(int t=0;t<k;t++){
   string p;f>>p;if(p=="-")p="";
   vector<unsigned char> allowed(tree[i].size(),1);
   for(size_t u=0;u<tree[i].size();u++){string z=p+tree[i][u].word;for(auto&w:bans)if(z.find(w)!=string::npos)allowed[u]=0;if(!allowed[u])all[u]=0;}
   auto it=find(history_filters[i].begin(),history_filters[i].end(),allowed);
   int j=it-history_filters[i].begin();
   if(it==history_filters[i].end()){history_filters[i].push_back(allowed);classes[i].push_back({});}
   classes[i][j].push_back(p);
  }
  auto it=find(history_filters[i].begin(),history_filters[i].end(),all);universal_index[i]=it-history_filters[i].begin();
  if(it==history_filters[i].end()){history_filters[i].push_back(all);classes[i].push_back({});}
  cerr<<"state "<<i<<" distinct "<<classes[i].size()<<" universal "<<universal_index[i]<<" bans "<<count(all.begin(),all.end(),0)<<endl;
 }
 int maxsample=stoi(argv[4]);vector<int> rows;
 for(int id=0;id<int(table.size());id++){int g=id/W,i=g/2/N,j=g/2%N;if(!table[id].empty()&&(universal_index[i]||universal_index[j]))rows.push_back(id);}
 // fixed pseudorandom sample stratified over affected states, all row contents checked.
 mt19937 rng(24122026);shuffle(rows.begin(),rows.end(),rng);int testedrows=min(maxsample,int(rows.size()));
 cerr<<"affected "<<rows.size()<<" sample "<<testedrows<<endl;
 ofstream o(argv[5]);int okay=0,allokay=0,splitgain=0,comparisons=0;long long uncov=0;
 for(int k=0;k<testedrows;k++){
  int id=rows[k],g=id/W,a=id%W-W,i=g/2/N,j=g/2%N;
  auto probe=[&](int u,int v){
   context_left=u;context_right=v;
   Query q{i,j,g%2,{{0,S},{0,S},{a*T,(a+1)*T}},0,0,{}};
   for(auto [l,h]:table[id])q.need.push_back({l*Q,h*Q});
   return q.proof(0);
  };
  bool conservative=probe(universal_index[i],universal_index[j]);okay+=conservative;
  bool allpass=true;
  if(!conservative){
   for(int u=0;u<int(classes[i].size());u++){if(classes[i][u].empty())continue;
    for(int v=0;v<int(classes[j].size());v++){if(classes[j][v].empty())continue;
      comparisons++;bool got=probe(u,v);
      if(!got){allpass=false;o<<"F "<<id<<" "<<u<<" "<<v<<" "<<(classes[i][u][0].empty()?"-":classes[i][u][0])<<" "<<(classes[j][v][0].empty()?"-":classes[j][v][0])<<"\n";break;}
    }if(!allpass)break;
   }
   splitgain+=allpass;
  }
  allokay+=allpass;o<<"R "<<id<<" "<<conservative<<" "<<allpass<<"\n";
  if(k%128==0)cerr<<"k "<<k<<" universal "<<okay<<" all "<<allokay<<" splitgain "<<splitgain<<" comparisons "<<comparisons<<endl;
 }
 cout<<"affected "<<rows.size()<<" tested "<<testedrows<<" universal "<<okay<<" all "<<allokay<<" gain "<<splitgain<<" distinct_context_comparisons "<<comparisons<<endl;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
