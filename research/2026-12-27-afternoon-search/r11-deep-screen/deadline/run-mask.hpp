// Exact finite integer sets represented as normalized disjoint half-open runs.
// The caller's atom mesh and verifier are unchanged.
#pragma once
bool row_contains(const Row& r,int a,int b){
 if(a==b)return true;
 auto i=lower_bound(r.begin(),r.end(),a,[](Band p,int x){return p.b<=x;});
 return i!=r.end()&&i->a<=a&&b<=i->b;
}
bool row_overlaps(const Row& r,int a,int b){
 auto i=lower_bound(r.begin(),r.end(),a,[](Band p,int x){return p.b<=x;});
 return a<b&&i!=r.end()&&i->a<b;
}
int row_missing(const Row& r,int a,int b){
 int n=b-a;
 auto i=lower_bound(r.begin(),r.end(),a,[](Band p,int x){return p.b<=x;});
 for(;i!=r.end()&&i->a<b;++i)n-=min(b,i->b)-max(a,i->a);
 return n;
}
bool row_add(Row& r,int a,int b){
 if(a>=b||row_contains(r,a,b))return false;
 auto i=lower_bound(r.begin(),r.end(),a,[](Band p,int x){return p.b<x;});
 auto j=i;
 for(;j!=r.end()&&j->a<=b;++j){a=min(a,j->a);b=max(b,j->b);}
 if(i==j)r.insert(i,{a,b});else{*i={a,b};r.erase(i+1,j);}
 return true;
}
void row_subtract(Row& r,int a,int b){
 if(a>=b||!row_overlaps(r,a,b))return;
 auto i=lower_bound(r.begin(),r.end(),a,[](Band p,int x){return p.b<=x;});
 auto j=i;while(j!=r.end()&&j->a<b)++j;
 int lo=i->a,hi=(j-1)->b;bool keepL=lo<a,keepR=b<hi;
 int pos=i-r.begin();
 if(keepL){*i={lo,a};++i;}
 if(keepR){*(j-1)={b,hi};--j;}
 if(i<=j)r.erase(i,j);
 else {
   // Both endpoints were inside one run; retain the two halves.
   r[pos]={lo,a};r.insert(r.begin()+pos+1,{b,hi});
 }
}
Row row_intersect(const Row& a,const Row& b){
 Row r;size_t i=0,j=0;while(i<a.size()&&j<b.size()){
  int l=max(a[i].a,b[j].a),h=min(a[i].b,b[j].b);if(l<h)r.push_back({l,h});
  if(a[i].b<b[j].b)i++;else j++;
 }return r;
}
Row row_difference(Row a,const Row& b){for(auto z:b)row_subtract(a,z.a,z.b);return a;}
bool row_subset(const Row& a,const Row& b){for(auto z:a)if(!row_contains(b,z.a,z.b))return false;return true;}
