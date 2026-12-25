"""Untrusted trace emitter for an exact first-rank target.
The rank and geometric obligations are checked independently in Lean.
Generate from either the old zero-aware emitter or tight-zero emitter.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s='#define WIDTH_ESCAPE\n'+s
marker='#ifndef WIDTH_AS_LIBRARY\nint main'
extra=r'''
static int rank_level,left_digit,right_digit;
static vector<vector<Row>> cumulative;
static vector<Row> target;
static int monitoredDigit(int i){
 switch(i){case 17:case 36:return 3;case 30:return 1;case 32:case 41:return 3;case 33:return 2;default:return 0;}
}
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y){
 auto continues=[](int d,const Axis& a){return d&&(d==3?a.at_min:a.at_max);};
 if(!continues(left_digit,x)&&!continues(right_digit,y))return table[id];
 int cost=max({1,monitoredDigit(x.state)?x.length:0,monitoredDigit(y.state)?y.length:0});
 static const Row empty;
 if(rank_level-cost<=0)return empty;
 return cumulative.at(rank_level-cost).at(id);
}
static void merge_into(Row& r,const Row& add){
 Row both=r;both.insert(both.end(),add.begin(),add.end());
 sort(both.begin(),both.end(),[](Band a,Band b){return a.a<b.a;});
 r.clear();
 for(auto z:both){
  if(!r.empty()&&z.a<=r.back().b)r.back().b=max(r.back().b,z.b);
  else r.push_back(z);
 }
}
static void loadFirst(const char* p){
 ifstream f(p);check(bool(f),"first rank file");
 cumulative.resize(rank_level); target.resize(table.size());
 vector<Row> cur(table.size());
 string line; int prev_rank=0,prev_id=-1,actual=1;
 while(getline(f,line)){
  istringstream in(line);int rank,id,a,b;
  check(bool(in>>rank>>id)&&1<=rank&&rank<=13&&0<=id&&id<int(table.size()),"first rank identity");
  check(rank>prev_rank||(rank==prev_rank&&id>prev_id),"first rank order");
  prev_rank=rank;prev_id=id;
  if(rank>rank_level)break;
  while(actual<rank){cumulative.at(actual)=cur;actual++;}
  Row r;
  while(in>>a>>b){
   check(0<=a&&a<b&&b<=D&&(r.empty()||r.back().b<a),"first band");
   check(any_of(table[id].begin(),table[id].end(),[&](Band z){return z.a<=a&&b<=z.b;}),"first band outside ordinary row");
   r.push_back({a,b});
  }
  check(in.eof()&&!r.empty(),"first rank parse");
  if(rank==rank_level)target[id]=move(r);
  else merge_into(cur[id],r);
 }
 while(actual<rank_level){cumulative.at(actual)=cur;actual++;}
}
'''
assert s.count(marker)==1;s=s.replace(marker,extra+marker)
s=s.replace('check(argc==6,"usage: trace chart rows shape_parts max_digits ids.txt");',
            'check(argc==8,"usage: trace chart rows shape_parts max_digits ids.txt first-rank.txt level");')
needle='    load(argv[1],argv[2]);';assert s.count(needle)==1
s=s.replace(needle,needle+'\n    rank_level=stoi(argv[7]);check(1<=rank_level&&rank_level<=13&&depth==min(8,rank_level+3),"rank depth");loadFirst(argv[6]);')
needle='        const Row& r=table[id];';assert s.count(needle)==1
s=s.replace(needle,'        const Row& r=target[id];')
needle='        cells++;\n        Query q';assert s.count(needle)==1
s=s.replace(needle,'        cells++;\n        left_digit=monitoredDigit(g/2/N);right_digit=monitoredDigit(g/2%N);\n        Query q')
print(s,end='')
