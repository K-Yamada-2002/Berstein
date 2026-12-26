#define main rank_original_main
#include "rank_gap_sieve.cpp"
#undef main
#include <random>
vector<string> words(const vector<vector<pair<int,int>>>&g,int i,int n){
 if(n==0)return {""};
 vector<string> a;
 for(auto[d,s]:g[i])for(auto&w:words(g,s,n-1))a.push_back(char('0'+d)+w);
 return a;
}
bool better(const string&a,const string&b){
 for(size_t i=0;i<a.size();i++)if(a[i]!=b[i])return i%2?a[i]>b[i]:a[i]<b[i];
 return false;
}
int main(){
 std::mt19937 rng(123456);
 int checks=0;
 for(int k=0;k<60;k++){
  set<string>B;
  for(int i=0;i<k%7;i++){string w;for(int j=0;j<1+int(rng()%4);j++)w+=char('1'+rng()%3);B.insert(w);}
  G g=graph(B);
  for(auto E:{g.fw,g.rv})for(int n=1;n<=6;n++){
   auto K=keys(E,n);
   for(size_t i=0;i<E.size();i++){
    auto W=words(E,i,n);assert(!W.empty());string best=W[0];
    for(auto&w:W)if(better(w,best))best=w;
    assert(word(K[i],n)==best);checks++;
   }
  }
  cout<<"{\"bans\":[";bool f=true;for(auto&b:B){if(!f)cout<<",";f=false;cout<<"\""<<b<<"\"";}cout<<"],\"fw\":[";
  for(int i=0;i<(int)g.fw.size();i++){if(i)cout<<",";cout<<"[";bool f=true;for(auto[d,v]:g.fw[i]){if(!f)cout<<",";f=false;cout<<"["<<d<<","<<v<<"]";}cout<<"]";}cout<<"]}"<<endl;
 }
 auto [l,h]=bounds(string(100,'3'));assert(F(3,10)<l&&h<F(31,100)); cerr<<"EXHAUSTIVE PREFIX CHECKS "<<checks<<"; exact 100-digit bounds PASS"<<endl;
}
