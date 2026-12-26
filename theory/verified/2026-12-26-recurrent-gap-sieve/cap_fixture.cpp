#define main cap_program_main
#include "independent_caps.cpp"
#undef main
int main(){
 // Digits on edges: left state 0 has loop label 1, bridge label 3 to
 // right state 1, which has loop label 2; no path back.
 Graph g{{0,-1,1},{-1,1,-1}};
 auto full=core_edges(g,false),rec=core_edges(g,true);
 auto [ml,mh]=cap(full,g.size(),40);auto [ll,lh]=cap(rec,g.size(),40);
 if(full.size()!=3||rec.size()!=2||!(ml>4*S&&lh<3*S))return 1;
 cout<<"{\"fixture\":\"non-returning marked 3\",\"full_edges\":"<<full.size()<<",\"recurrent_edges\":"<<rec.size()<<",\"Mcap\":[\""<<ml<<"/"<<S<<"\",\""<<mh<<"/"<<S<<"\"],\"Lcap\":[\""<<ll<<"/"<<S<<"\",\""<<lh<<"/"<<S<<"\"]}\n";
}
