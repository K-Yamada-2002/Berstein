import json,sys
from pathlib import Path
ls=json.loads(Path(sys.argv[1]).read_bytes()); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
def w(s):return '['+','.join(s)+']'
def pairs(c):return '['+',\n'.join(f'  ({k},"{t}")' for k,t in c)+']'
parts=[]
for a in range(0,len(ls),6):
    module=f"RightFixedGuardPart{a//6:02}"
    parts.append(module)
    outtext=['import RightGuardAll','namespace Berstein.ProtectedRightGuard.FixedData',
          'open Berstein.GuardCases','set_option maxHeartbeats 0','set_option maxRecDepth 10000']
    for z in ls[a:a+6]:
        i=z['i'];c=z['cap']; cases=z['proof']
        outtext += [f"def p{i} : Profile := mkProfile {w(z['l'])} {w(z['r'])} ({c[0]}/{c[1]})",
                    f'def t{i} : List (Int × String) := {pairs(cases)}',
                    f'theorem ok{i} : checkAll p{i} t{i} = true := by decide +kernel']
    if not a:
        outtext += ['theorem missingPosition : checkAll p0 (t0.drop 1) = false := by decide +kernel',
                    'theorem lowCapRejected : checkAll {p0 with cap := 9/2} t0 = false := by decide +kernel',
                    'theorem lowButAboveBulkRejected : checkAll {p0 with cap := 903/200} t0 = false := by decide +kernel',
                    'theorem truncationRejected : replay p0 t0[0]!.1 "" = false := by decide +kernel',
                    '#print axioms missingPosition','#print axioms lowButAboveBulkRejected']
    outtext += ['end Berstein.ProtectedRightGuard.FixedData']
    (out/f'{module}.lean').write_text('\n'.join(outtext)+'\n')
header=['import '+m for m in parts]
content=['namespace Berstein.ProtectedRightGuard.FixedData','open Berstein.GuardCases',
         'def archive : List (Profile × List (Int × String)) := [',
         ', '.join(f'(p{i},t{i})' for i in range(len(ls))),']',
         f'theorem total : archive.length = {len(ls)} := by decide +kernel',
         'theorem accepted : archive.all (fun z => checkAll z.1 z.2) = true := by',
         '  simp only [archive, List.all_cons, List.all_nil, '+', '.join(f'ok{i}' for i in range(len(ls)))+', Bool.and_self]',
         '#print axioms accepted','end Berstein.ProtectedRightGuard.FixedData']
(out/'RightFixedGuardData.lean').write_text('\n'.join(header+content)+'\n')
