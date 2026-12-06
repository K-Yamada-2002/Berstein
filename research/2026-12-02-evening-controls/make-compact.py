from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('std::vector<Range> tails, differences','std::vector<Range> tails, ratios')
s=s.replace('Range delta(int x, int y) const { return differences[x*tails.size()+y]; }','''Range delta(int x, int y) const {
        if(x==y)return {0,0};
        Range z=product(sum(tails[x],negative(tails[y])),product(ratios[x],ratios[y]));
        return parity?negative(z):z;
    }''')
a=s.index('    side.differences.resize(count*count);');b=s.index('\n}',a)
s=s[:a]+'    side.ratios=std::move(ratios);'+s[b:]
if len(sys.argv)>3:
    s=s.replace('  using W=std::vector<size_t>;', '''  audit::require(N<=std::numeric_limits<uint32_t>::max(),"too many atoms for compact dependencies");
  using W=std::vector<uint32_t>;''')
    s=s.replace('  std::vector<size_t> roots;', '  std::vector<uint32_t> roots;')
    # Inputs and checkpoints still retain their existing 64-bit format.
    s=s.replace('      children.emplace(a,d);done[a]=1;', '      children.emplace(a,W(d.begin(),d.end()));done[a]=1;')
    s=s.replace('  const char* checkpoint=std::getenv("SCOPE_CHECKPOINT");', '''  const char* checkpoint=std::getenv("SCOPE_CHECKPOINT");
  int every=0;if(const char* z=std::getenv("SCOPE_CHECKPOINT_EVERY"))every=std::stoi(z);''')
    s=s.replace('    if(checks%1000==0)stats();','    if(checks%1000==0)stats();\n    if(every>0&&checks%every==0)save();')
Path(sys.argv[2]).write_text(s)
