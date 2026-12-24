from pathlib import Path
v=Path('verify_product_hint.cpp').read_text()
s=Path('incremental-gc-hint.cpp').read_text()
old='bool prefer=false;\nconst Row& donor_rows(int id){return prefer?preferred[id]:table[id];}'
new='''bool prefer=false;
int donor_mode=0;
bool tiered=false, frontier_tier=true;
vector<Row> proved_view;
const Row& donor_rows(int id){
 if(tiered){
  if(donor_mode==2)return proved_view[id];
  if(donor_mode==1&&!preferred.empty())return preferred[id];
  return table[id];
 }
 return prefer?preferred[id]:table[id];
}'''
assert old in v;v=v.replace(old,new)
old='''        visit(0,0);
        if (need.empty()) return true;'''
new='''        if(tiered){
            // First consume guaranteed coverage from live locally proved
            // donor runs. If residual remains, use the captured frontier,
            // then the broader candidate. Every segment still uses exactly
            // the original verifier geometry and is recorded as a dependency.
            donor_mode=2;
            visit(0,0);
            if(!need.empty()&&frontier_tier&&!preferred.empty()){
                donor_mode=1;
                visit(0,0);
            }
            if(!need.empty()){
                donor_mode=0;
                visit(0,0);
            }
            donor_mode=0;
        }else visit(0,0);
        if (need.empty()) return true;'''
assert old in v;v=v.replace(old,new)
Path('tiered_verify.cpp').write_text(v)
s=s.replace('#include "verify_product_hint.cpp"','#include "tiered_verify.cpp"')
old='bool prove(int id,const Row& bands){\n prefer=false;'
new='bool prove(int id,const Row& bands){\n if(tiered)return prove_raw(id,bands);\n prefer=false;'
assert old in s;s=s.replace(old,new)
anchor='void register_block(int row,const Row& target){'
helper='''void refresh_proved(int row){
 if(!tiered)return;
 Row v;
 for(int w=0;w<stride;w++){
  uint64_t z=proven[size_t(row)*stride+w];
  while(z){
   int b=__builtin_ctzll(z)+64*w;
   check(b<D,"proved view atom");
   if(!v.empty()&&v.back().b==b)v.back().b++;
   else v.push_back({b,b+1});
   z&=z-1;
  }
 }
 proved_view[row]=move(v);
}
'''
assert anchor in s;s=s.replace(anchor,helper+anchor)
old='setbit(proven,row,a);proved_atoms++;}\n int last=-1;'
new='setbit(proven,row,a);proved_atoms++;}\n refresh_proved(row);\n int last=-1;'
assert old in s;s=s.replace(old,new)
old='clearbit(proven,b.row,a);proved_atoms--;}\n  enqueue(b.row);'
new='clearbit(proven,b.row,a);proved_atoms--;}\n  refresh_proved(b.row);\n  enqueue(b.row);'
assert old in s;s=s.replace(old,new)
old='clearbit(proven,b.row,a);proved_atoms--;atoms++;\n  }\n  Row().swap'
new='clearbit(proven,b.row,a);proved_atoms--;atoms++;\n  }\n  refresh_proved(b.row);\n  Row().swap'
assert old in s;s=s.replace(old,new)
old='queued.resize(table.size());reverse_deps.resize(table.size());owned.resize(table.size());'
new='''queued.resize(table.size());reverse_deps.resize(table.size());owned.resize(table.size());
 tiered=getenv("HAZEL_TIERED")!=nullptr;
 frontier_tier=getenv("HAZEL_NO_FRONTIER_TIER")==nullptr;
 if(tiered)proved_view.resize(table.size());'''
assert old in s;s=s.replace(old,new)
Path('tiered.cpp').write_text(s)
