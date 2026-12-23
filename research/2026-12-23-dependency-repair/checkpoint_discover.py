"""Add atomic latest-mask checkpoints to the original floating finder.
This does not modify or contribute to the proof verifier."""
from pathlib import Path
import sys
H=Path(__file__).resolve().parent
src=(H.parent/'2026-12-20-width/search/discover.cpp').read_text()
def replace_once(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b,1)
replace_once('void sample(int rounds, int fixed_states) {','''void save_masks(const char *path);
void checkpoint_candidate(const char* phase,int round) {
    const char* prefix=getenv("BERSTEIN_CHECKPOINT_PREFIX");
    if(!prefix)return;
    string path=string(prefix)+"."+phase+".rows", tmp=path+".tmp";
    save_masks(tmp.c_str());assert(rename(tmp.c_str(),path.c_str())==0);
    string pass=string(prefix)+"."+phase+".pass", ptmp=pass+".tmp";
    ofstream out(ptmp);out<<round<<"\\n";out.close();
    assert(out&&rename(ptmp.c_str(),pass.c_str())==0);
}
void sample(int rounds, int fixed_states) {''')
replace_once('int pos = it % period;','int offset = getenv("BERSTEIN_SAMPLE_OFFSET")?atoi(getenv("BERSTEIN_SAMPLE_OFFSET")):0;\n            int pos = (it+offset) % period;')
replace_once('if ((it / period) % 2)','if (((it+offset) / period) % 2)')
replace_once('             << " " << (clock() - c) / CLOCKS_PER_SEC << endl;','''             << " " << (clock() - c) / CLOCKS_PER_SEC << endl;
        checkpoint_candidate("sample",it+1+(getenv("BERSTEIN_SAMPLE_OFFSET")?atoi(getenv("BERSTEIN_SAMPLE_OFFSET")):0));''')
replace_once('sample(seed_steps, prior);','sample(seed_steps, getenv("BERSTEIN_SAMPLE_ALL")?0:prior);')
replace_once('        if (!chg || r == rounds) {','''        checkpoint_candidate("box",r);
        if (!chg || r == rounds) {''')
Path(sys.argv[1]).write_text(src)
