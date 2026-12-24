"""Build a rank-1/2 selected trace emitter for the exact existing Hazel
chart. Only the independently checked rank mask is supplied as input.
The emitter is untrusted; ordinary and rank donor checks run in Lean."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s='#define WIDTH_ESCAPE\n'+s
marker='#ifndef WIDTH_AS_LIBRARY\nint main'
extra=r'''
static int rank_level,left_digit,right_digit;
static vector<Row> rankOne;
static int monitoredDigit(int i){
 switch(i){case 17:case 36:return 3;case 30:return 1;case 32:case 41:return 3;case 33:return 2;default:return 0;}
}
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y){
 auto continues=[](int d,const Axis& a){return d&&(d==3?a.at_min:a.at_max);};
 if(!continues(left_digit,x)&&!continues(right_digit,y))return table[id];
 int cost=max({1,monitoredDigit(x.state)?x.length:0,monitoredDigit(y.state)?y.length:0});
 static const Row empty;
 if(rank_level-cost<=0)return empty;
 check(rank_level-cost==1,"pilot levels 1 and 2 only");
 return rankOne[id];
}
static void loadRank(const char* p){
 ifstream f(p);check(bool(f),"rank mask file");
 for(const Row& parent:table){
  string line;check(bool(getline(f,line)),"short rank mask");
  istringstream in(line);Row r;int a,b;
  while(in>>a>>b){
   check(0<=a&&a<b&&b<=D&&(r.empty()||r.back().b<a),"rank mask band");
   check(any_of(parent.begin(),parent.end(),[&](Band z){return z.a<=a&&b<=z.b;}),"rank mask outside base");
   r.push_back({a,b});
  }
  check(in.eof(),"rank mask parse");
  rankOne.push_back(move(r));
 }
 check(f.peek()==EOF,"extra rank rows");
}
'''
assert s.count(marker)==1;s=s.replace(marker,extra+marker)
s=s.replace('check(argc==6,"usage: trace chart rows shape_parts max_digits ids.txt");','check(argc==8,"usage: trace chart rows shape_parts max_digits ids.txt rank1.rows level");')
needle='    load(argv[1],argv[2]);';assert s.count(needle)==1
s=s.replace(needle,needle+'\n    rank_level=stoi(argv[7]);check(rank_level==1||rank_level==2,"pilot level");loadRank(argv[6]);')
needle='        const Row& r=table[id];';assert s.count(needle)==1
s=s.replace(needle,'        const Row& r=rank_level==1?rankOne[id]:table[id];')
needle='        cells++;\n        Query q';assert s.count(needle)==1
s=s.replace(needle,'        cells++;\n        left_digit=monitoredDigit(g/2/N);right_digit=monitoredDigit(g/2%N);\n        Query q')
print(s,end='')
