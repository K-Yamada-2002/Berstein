"""Replay a hash-pinned graph with already prepared Lean and C++ runners.

The caller chooses a scope summarizer appropriate to the pinned graph.
All pass markers are written atomically and checked again independently.
Do not run two controllers in the same output directory.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor
import json,os,re,subprocess,sys,time
if len(sys.argv)!=10:
    raise SystemExit("usage: replay-stream.py DATA_DIR OUTPUT_DIR LANES LIMIT LEAN CHECKER EXPORTER SUMMARIZER MODE")
data,out=map(Path,sys.argv[1:3])
lanes=int(sys.argv[3]); limit=int(sys.argv[4])
lean_bin,checker,ex,summarizer_file=map(Path,sys.argv[5:9])
assert 1<=lanes<=8 and limit>0 and sys.argv[9] in ("warm","cold")
warm=sys.argv[9]=="warm"
mask=data/"adopted.bin"
logs=out/"logs"; logs.mkdir(exist_ok=True,parents=True)
summarizer=[sys.executable,str(summarizer_file),str(logs),str(mask)]
queue=[tuple(map(int,x.split())) for x in subprocess.check_output(
    summarizer+["--queue",str(limit)],text=True).splitlines()]
jobs=[a for i in range(lanes) if (a:=queue[i::lanes])]
env=dict(os.environ,LEAN_NUM_THREADS="1")
env.pop("R7_UNGROUPED",None)
env.pop("PYTHONOPTIMIZE",None)
@contextmanager
def exporter(lane):
    if not warm:
        def cold(tape,lo,hi,f):
            subprocess.run([str(ex),str(data/"candidate.dat"),str(mask),tape,str(lo),str(hi)],
                           stdout=f,stderr=subprocess.STDOUT,check=True)
        yield cold
        return
    with (out/f"export-lane-{lane}.err").open("w") as errs:
      with subprocess.Popen([str(ex),str(data/"candidate.dat"),str(mask),"--stream"],
                           stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=errs,text=True) as e:
        try:
          assert e.stdout.readline()=="ready\n"
          def hot(tape,lo,hi,f):
            e.stdin.write(f"{tape} {lo} {hi}\n");e.stdin.flush()
            while True:
              line=e.stdout.readline()
              assert line,(lane,"exporter stopped")
              f.write(line)
              j=json.loads(line)
              if "passed" in j:
                assert j["passed"] and j["geometry_range"]==[lo,hi],(lane,j)
                return
          yield hot
          e.stdin.write("quit\n");e.stdin.flush()
          assert e.wait()==0
        finally:
          if e.poll() is None:e.terminate()

def work(lane,scope):
    st=time.monotonic()
    with (out/f"stream-lane-{lane}.err").open("w") as errs:
      with subprocess.Popen([str(lean_bin),"--run",str(checker),
                                str(data/"candidate.dat"),str(mask)],
                            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=errs,text=True,env=env) as lean:
        try:
          ready=lean.stdout.readline()
          assert ready.startswith("ready "), (lane,ready)
          print(f"lane {lane} {ready.strip()} startup_ms={int(1000*(time.monotonic()-st))}",flush=True)
          with exporter(lane) as produce:
           for lo,hi in scope:
            pre=logs/f"range-{lo}-{hi}"
            assert not pre.with_suffix(".pass").exists(), pre
            with TemporaryDirectory(prefix="berstein-tape-") as tape:
              with pre.with_suffix(".export").open("w") as f:
                produce(tape,lo,hi,f)
              lean.stdin.write(f"{lo} {hi} {tape}\n");lean.stdin.flush()
              reply=lean.stdout.readline()
              pre.with_suffix(".lean").write_text(ready+reply)
              assert re.fullmatch(f"accepted through {hi-1}: [0-9]+ cells, [0-9]+ adopted rows, elapsed_ms=[0-9]+; grouped=true; memo=true\n",reply), (lane,reply)
              pending=pre.with_suffix(".pending")
              pending.write_text(reply); pending.replace(pre.with_suffix(".pass"))
              print(f"lane {lane}: {reply.strip()}",flush=True)
          lean.stdin.write("quit\n"); lean.stdin.flush()
          assert lean.wait()==0
        finally:
          if lean.poll() is None: lean.terminate()

with ThreadPoolExecutor(max_workers=lanes) as pool:
    for r in list(pool.submit(work,i,job) for i,job in enumerate(jobs)): r.result()
v=subprocess.check_output(summarizer,text=True)
tmp=out/"verification.stream.new"
tmp.write_text(v)
tmp.replace(out/"verification.json")
print(json.dumps({k:x for k,x in json.loads(v).items() if k!="shards"}))
