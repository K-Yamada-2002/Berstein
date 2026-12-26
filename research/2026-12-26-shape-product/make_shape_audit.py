"""Independent local replay uses an exact cross-multiplied cell test and
atomwise row intersection, rather than search's outward-rounded ranges."""
from pathlib import Path
s=Path('base-audit.cpp').read_text()
s=s.replace('#include <vector>','#include <vector>\n#include <unordered_map>')
idx=s.index('vector<int> owner;')
s=s[:idx]+'''int G=1;
unordered_map<int,Row> fixed_rows;
vector<unsigned char> subdivision;
int partition(int base){return subdivision.empty()?G:subdivision[base];}
int axis_mode=0;
int partL(int r){return axis_mode==2?1:partition(r);}
int partR(int r){return axis_mode==1?1:partition(r);}
'''+s[idx:]
idx=s.index('    // One row for each child bin.')
s=s[:idx]+'''    // Direct intersection test for q'=(a q+c)/(b q+d) in a
    // destination cell. No rounded q' endpoints enter the comparison.
    vector<int> bins(int parent,const Axis&child,Param p,int grid)const{
      auto &source=sides[parent];auto &target=sides[child.state];
      Int q0=shape(source,p.a),q1=shape(source,p.b);
      struct R{Wide n,d;};
      auto eval=[&](Int q){return R{Wide(q)*child.f.a+Wide(Q)*child.f.c,
                                  Wide(q)*child.f.b+Wide(Q)*child.f.d};};
      R lo=eval(q0),hi=eval(q1);
      check(lo.d>0&&hi.d>0,"shape denominator");
      if(lo.n*hi.d>hi.n*lo.d)swap(lo,hi);
      check(lo.n*Q>=Wide(target.shape.lo)*lo.d&&hi.n*Q<=Wide(target.shape.hi)*hi.d,"shape image");
      vector<int> match;
      for(int k=0;k<grid;k++){
          Int l=target.shape.lo+Int(Wide(target.shape.hi-target.shape.lo)*k/grid),
              h=target.shape.lo+Int(Wide(target.shape.hi-target.shape.lo)*(k+1)/grid);
          if(lo.n*Q<=Wide(h)*lo.d&&hi.n*Q>=Wide(l)*hi.d)match.push_back(k);
      }
      check(!match.empty(),"no shape bin");
      return match;
    }
    Row fixed_donor(int k,const Axis&x,const Axis&y)const{
      int parity=sign^((x.length+y.length)&1);
      int base=(2*(k<0?x.state*N+y.state:y.state*N+x.state)+parity+1)*W*F+(k<0?k:-1-k);
      int r=owner[base],gx=k<0?partL(r):partR(r),gy=k<0?partR(r):partL(r);
      auto a=bins(i,x,box.x,gx),b=bins(j,y,box.y,gy);
      vector<unsigned char> live(D,1);
      for(int u:a)for(int v:b){
        int id=r*G*G+(k<0?u*G+v:v*G+u);
        auto j=fixed_rows.find(id);if(j==fixed_rows.end())return {};
        vector<unsigned char> allowed(D,0);
        for(auto [l,h]:j->second)for(int z=l;z<h;z++)allowed[z]=1;
        for(int z=0;z<D;z++)live[z]&=allowed[z];
      }
      Row result;
      for(int j=0;j<D;){while(j<D&&!live[j])j++;int l=j;while(j<D&&live[j])j++;if(l<j)result.push_back({l,j});}
      return result;
    }
'''+s[idx:]
# Remove capture code blocks via balanced brace parsing in the existing source.
def remove_block(src,needle):
    i=src.index(needle);a=src.index(')) {',i)+3 if 'any_of' in src[i:i+100] else src.index('{',i);n=1;b=a+1
    while n:
        n+=(src[b]=='{')-(src[b]=='}');b+=1
    return src[:i]+src[b:]
s=remove_block(s,'            if (capture && l<h')
s=remove_block(s,'                if(capture)for(auto z:projection)')
# lookup now static but not used; process each ratio separately, intersect exact bins.
old='''            int id=lookup(k), next=k+1;
            while (next<=last && (next<0)==(k<0) && lookup(next)==id) next++;
#ifdef WIDTH_ESCAPE
            const auto& available=escape_row(id,k,x,y);
            for (auto [l,h]:available) {
#else
            for (auto [l,h]:table[id]) {
#endif'''
assert s.count(old)==1;s=s.replace(old,'''            int next=k+1;
            for (auto [l,h]:fixed_donor(k,x,y)) {''')
old='''            for (auto [a,b]:table[id]) {'''
assert s.count(old)==1;s=s.replace(old,'''            for (auto [a,b]:fixed_donor(k,x,y)) {''')
s=s.replace('if(capture)projection.push_back({id,a,b,flip,left,right,lo,hi});','')
s=s.replace('#ifndef WIDTH_AS_LIBRARY', '#ifndef WIDTH_AS_LIBRARY\n#error This generated verifier must be included by the shape-specific driver')
Path('shape_audit_verify.cpp').write_text(s)
