#include <bits/stdc++.h>
using namespace std;
struct G{vector<vector<pair<int,int>>>fw,rv;int raw;};
#include "graph.hpp"

static void print(const DGraph&g){cout<<"[";for(size_t i=0;i<g.size();i++){if(i)cout<<",";cout<<"["<<g[i][0]<<","<<g[i][1]<<","<<g[i][2]<<"]";}cout<<"]";}
static void print(const set<string>&B){cout<<"[";bool first=true;for(auto&w:B){if(!first)cout<<",";first=false;cout<<"\""<<w<<"\"";}cout<<"]";}
int main(){
 mt19937 rng(20261226);
 for(int i=0;i<200;i++){
   int n=1+rng()%40;DGraph g(n,NONE);for(auto&r:g)for(int&k:r) k=(int)(rng()%(n+1))-1;
   auto pr=prune(g),q=minimize(pr),r=recurrent(pr);cout<<"{\"kind\":\"partial\",\"g\":";print(g);cout<<",\"pruned\":";print(pr);cout<<",\"quotient\":";print(q);cout<<",\"recurrent\":";print(r);cout<<"}\n";
 }
 for(int c=0;c<100;c++){
   DGraph g{{0,0,0}};set<string>B;
   for(int batch=0;batch<5;batch++){
      set<string>fresh;for(int j=0,n=1+rng()%9;j<n;j++){
          string w;for(int k=0,m=1+rng()%11;k<m;k++)w+='1'+rng()%3;
          if(B.insert(w).second)fresh.insert(w);
      }
      auto q=prune(forbid_product(g,fresh));g=minimize(q);
      auto literal=prune(make_trie(B));
      if(!same_right_languages(g,literal))throw runtime_error("product mismatch");
      cout<<"{\"kind\":\"bans\",\"bans\":";print(B);cout<<",\"batch\":";print(fresh);cout<<",\"literal\":";print(literal);cout<<",\"quotient\":";print(g);cout<<",\"recurrent\":";print(recurrent(literal));cout<<"}\n";
   }
 }
}
