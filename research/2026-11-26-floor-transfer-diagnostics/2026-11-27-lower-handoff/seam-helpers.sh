# Restores provisional bridge diagnostics; run inside rebuilt discovery scratch.
set -euo pipefail
cat > mid-extra-roots.tsv <<'END_SEAM_FILE'
12121112 231232 -61 150
121211123 2312312 14 281
121211123 2312311 47 271
121211122 2312312 -13 1361
121211122 2312311 20 1351
121211111 231233 -64 102
12121123 2312233 -123 265
12121123 2312232 -94 259
1212112 231222 -61 186
12121113 231221 46 444
12121112 231222 -30 132
12121112 231221 16 120
121211113 23122311 -70 486
121211112 2312233 -130 211
12121111 231222 -71 24
12121111 231221 -26 12
END_SEAM_FILE
cat > seam-outer.cpp <<'END_SEAM_FILE'
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using I=__int128_t;
using Z=int64_t;
constexpr Z S=100000000000000LL;
struct Q{I n,d;};
Q fold(string const&w,Q x){for(auto p=w.rbegin();p!=w.rend();++p)x={x.d,I(*p-'0')*x.d+x.n};return x;}
bool lt(Q a,Q b){return a.n*b.d<b.n*a.d;}
array<Q,2> box(string const&w){Q a=fold(w,{5,19}),b=fold(w,{19,24});if(lt(b,a))swap(a,b);return {a,b};}
Q sum3(Q a,Q b){return {3*a.d*b.d+a.n*b.d+b.n*a.d,a.d*b.d};}
string rev(string a){reverse(a.begin(),a.end());return a;}
int main(int ac,char**av){
 if(ac!=6){cerr<<"depth low-grid high-grid necessary-radius result-file\n";return 2;}
 int D=stoi(av[1]),B=stoi(av[4]);assert(D>=2&&D<=16&&B<=6);
 Z lo=stoll(av[2]),hi=stoll(av[3]);assert(4*S<lo&&lo<hi&&hi<44*S/10);
 vector<unordered_set<string>> f(2*B+2);
 auto legal=[&](string const &s){for(int n=3;n<int(f.size());n+=2)for(int i=0;i+n<=int(s.size());i++)if(f[n].count(s.substr(i,n)))return false;return true;};
 vector<string> pool={""};
 for(int k=1;k<=B;k++){
   vector<string> v;for(auto const&w:pool)for(char c:string("123"))v.push_back(w+c);pool.swap(v);
   auto& out=f[2*k+1];
   vector<string> candidates;
   for(auto const&l:pool)for(auto const&r:pool){
    auto x=sum3(box(l)[0],box(r)[0]);
    if(x.n*S>hi*x.d && legal(rev(l)+"3"+r))candidates.push_back(rev(l)+"3"+r);
   }
   out.insert(candidates.begin(),candidates.end());
   cerr<<"necessary radius "<<k<<" new "<<out.size()<<"\n";
 }
 vector<pair<Z,Z>> hull;
 uint64_t visited=0,fails=0,retained=0;
 auto visit=[&](auto&& self,string const&l,string const&r)->void{
  ++visited;
  if(!legal(rev(l)+"3"+r)){++fails;return;}
  auto a=box(l),b=box(r);auto x=sum3(a[0],b[0]),y=sum3(a[1],b[1]);
  if(x.n*S>hi*x.d||y.n*S<lo*y.d)return;
  if(int(l.size())==D&&int(r.size())==D){
   ++retained;
   hull.emplace_back(max(lo,Z(x.n*S/x.d)),min(hi,Z((y.n*S+y.d-1)/y.d)));
   return;
  }
  if(l.size()<=r.size()){for(char d:string("123"))self(self,l+d,r);}
  else {for(char d:string("123"))self(self,l,r+d);}
 };
 visit(visit,"","");
 sort(hull.begin(),hull.end());
 vector<pair<Z,Z>> gaps;
 Z frontier=lo;
 for(auto [a,b]:hull){if(a>frontier)gaps.emplace_back(frontier,a);frontier=max(frontier,b);}
 if(frontier<hi)gaps.emplace_back(frontier,hi);
 sort(gaps.begin(),gaps.end(),[](auto a,auto b){return a.second-a.first>b.second-b.first;});
 ofstream out(av[5]);out<<"visited "<<visited<<" banned "<<fails<<" retained "<<retained<<" gaps "<<gaps.size()<<"\n";
 for(int k=0;k<min(20,int(gaps.size()));k++)out<<gaps[k].first<<" "<<gaps[k].second<<" "<<gaps[k].second-gaps[k].first<<"\n";
}
END_SEAM_FILE
cat > bridge-replay.sh <<'END_SEAM_FILE'
#!/bin/bash
set -euo pipefail
# Apply after endpoint-chart-helpers.sh on prepared chart-41721.
cd "$(dirname "$0")"
if [[ ${1:-} = --outer ]]; then
 c++ -std=c++17 -O3 seam-outer.cpp -o seam-outer
 ./seam-outer 11 417184000000000 417210000000000 4 outer-whole.log
 ./seam-outer 15 417198840000000 417199100000000 5 outer-narrow.log
 cat outer-whole.log outer-narrow.log
 exit 0
fi
cd chart-41721
source bounds.txt
D=e2458ef29856e0ed92bcfe9d3339861b6d64da1f3ce9854f31056f93221fc852
echo "$D  candidate.dat"|sha256sum -c -
bans=$(python3 -c 'import json;print(",".join(json.load(open("candidate.json"))["forbidden"]))')
for z in 23122 23123; do node ../source/guard-raw-general.mjs "$bans" 12 "$z" 7 2081/500;done
roots=$(awk '{print $1 "/" $2}' ../mid-extra-roots.tsv | paste -sd,)
mask=${1:-}
if [[ -z $mask ]]; then
  mask=$(mktemp)
  trap 'rm -f "$mask"' EXIT
  python3 - "$mask" <<'PY'
import sys
_,s,_,l,h,t,*_=open("candidate.dat").readline().split()
open(sys.argv[1],"wb").write(bytes([1])*(int(s)**2*(int(h)-int(l)+1)*int(t)))
PY
  echo "Synthetic all-ones donor, no successor claims."
fi
BIND_ROOTS="$roots" BIND_EXACT_RANGE=4.17184,4.1721 python3 ../source/bind-narrow.py candidate "$mask" seven 3 bridge-pieces.json
python3 ../mixed-43775/exact-join.py 4.17184 4.1721 bridge-chain.json bridge-pieces.json
node ../source/audit-root-families.mjs candidate.dat candidate.json "$mask" bridge-chain.json 13037/3125 41721/10000 12/23122,12/23123
BIND_ROOTS="$ROOTS,12/23122,12/23123" BIND_EXACT_RANGE=4.162,4.209 python3 ../source/bind-extra-roots.py candidate "$mask" seven 3 broad-pieces.json
python3 ../mixed-43775/exact-join.py 4.162 4.209 broad-chain.json broad-pieces.json
node ../source/audit-root-families.mjs candidate.dat candidate.json "$mask" broad-chain.json 2081/500 4209/1000 "$ROOTS,12/23122,12/23123"
END_SEAM_FILE
