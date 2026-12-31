"""Translate the maximal exact next-digit guard into literal bans;
prove the rooted monitor equivalence, all-2 padding and strict
enlargement against the original full H2 language."""
from pathlib import Path
import json
src=Path('reduced-mask-literal.py').read_text()
exec(src[:src.index('full,old,roots,stats=')])
D=json.loads(Path('post-context-ties.json').read_text());omitted={tuple(v)for v in D['maximal_safe_mask']}
base=json.loads(Path('post-context-guard.json').read_text())['base_patterns']
groups=defaultdict(list)
for i,w in base:
    post=''.join(d for d in '123'if (i,w,d)not in omitted)
    assert post
    groups[w,post].append(i)
rules=[[ss,w[0],w[1:],''if post=='123'else ','.join(post)]for (w,post),ss in sorted(groups.items())]
full,old,roots,oldstats=language(orig)
new,nex,roots2,newstats=language(rules);assert roots==roots2
witness=[]
for root in roots:
    q=deque([(root,root,'')]);seen={(root,root)};first=None
    while q:
        a,b,w=q.popleft()
        for d in (1,2,3):
            x,y=old(a,d),nex(b,d)
            assert not(x is not None and y is None)
            if x is None and y is not None and first is None:first=w+str(d)
            if x is not None and (x,y)not in seen:
                seen.add((x,y));q.append((x,y,w+str(d)))
    assert first
    witness.append(dict(root=root[0],first_permitted_only_in_new=first,comparison_vertices=len(seen)))
allwords=bans+new
minimal=[w for w in allwords if not any(u!=w and u in w for u in allwords)]
print(json.dumps({'rules':rules,'full_H2':oldstats,'refined_H2':newstats,'witnesses':witness,
 'literal_bans':minimal,'literal_count':len(minimal),'max_ban_length':max(map(len,minimal)),
 'old_removed':sorted(set(full)-set(new)),'new_added':sorted(set(new)-set(full)),
 'scope':'guard and rooted language only; all central coverage must be verified anew'},indent=2))
