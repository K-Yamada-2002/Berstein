"""Generate shape-dependent product verifier from pinned source.
Only the donor key and initial shape domains change. Old interval estimates
remain, and all intersecting image-shape cells are required."""
from pathlib import Path
s=Path('../short-trials/ordered/partial_reroute_verify.cpp').read_text()
s=s.replace('#include <vector>','#include <vector>\n#include <unordered_map>')
a=s.index('vector<int> owner;')
s=s[:a]+'''// Sparse table: default row is the original base candidate, unless
// fixed-only replay is requested. Shape indices are in increasing q.
int G=1;
vector<unsigned char> subdivision;
int partition(int row){return subdivision.empty()?G:subdivision[row];}
int axis_mode=0; // 0 both, 1 wider axis only, 2 narrower axis only
int partL(int r){return axis_mode==2?1:partition(r);}
int partR(int r){return axis_mode==1?1:partition(r);}
bool fixed_virtual=false;
bool midpoint_prune=false;
int midpoint_samples=1;
unordered_map<int,Row> midpoint_cache;
const Row& midpoint_row(int id);
unordered_map<int,Row> virtual_table;
const Row& raw_virtual_rows(int id){
 auto p=virtual_table.find(id);if(p!=virtual_table.end())return p->second;
 static const Row empty;
 return fixed_virtual?empty:midpoint_prune?midpoint_row(id):table[id/(G*G)];
}
const unordered_map<int,Row>* virtual_proved=nullptr,*virtual_wanted=nullptr;
Row virtual_rows(int id){
 const Row& raw=raw_virtual_rows(id);
 if(!tiered||donor_mode==0)return raw;
 const auto* v=donor_mode==2?virtual_proved:donor_mode==3?virtual_wanted:nullptr;
 if(!v)return {};
 auto it=v->find(id);if(it==v->end())return {};
 Row result;size_t a=0,b=0;const Row&candidate=it->second;
 while(a<raw.size()&&b<candidate.size()){
   int l=max(raw[a].a,candidate[b].a),h=min(raw[a].b,candidate[b].b);
   if(l<h)result.push_back({l,h});
   if(raw[a].b<=candidate[b].b)a++;else b++;
 }return result;
}
int virtual_id(int base,int a,int b){
 check(0<=base&&base<int(table.size())&&0<=a&&a<partL(base)&&0<=b&&b<partR(base),"virtual id");
 return base*G*G+a*G+b;
}
'''+s[a:]
# Functions need Axis, Query::box, owner etc, so insert into Query.
# Lazy necessary sample pruning: no asserted exclusion beyond the
# exact fixed-parameter outer hull of the abstract row.
i=s.index('// Across a shape subinterval log(width)')
s=s[:i]+'''vector<vector<vector<Range>>> outer_sample;
long long midpoint_rows=0,midpoint_lost=0;
void prepare_midpoint(){
 outer_sample.resize(N);
 for(int i=0;i<N;i++){
   outer_sample[i].resize(S+1);
   for(const Axis&a:tree[i])if(a.length==3){
     for(int p=0;p<=S;p++)outer_sample[i][p].push_back({a.segments[p].left.lo,a.segments[p].right.hi});
   }
   for(int p=0;p<=S;p++)check(!outer_sample[i][p].empty(),"empty outer sample");
 }
}
const Row& midpoint_row(int id){
 auto old=midpoint_cache.find(id);if(old!=midpoint_cache.end())return old->second;
 int base=id/(G*G),sx=id/G%G,sy=id%G,g=base/W,k=base%W-W;
 if(table[base].empty())return table[base];
 int i=g/2/N,j=g/2%N,sign=g%2;
 int gx=partL(base),gy=partR(base);
 int px=(2*sx+1)*S/(2*gx),py=(2*sy+1)*S/(2*gy);
 check(sx<gx&&sy<gy&&px>=sx*S/gx&&px<=(sx+1)*S/gx&&py>=sy*S/gy&&py<=(sy+1)*S/gy,"outer sample cell");
 vector<array<int,3>> params{{px,py,k*T+T/2}};
 if(midpoint_samples==9)for(int x:{sx*S/gx,(sx+1)*S/gx})for(int y:{sy*S/gy,(sy+1)*S/gy})for(int r:{k*T,(k+1)*T})params.push_back({x,y,r});
 Row out=table[base];int n0=0,n1=0;for(auto [l,h]:out)n0+=h-l;
 for(auto p:params){
   Int lam=cut(p[2]),den=Q+lam;
   vector<Range> v;
   for(auto a:outer_sample[i][p[0]])for(auto b:outer_sample[j][p[1]]){
     if(sign)b={Q-b.hi,Q-b.lo};
     v.push_back({floor_q(Wide(Q)*a.lo+Wide(lam)*b.lo,den),ceil_q(Wide(Q)*a.hi+Wide(lam)*b.hi,den)});
   }
   sort(v.begin(),v.end(),[](Range a,Range b){return a.lo<b.lo;});
   vector<Range> U;
   for(auto a:v){if(U.empty()||a.lo>U.back().hi)U.push_back(a);else U.back().hi=max(U.back().hi,a.hi);}
   Row next;
   for(auto [l,h]:out)for(int z=l;z<h;z++){
      Int lo=Int(z)*Q,hi=Int(z+1)*Q;bool good=any_of(U.begin(),U.end(),[&](Range a){return D*a.lo<=lo&&hi<=D*a.hi;});
      if(good){if(!next.empty()&&next.back().b==z)next.back().b++;else next.push_back({z,z+1});}
   }
   out.swap(next);if(out.empty())break;
 }
 for(auto [l,h]:out)n1+=h-l;
 midpoint_rows++;midpoint_lost+=n0-n1;
 return midpoint_cache.emplace(id,move(out)).first->second;
}

'''+s[i:]
where='    // One row for each child bin. Intersect before using a run.'
idx=s.index(where)
s=s[:idx]+'''    // Shape update from denominator row multiplication:
    // q'=(q*f.a+f.c)/(q*f.b+f.d), exact real q in Q-units.
    pair<int,int> image_shapes(int parent,Param pm,const Axis&a,int grid) const {
        check(G>=1&&G<=16,"shape product grid");
        Int q0=shape(sides[parent],pm.a),q1=shape(sides[parent],pm.b);
        auto at=[&](Int q,bool hi){
          Wide n=Wide(q)*a.f.a+Wide(Q)*a.f.c;
          Wide d=Wide(q)*a.f.b+Wide(Q)*a.f.d;
          check(d>0&&n>=0&&n<=d,"shape update");
          return hi?Int((Wide(Q)*n+d-1)/d):Int(Wide(Q)*n/d);
        };
        Int low=min(at(q0,false),at(q1,false)),high=max(at(q0,true),at(q1,true));
        auto&s=sides[a.state];
        // Chart semantic audit guarantees all legal images within this hull;
        // outward integer rounding might hit the hull exactly.
        check(s.shape.lo<=low&&high<=s.shape.hi&&low<=high,"child shape outside hull");
        auto cutq=[&](int h){return s.shape.lo+Int(Wide(s.shape.hi-s.shape.lo)*h/grid);};
        int l=grid,h=-1;
        for(int z=0;z<grid;z++)if(cutq(z)<=high&&low<=cutq(z+1)){l=min(l,z);h=max(h,z);}
        check(0<=l&&l<=h&&h<grid,"child shape bin");
        return {l,h+1};
    }
    vector<int> shape_ids(int k,const Axis&x,const Axis&y)const{
        int parity=sign^((x.length+y.length)&1);
        int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
        int base=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
        int gx=k<0?partL(base):partR(base),gy=k<0?partR(base):partL(base);
        auto [al,ah]=image_shapes(i,box.x,x,gx);
        auto [bl,bh]=image_shapes(j,box.y,y,gy);
        vector<int> ids;
        for(int a=al;a<ah;a++)for(int b=bl;b<bh;b++)
            ids.push_back(k<0?virtual_id(base,a,b):virtual_id(base,b,a));
        return ids;
    }
    Row shape_intersection(const vector<int>&ids)const{
        Row res{{0,D}};
        for(int id:ids){
            Row next;const Row&v=virtual_rows(id);size_t a=0,b=0;
            while(a<res.size()&&b<v.size()){
                int l=max(res[a].a,v[b].a),h=min(res[a].b,v[b].b);
                if(l<h)next.push_back({l,h});
                if(res[a].b<=v[b].b)a++;else b++;
            }
            res.swap(next);if(res.empty())break;
        }return res;
    }

'''+s[idx:]
# Replace lookup and capture loop; keep projected geometry unchanged.
old='''        auto lookup=[&](int k) {
            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            return owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
        };'''
assert s.count(old)==1
s=s.replace(old,'''        vector<vector<int>> keys;
        vector<Row> rows;
        for(int k=first;k<=last;k++){keys.push_back(shape_ids(k,x,y));rows.push_back(shape_intersection(keys.back()));}
        auto lookup=[&](int k)->const vector<int>&{return keys[k-first];};''')
old='''                        int id=lookup(k);bool rev=flip(k);
                        used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh});'''
assert s.count(old)==1
s=s.replace(old,'''                        bool rev=flip(k);
                        for(int id:lookup(k))used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh});''')
old='''            int id=lookup(k), next=k+1;
            while (next<=last && (next<0)==(k<0) && lookup(next)==id) next++;
#ifdef WIDTH_ESCAPE
            const auto& available=escape_row(id,k,x,y);
            for (auto [l,h]:available) {
#else
            for (auto [l,h]:donor_rows(id)) {
#endif'''
assert s.count(old)==1
s=s.replace(old,'''            int next=k+1;
            while (next<=last && (next<0)==(k<0) && lookup(next)==lookup(k)) next++;
            for (auto [l,h]:rows[k-first]) {''')
# In conditioned branch, all shape cells intersect before ratio conditioning.
s=s.replace('struct Proj { int id,a,b;bool flip;Int pl,ph,lo,hi; };','struct Proj { vector<int> ids;int a,b;bool flip;Int pl,ph,lo,hi; };')
old='''            int ab=k<0 ? x.state*N+y.state : y.state*N+x.state;
            int id=owner[(2*ab+parity+1)*W*F+(k<0?k:-1-k)];
            bool flip=bool((x.length%2)^(parity && k>=0));
            Pieces bins;
            for (auto [a,b]:donor_rows(id)) {'''
assert s.count(old)==1
s=s.replace(old,'''            auto ids=shape_ids(k,x,y);
            bool flip=bool((x.length%2)^(parity && k>=0));
            Pieces bins;
            for (auto [a,b]:shape_intersection(ids)) {''')
s=s.replace('projection.back().push_back({id,a,b,flip,left,right,lo,hi})','projection.back().push_back({ids,a,b,flip,left,right,lo,hi})')
s=s.replace('used_rows.push_back({z.id,z.flip?D-bh:al,z.flip?D-al:bh});','for(int id:z.ids)used_rows.push_back({id,z.flip?D-bh:al,z.flip?D-al:bh});')
Path('shape_product.cpp').write_text(s)
