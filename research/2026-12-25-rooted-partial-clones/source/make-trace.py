from pathlib import Path
p=Path('source/verify_product.cpp')
s=p.read_text().replace('#include <vector>','#include <vector>\n#include <set>')
s=s.replace('vector<Row> table;','vector<Row> table;\nstd::set<int> traced;')
assert s.count('for (auto [l,h]:table[id])')==1
assert s.count('for (auto [a,b]:table[id])')==1
s=s.replace('for (auto [l,h]:table[id])','traced.insert(id); for (auto [l,h]:table[id])')
s=s.replace('for (auto [a,b]:table[id])','traced.insert(id); for (auto [a,b]:table[id])')
Path('source/trace-product.cpp').write_text(s)
p=Path('source/local-check-original.cpp')
s=p.read_text().replace('#include <vector>','#include <vector>\n#include <set>').replace('"verify_product.cpp"','"trace-product.cpp"')
s=s.replace('}catch(exception&e)',' ofstream f(argv[5]);for(int i:traced)f<<i<<"\\n";\n}catch(exception&e)')
Path('source/trace-check.cpp').write_text(s)
