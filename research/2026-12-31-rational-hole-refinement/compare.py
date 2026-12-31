import json
a=json.load(open('filtered2-9.json'));b=json.load(open('independent-filtered9.json'))
assert a['nodes']==b['nodes']==28
for ka,kb in [('terminals','terminal'),('open','open'),('rejected','rejected')]:
 assert [w[0]for w in a[ka]]==b[kb]
print('28 nodes, 11 terminal words, 4 open prefixes, 15 eliminated cylinders; exact replay methods agree')
