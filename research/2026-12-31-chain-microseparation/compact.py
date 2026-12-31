import json,sys
for l in open(sys.argv[1]):
 z=json.loads(l);assert z['found']
 print(json.dumps({k:z[k]for k in ['j','r','left','right']},separators=(',',':')))
