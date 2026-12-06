from pathlib import Path
body=Path('shape-audit.cpp').read_text()
body=body[:body.index('\nint main(')]
body=body.replace('    Counts counts;', '    Counts counts;\n    const std::vector<int>* subset=nullptr;\n    const std::vector<unsigned char>* current=nullptr;')
body=body.replace('if(alive[index(geometry,k,t)])','if((current?*current:alive)[index(geometry,k,t)])')
p=body.index('        if(adopted.empty())return true;')
body=body[:p]+'''        if(subset)adopted=*subset;\n'''+body[p:]
Path('shape-hybrid.inc').write_text(body)
s=Path('offset-search.cpp').read_text()
s='#include "shape-hybrid.inc"\n#include <atomic>\n'+s
s=s.replace(' auto prev=span;',''' auto prev=span;
 if(argc!=7)throw runtime_error("hybrid experiment requires an initial Boolean mask");
 int proof_depth=3;
 if(const char* env=getenv("FREIMAN_HYBRID_DEPTH"))proof_depth=std::stoi(env);
 if(proof_depth<0||proof_depth>9)throw runtime_error("invalid hybrid depth");
 vector<unique_ptr<audit::Verifier>> fallback;
 for(int w=0;w<4;++w){
   fallback.emplace_back(new audit::Verifier(argv[1],argv[4]));
   fallback.back()->current=&alive;
 }
''')
s=s.replace('#include <atomic>','#include <atomic>\n#include <memory>')
s=s.replace('  next=alive;int removed=0;vector<int> changed;','  next=alive;int removed=0;std::atomic<int> rescued{0};vector<int> changed;')
s=s.replace('auto check_cell=[&](int cell,int& removed,vector<int>& changed){','auto check_cell=[&](int cell,int& removed,vector<int>& changed,audit::Verifier& f){')
p=s.index('   if(round>0&&!verification_only){')
q=s.index('   int g=cell/B',p)
s=s[:p]+s[q:]
p=s.index('   bool did=false;')
q=s.index('\n  };',p)
s=s[:p]+'''   vector<int> missing;
   for(int t=0;t<T;t++)if(alive[cell*T+t]){
    bool covered=false;for(const auto&c:components)if(c.left<=band_indices[t].first&&band_indices[t].second<=c.right){covered=true;break;}
    if(!covered)missing.push_back(t);
   }
   if(!missing.empty()){
     std::ostringstream discarded;
     f.subset=&missing;
     audit::Range rat{f.data.grid[k].lower,f.data.grid[k+1].upper};
     bool ok=f.test_box(g,k,f.data.sides[a],f.data.sides[b],rat,proof_depth,discarded);
     f.subset=nullptr;
     if(ok){rescued+=missing.size();return;}
     for(int t:missing){next[cell*T+t]=0;removed++;}
     changed.push_back(cell);
   }
'''+s[q:]
s=s.replace('check_cell(work[index],removed_by_worker[worker],changed_by_worker[worker]);',
            'check_cell(work[index],removed_by_worker[worker],changed_by_worker[worker],*fallback[worker]);')
s=s.replace('<<",\\"removed\\":"<<removed','<<",\\"removed\\":"<<removed<<",\\"rescued_adaptive_exact\\":"<<rescued')
Path('hybrid-search.cpp').write_text(s)
