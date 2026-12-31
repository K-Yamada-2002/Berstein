from pathlib import Path as P
base=P('../leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor')
s=(base/'HazelTraceCheck.lean').read_text()
rb=s[s.index('def readBox '):s.index('def readNeed ')]
rb=rb.replace('def readBox (parts : Nat)','def readRefinedBox (parts factor : Nat)').replace('-26816 ≤ ka','-(26816*factor:Int) ≤ ka')
start=rb.index('def realBox ')
rb=rb[:start]+'''def refinedCut (factor : Nat) (cuts : Array Rat) (k : Int) : Rat :=
  let i := ((26816*factor:Int)+k).toNat
  let j := i/factor
  let rem := i%factor
  let a := cuts[j]!
  if rem=0 then a else
    let b := cuts[j+1]!
    a+((((((b-a)*Q).floor * (rem:Int))/(factor:Int)):Int):Rat)/Q

def realRefinedBox (parts factor : Nat) (row : RowData) (cuts : Array Rat) (b : IntBox) : Box :=
  ⟨(shapePart parts row.i b.xa,shapePart parts row.i b.xb),(shapePart parts row.j b.ya,shapePart parts row.j b.yb),
    (refinedCut factor cuts b.ka,refinedCut factor cuts b.kb)⟩

'''
rp=s[s.index('partial def readProof '):s.index('def canonicalRow ')]
rp=rp.replace('partial def readProof (parts : Nat)','partial def readRefinedProof (parts factor : Nat)').replace('readBox parts row','readRefinedBox parts factor row').replace('readProof parts row','readRefinedProof parts factor row').replace('realBox parts row','realRefinedBox parts factor row').replace('cuts[(26816+a.kb).toNat]!','refinedCut factor cuts a.kb')
v=(base/'branch19-2026-12-27/source/HazelHybridLongReplay19.lean').read_text()
v=v.replace('namespace Berstein.HazelHybridLongReplay19','namespace Berstein.HazelRefinedRatioReplay19').replace('end Berstein.HazelHybridLongReplay19','end Berstein.HazelRefinedRatioReplay19').replace('Berstein.HazelHybridLongReplay19.run','Berstein.HazelRefinedRatioReplay19.run')
i=v.index('def checkedFirstRow ')
v=v[:i]+rb+rp+v[i:]
v=v.replace('checkedFirstRow (parts : Nat)','checkedFirstRow (parts factor : Nat)').replace('readProof parts row cuts','readRefinedProof parts factor row cuts').replace('realBox parts row cuts box','realRefinedBox parts factor row cuts box').replace('k*64,(k+1)*64','k*64*factor,(k+1)*64*factor').replace('def replay (parts : Nat)','def replay (parts factor : Nat)').replace('checkedFirstRow parts flags','checkedFirstRow parts factor flags').replace('partsText,mode]','partsText,factorText,mode]').replace('unless [16,32,64].contains parts do throw (IO.userError "shape parts")','let factor ← liftE (parseNat factorText)\n  unless 16≤parts && parts≤512 && 1≤factor && factor≤256 do throw (IO.userError "shape/ratio parts")').replace('replay parts flags','replay parts factor flags').replace('level parts selected|','level parts factor selected|')
P('../lean-current/HazelRefinedRatioReplay19.lean').write_text(v)
