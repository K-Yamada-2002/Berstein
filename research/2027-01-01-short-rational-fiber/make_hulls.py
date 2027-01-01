from scan import graph
E,H,_,Q=graph(['131','2132','2312','2313','3132'])
S=list(sorted(E))
print(len(S),Q)
for s in S:
 print(s or '-',*H[s],*(S.index(E[s][d]) if d in E[s] else -1 for d in [1,2,3]))
