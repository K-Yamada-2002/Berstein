from pathlib import Path
s=Path('verify-selective-shards.py').read_text()
a=" require(len(pending)==old['remaining_count'],name+' cold count')"
b=""" # Positive cells emitted by an unfinished pass are valid separately.
 # Its failure count and unprinted work are never credited. Bind every
 # complete array to the frozen exact source and current pending cell.
 if 'partial_stage' in old:
  import re
  part=old['partial_stage'];pp=(root/part['raw_file']).read_bytes()
  require(sha256(pp).hexdigest()==part['raw_sha256'],name+' partial raw pin')
  rawtext=pp.decode('ascii');m=re.match(r'^(.*?),\"passes\":\\[',rawtext);require(bool(m),name+' partial header')
  pos=m.end();dec=json.JSONDecoder();complete=[]
  while pos<len(rawtext):
   try: ob,end=dec.raw_decode(rawtext,pos)
   except json.JSONDecodeError:break
   complete.append(ob);pos=end
   if pos<len(rawtext) and rawtext[pos]==',':pos+=1
   else:break
  require(complete==[x['stage'] for x in old['complete_stages'][-len(complete):]] if complete else True,name+' partial full stages')
  m=re.match(r'\\{\"resolution\":(\\d+),\"depth\":(\\d+),\"cutoff\":(\\d+),\"local\":([01]),\"verified\":\\[',rawtext[pos:]);require(bool(m),name+' partial stage header')
  require(tuple(map(int,m.groups()))==PARAMS[old['resume_from']]==tuple(part['params']),name+' partial params')
  pos+=m.end();require(pos==part['entries_offset'],name+' partial offset')
  cells=[]
  while pos<len(rawtext):
   try: cell,end=dec.raw_decode(rawtext,pos)
   except json.JSONDecodeError:break
   cells.append(cell);pos=end
   if pos<len(rawtext) and rawtext[pos]==',':pos+=1
   else:break
  require(cells==part['verified'],name+' partial literal cells')
  before=len(pending)
  for i,z,*fs in cells:
   actual={(i,z,*f) for f in fs};expected={f for f in pending if f[:2]==(i,z)}
   require(bool(actual) and actual==expected and len(actual)==len(fs),name+' exact partial whole cell')
   pending-=actual
  require(before-len(pending)==part['discharged'] and len(pending)==part['remaining_flags'],name+' partial count')
  stage_log.append([before,before-len(pending),len(pending)])
 require(len(pending)==old['remaining_count'],name+' cold count')"""
assert s.count(a)==1;s=s.replace(a,b);Path('verify-selective-shards.py').write_text(s)
