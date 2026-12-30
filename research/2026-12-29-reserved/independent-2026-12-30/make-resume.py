from pathlib import Path
import json,re
root=Path('.').resolve()
owner=json.loads((root.parent/'reserved'/'research'/'2026-12-29-reserved'/'verification.json').read_text())
raw=(root/'normal-interrupted.raw').read_text()
m=re.match(r'\{"jobs":18971,"rounds":\[(\{[^{}]+\}),',raw)
assert m
stage=json.loads(m.group(1))
assert stage==owner['coverage']['rounds'][0],stage
jobs=[]
for i,l in enumerate((root/'combined').read_text().splitlines(),1):
 j=int(l.split()[-1]);jobs.extend((i,v) for v in (range(1,8) if j in (5,8) else [0]))
assert len(jobs)==18971
all_defer=[]
for line in (root/'normal-interrupted.log').read_text().splitlines():
 if line.startswith('defer 0 '):
  _,j,i,v,c,*_=line.split();all_defer.append((int(i),int(v),int(c)))
 if line.startswith('end pass 0 '):
  assert line.split()[2:6]==['0','18971','pending','13467'];break
else:raise AssertionError('no stage completion')
retained={(i,v) for i,v,c in all_defer}
assert len(retained)==len(all_defer)==13467
assert [x for x in jobs if x in retained]==[(i,v) for i,v,c in all_defer]
(root/'resume-jobs.txt').write_text(''.join(f'{i} {v}\n' for i,v,c in all_defer))
(root/'resume-stage0-deferrals.txt').write_text(''.join(f'defer 0 {i} {v} {c}\n' for i,v,c in all_defer))
(root/'resume-stage0.json').write_text(json.dumps(stage,indent=2)+'\n')
s=(root/'normal.cpp').read_text()
a='''    int first=0,last=int(passes.size());'''
b='''    // Resume from a previously completed pass, retaining exact order and
    // original line/variant IDs; the input is independently validated.
    set<pair<int,int>> resume;
    const char* resume_path=getenv("RESUME_JOBS");
    check(resume_path,"missing resume list");
    ifstream rfile(resume_path);
    int line,variant;
    while(rfile>>line>>variant)check(resume.emplace(line,variant).second,"duplicate resume");
    check(rfile.eof()&&resume.size()==13467,"resume count");
    remaining.erase(remove_if(remaining.begin(),remaining.end(),[&](const Job& u){
        return !resume.count({u.line,u.variant});
    }),remaining.end());
    check(remaining.size()==resume.size(),"resume matches");
    int first=1,last=int(passes.size());'''
assert s.count(a)==1
(root/'resume.cpp').write_text(s.replace(a,b))
print('validated stage 0, resume list and source')
