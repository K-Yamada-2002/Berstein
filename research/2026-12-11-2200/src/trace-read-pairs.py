"""Instrument the pinned stock to emit consulted child cells before overlaps."""
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3]); s=src.read_text()
l='            auto merged=common_bands(x.state*data.states+y.state,first,last);'
assert s.count(l)==1
s=s.replace(l,'            std::cerr<<"read "<<x.state*data.states+y.state<<" "<<first+data.first<<" "<<last+data.first<<" "<<pair.left<<" "<<pair.right<<"\\n";\n'+l)
l='        counts.vertices+=vertices.size();'
assert s.count(l)==1
# This binary is only for tracing source-bit dependencies, never for proof.
out.write_text(s.replace(l,'        return true; // end of trace-only probe\n'+l))
