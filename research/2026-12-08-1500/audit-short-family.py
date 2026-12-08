import json,subprocess,concurrent.futures
p=json.load(open('receipts/short-410-guards.json'))
def go(r):
 s=','.join(r['bans']);w='/'.join(r['root'])
 x=subprocess.check_output(['python3','short-outer-gaps.py',s,w,'4.1','--nodes','10000','--depth','19'],text=True)
 d=json.loads(x);d['rank']=r['rank'];return d
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as q:
 for x in q.map(go,p['guards']):print(json.dumps(x),flush=True)
