"""Summarize terminal ledgers without treating a heuristic cap as closure."""
from pathlib import Path
from datetime import datetime,timezone
import json,re,sys
base=Path(sys.argv[1])if len(sys.argv)>1 else Path('.')
runs={
 'original-broad-up-to-400k': 'w13/logs/broad400000',
 'original-broad-interrupted-continuation': 'w13/logs/broad560000',
 'original-broad-resumed': 'w13/logs/broad580000',
 'original-reflected-340k': 'w13/logs/reflect340000',
 'original-reflected-continuation': 'w13/logs/reflect460000',
 'hybrid-reflected-fine-partition':'w13-reband/migrated',
 'hybrid-reflected-fine-resumed':'w13-reband/migrated330k',
 'direct-seven-word-overlap':'w13-rechart/join',
 'direct-seven-word-floor':'w13-rechart/floor',
 'plain-short-single':'short/single/cont',
 'plain-short-four':'short/four/cont',
 'plain-short-three':'short/three/portfolio',
 'short-4.12-derivative-collar':'short/collar/cont',
 'short-4.12-width-symmetry':'width/collar/orbit-cont',
 'baseline-known-mask-preference':'preferred/bench/base',
 'preferred-known-mask-first':'preferred/bench/preferred',
 'strict-400k-subfamily':'late-tight/strict',
 'frontier-400k-subfamily':'late-tight/frontier',
}
def get(p):return p.read_text().strip() if p.is_file() else None
output={}
for k,stem in runs.items():
 if not (base/(stem+'.log')).exists():continue
 lines=(base/(stem+'.log')).read_text().splitlines()
 values=[json.loads(l)for l in lines if l.startswith('{"')]
 mark=re.findall(r'^(?:original-)?root-eliminated[^\n]*', '\n'.join(lines), re.M)
 live=[l for l in lines if l.startswith('live roots')]
 times=[l for l in lines if re.match(r'^(?:wall|user|sys|real_seconds|user_seconds|sys_seconds)\s',l)]
 res={key:get(base/(stem+'.'+key))for key in ('start','end','rc') if get(base/(stem+'.'+key)) is not None}
 res['last_counts']=next((j for j in reversed(values)if 'cells'in j),None)
 res['reach']=next((j for j in reversed(values)if 'unset'in j),None)
 res['root_losses']=len(mark);res['last_root_status']=live[-1] if live else None;res['timings']=times
 if res.get('rc')=='137':res['status']='interrupted; last printed counters need not be durable'
 elif res.get('rc')=='0':res['status']='scope accepted candidate, independent replay still mandatory'
 elif res.get('rc')=='1' and mark:res['status']='at least one required root eliminated; not a spectral exclusion'
 elif res.get('rc')=='3'or(res['reach'] and res['reach']['unset']):res['status']='capped; some dependency atoms not verified'
 else:res['status']='check log; no acceptance inferred'
 output[k]=res
now=datetime.now(timezone.utc).isoformat(timespec='seconds')
print(json.dumps({'time':now,'note':'Counts are cumulative solver events; reopened cells can repeat. Concurrent CPU and wall times are not additive.',
 'main_unchanged_pinned':'c6f7a08f8f304affacc219cda27c7fd6fd7fed61','accepted_new_interval':False,'runs':output},indent=2))
