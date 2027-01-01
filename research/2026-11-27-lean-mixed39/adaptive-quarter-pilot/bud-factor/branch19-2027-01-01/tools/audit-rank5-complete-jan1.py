"""Bind the final selected rank-five row to the earlier exact partition."""
from pathlib import Path as P
import json,hashlib
sha=lambda p:hashlib.file_digest(P(p).open('rb'),'sha256').hexdigest()
a=json.loads(P('rank05-jan1-aggregate.json').read_text())
assert a['geometry']==a['source_total']==766884 and a['selected_safe']==766883
assert a['remaining']==[1118416] and a['full_safe']==766882 and a['live_safe']==1
ids=list(map(int,P('rank05-last.ids').read_text().splitlines()))
assert ids==a['remaining'] and ids==[int(l.split()[1])for l in P('rank05-last-plus12.trace').read_text().splitlines()if l.startswith('R ')]
assert P('rank05-last-plus12.lean.exit').read_text().strip()=='0'
assert 'rows := 1, boxes := 57, donors := 332, leaves := 29, splits := 28' in P('rank05-last-plus12.lean.log').read_text()
assert '4498 original roots in 4499 replacement roots' in P('bank-plus12.inclusion.log').read_text()
assert '4499 joint whole-atom bank roots' in P('bank-plus12.root.log').read_text()
assert P('rank05-last-protect2.lean.exit').read_text().strip()=='0'
assert 'accepted 1 requested protected roots; 3097 checked trees' in P('rank05-last-protect2.lean.log').read_text()
b=json.loads(P('bank-plus12.rank-check.json').read_text())
assert b['matching_effective_rank_headers']==b['new_headers']==3097
assert json.loads(P('rank05-last-plus12.newbank.json').read_text())['unprotected_bad_rows']==0
assert json.loads(P('rank05-last-plus12.oldbank.json').read_text())['unprotected_fires']==29
assert P('rank05-last-plus12.oldbank.extra-jobs').read_text()==P('rank05-last-protect2.success.jobs').read_text()
files=['rank05-jan1-aggregate.json','rank05-last.ids','rank05-last-plus12.trace','rank05-last-plus12.lean.log','rank05-last-plus12.lean.exit','rank05-last-plus12.emitter.log','bank-plus12.txt','bank-plus12.headers','bank-plus12.inclusion.log','bank-plus12.root.log','bank-plus12.rank-check.json','rank05-last-protect2.trace','rank05-last-protect2.lean.log','rank05-last-plus12.oldbank.json','rank05-last-plus12.newbank.json','rank05-last-plus12.oldbank.extra-jobs']
result={'rank':5,'source_total':766884,'geometry':766884,'selected_safe':766884,'full_safe':766883,'live_safe':1,'remaining':[], 'previous_aggregate_sha256':sha('rank05-jan1-aggregate.json'),'source_sha256':a['source_sha256'],'bank_roots':4499,'last_full_row':1118416,'last_row_boxes':57,'last_row_donors':332,'bank_extension':{'old_roots':4498,'new_roots':4499,'new_protection_root':[730641,205],'new_protection_trees':3097,'oldbank_unprotected_fires':29,'newbank_unprotected_fires':0},'sha256s':{x:sha(x)for x in files}}
P('rank05-jan1-complete.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
