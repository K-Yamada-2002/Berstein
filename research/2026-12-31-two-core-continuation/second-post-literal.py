"""Literal language of the maximal second-post-digit relaxation."""
from pathlib import Path
import json
src=Path('reduced-mask-literal.py').read_text()
exec(src[:src.index('full,old,roots,stats=')])
D=json.loads(Path('second-post-ties.json').read_text())
omit={tuple(v)for v in D['unique_maximal_omissions']}
prior=json.loads(Path('post-context-literal.json').read_text())['rules']
base=json.loads(Path('post-context-guard.json').read_text())['base_patterns']
first_omit={tuple(v)for v in json.loads(Path('post-context-ties.json').read_text())['maximal_safe_mask']}
groups=defaultdict(list)
for i,w in base:
    ends=[]
    for d in '123':
        if (i,w,d)in first_omit:continue
        j=i
        for c in w+d:
            j=A[j][int(c)-1];assert j>=0
        legal=[e for e in '123'if A[j][int(e)-1]>=0]
        required=[e for e in legal if (i,w,d+e)not in omit]
        if legal==required:ends.append(d)
        else:ends.extend(d+e for e in required)
    if sorted(ends)==list('123'):ends=['']
    if ends:groups[w,','.join(ends)].append(i)
rules=[[ss,w[0],w[1:],ends]for (w,ends),ss in sorted(groups.items())]
old,x,roots,stats=language(prior)
new,y,roots2,newstats=language(rules);assert roots==roots2
witness=[]
for root in roots:
    q=deque([(root,root,'')]);seen={(root,root)};first=None
    while q:
        a,b,w=q.popleft()
        for d in (1,2,3):
            v,u=x(a,d),y(b,d)
            assert not(v is not None and u is None)
            if v is None and u is not None and first is None:first=w+str(d)
            if v is not None and (v,u)not in seen:
                seen.add((v,u));q.append((v,u,w+str(d)))
    assert first
    witness.append(dict(root=root[0],first_permitted_only_in_new=first,comparison_vertices=len(seen)))
words=bans+new;minimal=[w for w in words if not any(u!=w and u in w for u in words)]
print(json.dumps(dict(rules=rules,first_post=stats,second_post=newstats,witnesses=witness,literal_bans=minimal,
    literal_count=len(minimal),max_ban_length=max(map(len,minimal)),scope='guard only, central cover not established'),indent=2))
