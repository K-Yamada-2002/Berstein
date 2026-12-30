Int total=0, work=0, requests=0, boxes=0, invs=0,pairc=0;
// Optional proof for a remaining part of a single original donation.
// Only ../local/local.cpp enables it. All earlier runs leave this null.
using LocalProof=bool (*)(const Path&,const Path&,int,int,const Query&,
                         Range,Range,Segment,Segment,Segment,Segment);
LocalProof local_proof=nullptr;
// Overestimate the original donation on a shape/ratio box.
// New offers at this box are instead rounded inward by Query.
struct Test {
    Path x,y;
    int b,z;
    int hit=0;
    bool solve(Query q){
      ++hit;
      ++boxes;
      q.low=cut(q.box.k.a);
      q.high=cut(q.box.k.b);
      auto x0=x.x().segments[q.box.x.a],x1=x.x().segments[q.box.x.b];
      auto y0=y.x().segments[q.box.y.a],y1=y.x().segments[q.box.y.b];
      Range w=span(x0,x1,shape(sides[q.i],q.box.x.b)-shape(sides[q.i],q.box.x.a));
      Range t=span(y0,y1,shape(sides[q.j],q.box.y.b)-shape(sides[q.j],q.box.y.a));
      if(b<locate(q.low,w.hi,t.lo,true)||b>locate(q.high,w.lo,t.hi,false))return true;
      if(q.sign){swap(y0,y1);y0=y0.reflect();y1=y1.reflect();}
      Int l=q.project(Query::knot(x0,z,false),Query::knot(y0,z,false),false);
      Int h=q.project(Query::knot(x1,z+1,true),Query::knot(y1,z+1,true),true);
      check(0<=l && l<h && h<=D*Q,"donor space");
      erase_part(q.need,0,l);
      erase_part(q.need,h,D*Q);
      if(q.need.empty())return true;
      ++work;
      q.visit(0,0);
      if(q.need.empty())return true;
      auto left=q.box,right=q.box;
      auto extent=[](int i,Param p){
          return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
      };
      Wide dx=Wide(Q)*extent(q.i,q.box.x);
      Wide dy=Wide(q.low)*extent(q.j,q.box.y);
      Wide dk=q.box.k.can_split()?Wide(Q)*4*(q.high-q.low):0;
      auto split=[](Param& a,Param& b){a.b=b.a=a.a+(a.b-a.a)/2;};
      if(local_proof && (hit>2||!(dx||dy||dk)) &&
         local_proof(x,y,b,z,q,w,t,x0,x1,y0,y1))return true;
      if(hit>65000||!(dx||dy||dk)){
          return false;
      }
      if(dk>=max(dx,dy))split(left.k,right.k);
      else if(dx>=dy)split(left.x,right.x);
      else split(left.y,right.y);
      q.box=left;
      if(!solve(q))return false;
      q.box=right;
      return solve(std::move(q));
    }
};
