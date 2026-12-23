"""Project only the definitions needed to check the all-scale formula identities.
Expressions, seed arms and semantic equations are copied from their original sources.
No choice of a numeric row or continuation is taken from this projection."""
from pathlib import Path
import sys
d=Path(__file__).resolve().parent
prev=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else d.parent/'ternary-annulus'
def part(file,a,b):
 s=(prev/(file+'.lean')).read_text()
 s=s[s.index(a):]
 return s[:s.index(b)]+'\n'
core=part('TernaryAnnulus','noncomputable def p','theorem')
expr=part('TernaryAnnulusExpr','inductive ScaleExpr','def enclose')
rows=part('TernaryAnnulusActualWords','structure RealSeedArm','def seedArmAccept')
formula=part('TernaryAnnulusCoeffs','def formula','def compatible')
inp=part('TernaryAnnulusPrefixes','noncomputable def coefficientInput','/--')
gain=part('TernaryAnnulusScaled','noncomputable def armV','/--')
den=part('TernaryAnnulusDenCore','noncomputable def physicalDen','theorem physicalDen_pos')
base=(d/'AnnulusFormulaLink.lean').read_text()
pro='''import TernaryGraphLift
namespace Berstein.TernaryAnnulus
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
set_option maxRecDepth 12000
'''
view=pro+core+expr+'end ScaleExpr\n'+den+'namespace Bands\n'+rows+formula+inp+gain+'end Bands\nend Berstein.TernaryAnnulus\n'
s=base[base.index('namespace Berstein.TernaryAnnulus'):]
s=s.replace('open HallRay.ContinuedFraction Berstein.GuardTree','open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases')
s=s.replace('noncomputable def uAt (i : Nat) : ℝ := value 0 (chosenTail i)\nnoncomputable def xAt (i : Nat) : ℝ := tailMap (seedTailAt i) (uAt i)','''noncomputable def uAt (U : Nat → Nat → PartialQuotient) (i : Nat) : ℝ := value 0 (U i)
noncomputable def xAt (U : Nat → Nat → PartialQuotient) (i : Nat) : ℝ :=
  tailMap (seedTailAt i) (uAt U i)
variable {chosenTail : Nat → Nat → PartialQuotient}''')
s=s.replace('uAt i','uAt chosenTail i').replace('xAt i','xAt chosenTail i')
(d/'AnnulusFormulaAudit.lean').write_text(view+s)
