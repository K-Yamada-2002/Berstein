import json
from independent_check import DAG_negative,X,cp
matrices=[(96,16,-19,101),(248,40,-45,257),(320,48,-47,321)]
print(json.dumps({str(M):{name:DAG_negative(M,bans) for name,bans in [('X',X),('cp35',cp)]} for M in matrices},indent=2))
