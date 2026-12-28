// Independent finite semantic audit for the two-pasts checker.  The
// producer's geometry/tree and actual plan inputs are reused; the
// active weak suffix conditions and alarm labels are recomputed by
// literal ordinary paths, including all possible shared-menu origins.
#define SHIFT_AS_LIBRARY
#include "main.cpp"
#include <cstdint>

int main(int argc,char**argv)try {
 check(argc==5,"chart rows bres lowres < alarms");
 const int count=prepare(argv);
 check(N==42 && rules.size()==6,"inputs");
 uint64_t arm_hands=0, ordinary_hands=0, weak_tests=0, label_tests=0, contextual_hits=0, long_hits=0, rank_shortcut_tests=0, old_tests=0;
 vector<vector<int>> origins(N);
 for(int i=0;i<34;i++){
   origins[i].push_back(i);
   if(sides[i].partial>=0) origins.at(sides[i].partial).push_back(i);
 }
 // For each literal core and each positive unfinished suffix, store its
 // ordinary start independently.  Do not use budgets() stock or name().
 vector<vector<string>> suffixes(34);
 for(const auto& rule:rules){
   int i=rule.activated?17:*rule.source.begin();
   for(size_t p=0;p<rule.core.size();p++){
      const string v=rule.core.substr(p);
      suffixes[i].push_back(v);
      int d=v[0]-'1';
      check((digit(i)&(2<<d))!=0,"core active");
      i=sides[i].next[d];check(0<=i && i<34,"core path");
   }
 }
 for(int s=0;s<N;s++) {
  check(!origins[s].empty(),"root menu");
  for(int u=0;u<int(tree[s].size());u++){
   ++arm_hands;
   const auto& w=word[s][u];
   const auto& x=tree[s][u];
   check(x.length==int(w.size())&&x.length<=8,"one-arm length");
   int actual_ending=0;
   for(int i:origins[s]){
      ++ordinary_hands;
      vector<int> path{i};
      bool first=true;
      for(char c:w){
       int d=c-'1';
       if(first){check(sides[s].next[d]>=0,"menu legality");first=false;}
       int j=sides[path.back()].next[d];
       check(j>=0 && j<34,"ordinary legal hand");
       path.push_back(j);
      }
      int last=path.back();
      check(x.state==last||x.state==sides[last].partial || (w.empty()&&x.state==s),"actual endpoint");
      const int new_state=x.state;
      // Bound each possible weak obligation independently by literal
      // completion, extension or discrepancy.  Native remaining[] may
      // be stricter at a shared menu but must never be weaker.
      for(const auto& v:suffixes[i]){
        if(sides[s].next[v.front()-'1']<0)continue;
        int p=v.size(),m=w.size();
        bool same=true;
        for(int j=0;j<min(p,m);j++)if(v[j]!=w[j]){same=false;break;}
        if(!same)continue;
        int bound;
        if(m>=p)bound=0;
        else if(sides[new_state].next[v[m]-'1']<0)continue;
        else bound=p-m;
        for(int r=1;r<=p;r++){
           ++weak_tests;
           check(account[s][u].remaining[r]<=bound,"weak suffix escaped budget");
        }
        // Check the old rank rule independently on actual monitored
        // paths: if an old legal hand can retain a weak suffix at r,
        // remaining ranks by cost must stay below remaining core.
        for(int r=1;r<=p;r++){
          const auto old=P[s][u];
          if(old.follow>=r)continue;
          ++old_tests;
          if(m>=p)check(false,"old rank could finish weak core");
          if(!same || sides[new_state].next[v[m]-'1']<0)continue;
          check(old.charge>0 && r-old.charge<=bound,"old weak extension");
        }
      }
      // Independently locate core starts or activating digits within
      // the hand; check every actually applicable signature is set.
      for(int j=0;j<int(rules.size());j++){
       const auto& r=rules[j];
       for(int k=0;k<int(w.size());k++){
        if(!r.source.count(path[k]))continue;
        int start=k;
        if(r.activated){if(w[k]!='2')continue;start++;}
        else if(k==0)continue; // at source boundary, s=0 mark fires there
        const string suffix=w.substr(start);
        if(r.core.compare(0,suffix.size(),suffix)!=0)continue;
        const int len=suffix.size();
        if(!r.activated)check(len>0,"nonempty internal suffix");
        ++contextual_hits;
        if(len>=3){
          ++long_hits;
          check(ending[s][u]>=len,"long hand alarm suffix underestimated");
        }
        auto p=prefix.find({r.activated?-1-j:r.start,suffix});
        if(p==prefix.end())continue; // no flag for this signature was generated
        ++label_tests;
        check((tails[s][u]&p->second)!=0,"missed literal flag signature");
        check(int(w.size())>=len+1,"inverse omitted true triggering hand length");
       }
      }
   }
  }
 }
 cout<<"{\"flags\":"<<count<<",\"arm_hands\":"<<arm_hands
     <<",\"ordinary_hands\":"<<ordinary_hands<<",\"weak_budget_tests\":"<<weak_tests
     <<",\"old_weak_rank_tests\":"<<old_tests<<",\"contextual_hits\":"<<contextual_hits
     <<",\"literal_signature_tests\":"<<label_tests<<",\"long_suffix_tests\":"<<long_hits<<"}\n";
 return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
