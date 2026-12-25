from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3]);s=(src/'order-source/partial_reroute_verify.cpp').read_text()
s=s.replace('#include <vector>','#include <vector>\n#include <set>')
s=s.replace('const Row& donor_rows(int id){','set<int> observed_rows,allowed_rows;bool enforce_projection=false;\nconst Row& donor_rows(int id){\n if(enforce_projection)check(allowed_rows.count(id),"unrecorded projected donor query");\n observed_rows.insert(id);')
out.mkdir(exist_ok=True);(out/'partial_reroute_verify.cpp').write_text(s)
