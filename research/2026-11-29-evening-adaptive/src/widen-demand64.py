from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
s=s.replace('v.data.types==32&&v.knots.size()==33','(v.data.types==32||v.data.types==64)&&v.knots.size()==size_t(v.data.types+1)')
s=s.replace('i<32;i++)audit::require(v.band_knots','i<v.data.types;i++)audit::require(v.band_knots')
s=s.replace('off/32,g=cell/stride','off/v.data.types,g=cell/stride').replace('cell*32;','cell*v.data.types;')
s=s.replace('o<l+32;o++','o<l+v.data.types;o++')
s=s.replace('unordered_map<uint32_t,Memo>','unordered_map<uint64_t,Memo>')
s=s.replace('uint32_t bits=0;','uint64_t bits=0;').replace('bits|=uint32_t(1)','bits|=uint64_t(1)')
assert 'off/32' not in s and 'l+32' not in s
Path(sys.argv[2]).write_text(s)
