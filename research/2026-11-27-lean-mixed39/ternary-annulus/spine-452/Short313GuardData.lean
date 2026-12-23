import Short313GuardProof00
import Short313GuardProof01
import Short313GuardProof02
import Short313GuardProof03
import Short313GuardProof04
import Short313GuardProof05
import Short313GuardProof06
import Short313GuardProof07
import Short313GuardProof08
import Short313GuardProof09
import Short313GuardProof10

namespace Berstein.Short313Release
open Berstein.Short313Guard
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem allGuardCasesOK : guardCases.all guardCaseOK = true := by
  simp only [guardCases,List.all_append,Bool.and_true,chunkOK0,chunkOK1,chunkOK2,chunkOK3,chunkOK4,chunkOK5,chunkOK6,chunkOK7,chunkOK8,chunkOK9,chunkOK10]

theorem guardReady (c : GuardCase) (mem : c ∈ guardCases) :
    Berstein.GuardedFamily.Ready (profile c.left c.right) := by
  have h := List.all_eq_true.mp allGuardCasesOK c mem
  simp only [guardCaseOK,Bool.and_eq_true,decide_eq_true_eq] at h
  exact readyOf h.1.1.1.1 h.1.1.1.2 h.1.1.2 h.1.2 h.2

structure Item where
  graft : Berstein.TernaryAnnulus.WideRoot.WideGraft
  caseIndex : Nat

def items : List Item := [
  ⟨Berstein.Short313Roots.wide125,40⟩,
  ⟨Berstein.Short313Roots.wide124,39⟩,
  ⟨Berstein.Short313Roots.wide123,38⟩,
  ⟨Berstein.Short313Roots.wide122,37⟩,
  ⟨Berstein.Short313Roots.wide121,38⟩,
  ⟨Berstein.Short313Roots.wide120,37⟩,
  ⟨Berstein.Short313Roots.wide119,34⟩,
  ⟨Berstein.Short313Roots.wide118,34⟩,
  ⟨Berstein.Short313Roots.wide117,34⟩,
  ⟨Berstein.Short313Roots.wide116,34⟩,
  ⟨Berstein.Short313Roots.wide115,35⟩,
  ⟨Berstein.Short313Roots.wide114,34⟩,
  ⟨Berstein.Short313Roots.wide113,34⟩,
  ⟨Berstein.Short313Roots.wide112,34⟩,
  ⟨Berstein.Short313Roots.wide111,34⟩,
  ⟨Berstein.Short313Roots.wide110,36⟩,
  ⟨Berstein.Short313Roots.wide109,34⟩,
  ⟨Berstein.Short313Roots.wide108,32⟩,
  ⟨Berstein.Short313Roots.wide107,34⟩,
  ⟨Berstein.Short313Roots.wide106,35⟩,
  ⟨Berstein.Short313Roots.wide105,34⟩,
  ⟨Berstein.Short313Roots.wide104,32⟩,
  ⟨Berstein.Short313Roots.wide103,31⟩,
  ⟨Berstein.Short313Roots.wide102,32⟩,
  ⟨Berstein.Short313Roots.wide101,34⟩,
  ⟨Berstein.Short313Roots.wide100,32⟩,
  ⟨Berstein.Short313Roots.wide99,33⟩,
  ⟨Berstein.Short313Roots.wide98,32⟩,
  ⟨Berstein.Short313Roots.wide97,29⟩,
  ⟨Berstein.Short313Roots.wide96,32⟩,
  ⟨Berstein.Short313Roots.wide95,26⟩,
  ⟨Berstein.Short313Roots.wide94,31⟩,
  ⟨Berstein.Short313Roots.wide93,32⟩,
  ⟨Berstein.Short313Roots.wide92,26⟩,
  ⟨Berstein.Short313Roots.wide91,32⟩,
  ⟨Berstein.Short313Roots.wide90,31⟩,
  ⟨Berstein.Short313Roots.wide89,29⟩,
  ⟨Berstein.Short313Roots.wide88,30⟩,
  ⟨Berstein.Short313Roots.wide87,29⟩,
  ⟨Berstein.Short313Roots.wide86,29⟩,
  ⟨Berstein.Short313Roots.wide85,29⟩,
  ⟨Berstein.Short313Roots.wide84,29⟩,
  ⟨Berstein.Short313Roots.wide83,26⟩,
  ⟨Berstein.Short313Roots.wide82,29⟩,
  ⟨Berstein.Short313Roots.wide81,29⟩,
  ⟨Berstein.Short313Roots.wide80,28⟩,
  ⟨Berstein.Short313Roots.wide79,27⟩,
  ⟨Berstein.Short313Roots.wide78,26⟩,
  ⟨Berstein.Short313Roots.wide77,26⟩,
  ⟨Berstein.Short313Roots.wide76,26⟩,
  ⟨Berstein.Short313Roots.wide75,24⟩,
  ⟨Berstein.Short313Roots.wide74,25⟩,
  ⟨Berstein.Short313Roots.wide73,24⟩,
  ⟨Berstein.Short313Roots.wide72,24⟩,
  ⟨Berstein.Short313Roots.wide71,24⟩,
  ⟨Berstein.Short313Roots.wide70,20⟩,
  ⟨Berstein.Short313Roots.wide69,24⟩,
  ⟨Berstein.Short313Roots.wide68,20⟩,
  ⟨Berstein.Short313Roots.wide67,24⟩,
  ⟨Berstein.Short313Roots.wide66,23⟩,
  ⟨Berstein.Short313Roots.wide65,20⟩,
  ⟨Berstein.Short313Roots.wide64,22⟩,
  ⟨Berstein.Short313Roots.wide63,20⟩,
  ⟨Berstein.Short313Roots.wide62,21⟩,
  ⟨Berstein.Short313Roots.wide61,20⟩,
  ⟨Berstein.Short313Roots.wide60,19⟩,
  ⟨Berstein.Short313Roots.wide59,16⟩,
  ⟨Berstein.Short313Roots.wide58,16⟩,
  ⟨Berstein.Short313Roots.wide57,16⟩,
  ⟨Berstein.Short313Roots.wide56,17⟩,
  ⟨Berstein.Short313Roots.wide55,17⟩,
  ⟨Berstein.Short313Roots.wide54,17⟩,
  ⟨Berstein.Short313Roots.wide53,18⟩,
  ⟨Berstein.Short313Roots.wide52,17⟩,
  ⟨Berstein.Short313Roots.wide51,16⟩,
  ⟨Berstein.Short313Roots.wide50,12⟩,
  ⟨Berstein.Short313Roots.wide49,15⟩,
  ⟨Berstein.Short313Roots.wide48,12⟩,
  ⟨Berstein.Short313Roots.wide47,12⟩,
  ⟨Berstein.Short313Roots.wide46,14⟩,
  ⟨Berstein.Short313Roots.wide45,12⟩,
  ⟨Berstein.Short313Roots.wide44,14⟩,
  ⟨Berstein.Short313Roots.wide43,12⟩,
  ⟨Berstein.Short313Roots.wide42,11⟩,
  ⟨Berstein.Short313Roots.wide41,13⟩,
  ⟨Berstein.Short313Roots.wide40,11⟩,
  ⟨Berstein.Short313Roots.wide39,12⟩,
  ⟨Berstein.Short313Roots.wide38,10⟩,
  ⟨Berstein.Short313Roots.wide37,12⟩,
  ⟨Berstein.Short313Roots.wide36,10⟩,
  ⟨Berstein.Short313Roots.wide35,12⟩,
  ⟨Berstein.Short313Roots.wide34,11⟩,
  ⟨Berstein.Short313Roots.wide33,10⟩,
  ⟨Berstein.Short313Roots.wide32,11⟩,
  ⟨Berstein.Short313Roots.wide31,10⟩,
  ⟨Berstein.Short313Roots.wide30,11⟩,
  ⟨Berstein.Short313Roots.wide29,7⟩,
  ⟨Berstein.Short313Roots.wide28,10⟩,
  ⟨Berstein.Short313Roots.wide27,7⟩,
  ⟨Berstein.Short313Roots.wide26,7⟩,
  ⟨Berstein.Short313Roots.wide25,9⟩,
  ⟨Berstein.Short313Roots.wide24,7⟩,
  ⟨Berstein.Short313Roots.wide23,7⟩,
  ⟨Berstein.Short313Roots.wide22,8⟩,
  ⟨Berstein.Short313Roots.wide21,7⟩,
  ⟨Berstein.Short313Roots.wide20,7⟩,
  ⟨Berstein.Short313Roots.wide19,5⟩,
  ⟨Berstein.Short313Roots.wide18,7⟩,
  ⟨Berstein.Short313Roots.wide17,5⟩,
  ⟨Berstein.Short313Roots.wide16,7⟩,
  ⟨Berstein.Short313Roots.wide15,8⟩,
  ⟨Berstein.Short313Roots.wide14,7⟩,
  ⟨Berstein.Short313Roots.wide13,8⟩,
  ⟨Berstein.Short313Roots.wide12,7⟩,
  ⟨Berstein.Short313Roots.wide11,5⟩,
  ⟨Berstein.Short313Roots.wide10,6⟩,
  ⟨Berstein.Short313Roots.wide9,5⟩,
  ⟨Berstein.Short313Roots.wide8,5⟩,
  ⟨Berstein.Short313Roots.wide7,5⟩,
  ⟨Berstein.Short313Roots.wide6,5⟩,
  ⟨Berstein.Short313Roots.wide5,5⟩,
  ⟨Berstein.Short313Roots.wide4,4⟩,
  ⟨Berstein.Short313Roots.wide3,3⟩,
  ⟨Berstein.Short313Roots.wide2,2⟩,
  ⟨Berstein.Short313Roots.wide1,1⟩,
  ⟨Berstein.Short313Roots.wide0,0⟩
]
#print axioms guardReady
end Berstein.Short313Release
