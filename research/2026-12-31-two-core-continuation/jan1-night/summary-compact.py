from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json
N=Path('../pair31/night-output')
def load(n):return json.load(open(N/(n+'.json')))
def count(name):
 d=load(name)
 return dict(receipts=len(d),bands=sum(x['verified_bands']for x in d),uniform_overlaps=sum(x['verified_uniform_overlaps']for x in d),moving_target_edges=sum(x['verified_moving_target_edges']for x in d),raw_rank_rows=max(x['rank_rows']for x in d))
d=load('summary-combined');a=F(d['normalized_conditional_width_sum_before']);b=F(d['normalized_conditional_width_sum_after'])
s=dict(certified_interval=['4.311350055452570359','4.52'],candidate_ceiling='(16867 - 107 sqrt(10))/3834',frozen_stage8_flags=531,frozen_stage8_sha256='532844550653ab9af16e855ebbb378d717982f96550d2dfcf2c82684a2a6783e',
 exceptional_leaves_before=d['leaf_count'],exceptional_discharged=d['fully_eliminated'],exceptional_leaves_remaining=d['remaining_leaf_count'],
 impossible_physical_leaves=[x['leaf']for x in d['leaves']if x['status']=='singleton physical denominator'],
 impossible_old_receiver_leaves=[x['leaf']for x in d['leaves']if x['status']=='old receiver ratio impossible'],
 normalized_conditional_width_before=float(a),normalized_conditional_width_after=float(b),normalized_conditional_width_reduction=float(1-b/a),
 broad_moving_depth26=count('complete26-audit'),pruned_moving_depth24=count('pruned24-audit'),ratio_split=count('sub16-1-ratio16-audit'),grouped_support=count('group16-bin14-g4-audit'))
s['support_depth14']=load('shared-support-14-audit')
p=load('shared-prune-14-audit');s['singleton_pruning_depth14']={k:p[k]for k in ('depth','verified_leaves','removed','checked_candidates')}
s['stage7_context_support']=load('stage7-context10-audit')
s['stage7_initial_witness_census']={k:v for k,v in load('stage7-physical13-100-audit')[0].items()if k in ('verified','count')}
p=load('stage7-pointwise24-30-audit');s['stage7_initial_pointwise']={k:v for k,v in p['audits'][0].items()if k in ('tested','verified_donors')};s['stage7_initial_pointwise']['rank_rows']=p['verified_rank_rows']
s['stage7_initial_uniform']=load('stage7-uniform30-audit')
u=load('stage7-uniform30');width=lambda U:sum((F(b)-F(a)for a,b in U),F(0));A=sum(width(r['need'])for r in u['records']);B=sum(width(r['remaining'])for r in u['records'])
s['stage7_initial_uniform'].update(partial_positive_boxes=sum(bool(r['uniform_covered'])for r in u['records']),conditional_width_before=float(A),conditional_width_after=float(B),conditional_width_reduction=float(1-B/A))
if (N/'stage7-physical13-all-audit.json').exists():
 p=load('stage7-physical13-all-audit')[0];s['stage7_full_witness_census']={k:p[k]for k in ('verified','count')}
if (N/'stage7-pointwise14-all-audit.json').exists():
 p=load('stage7-pointwise14-all-audit');s['stage7_full_pointwise']={k:v for k,v in p['audits'][0].items()if k in ('tested','verified_donors')};s['stage7_full_pointwise']['rank_rows']=p['verified_rank_rows']
if (N/'stage7-uniform-all-audit.json').exists():
 s['stage7_full_uniform']=load('stage7-uniform-all-audit')
 u=load('stage7-uniform-all');A=sum(width(r['need'])for r in u['records']);B=sum(width(r['remaining'])for r in u['records'])
 s['stage7_full_uniform'].update(partial_positive_boxes=sum(bool(r['uniform_covered'])for r in u['records']),conditional_width_before=float(A),conditional_width_after=float(B),conditional_width_reduction=float(1-B/A))
s['scope']='local conditional proof fragments and finite physical diagnostics; no global flag discharged, no certified interval expansion or spectral gap'
print(json.dumps(s,indent=2))
