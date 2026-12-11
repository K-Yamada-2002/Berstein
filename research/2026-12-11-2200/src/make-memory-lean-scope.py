"""Remove dense legal-menu lists and reverse-index reallocation peaks; same finder."""
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:]);s=src.read_text()
def S(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
S('#include <map>','#include <map>\n#include <bit>')
S('std::vector<std::vector<uint16_t>> legal_menu;', 'std::vector<std::vector<uint64_t>> legal_menu;')
S('        require(data.pairs.size()<=UINT16_MAX,"legal menu too large for packed index");\n','')
S('auto& q=legal_menu[g];','auto& q=legal_menu[g];q.resize((data.pairs.size()+63)/64);')
S('q.push_back(p);','q[p/64]|=uint64_t(1)<<(p%64);')
S('for(uint16_t key:legal_menu[menu_class[left_index(geometry)]*classes+menu_class[right_index(geometry)]]){',
'''const auto& menu=legal_menu[menu_class[left_index(geometry)]*classes+menu_class[right_index(geometry)]];
        for(size_t pack=0;pack<menu.size();++pack)for(uint64_t bits=menu[pack];bits;bits&=bits-1){
            const size_t key=64*pack+std::countr_zero(bits);''')
S('std::vector<Rev> rev{{0,0}};','std::deque<Rev> rev{{0,0}};')
S('auto m=read_int(in);audit::require(m<=N,"bad witness count");',
  'auto m=read_int(in);audit::require(m<=N,"bad witness count");children.reserve(m + m/8 + 1);')
out.write_text(s)
