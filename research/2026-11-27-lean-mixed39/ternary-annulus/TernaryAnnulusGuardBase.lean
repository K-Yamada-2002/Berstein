import DirectionalGuard
namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
def profile : Profile := ⟨[1,2,1,2],[1,3,1,1],[[3,1,3,1,3],[1,3,1,3,1],[3,1,2,1,3]],451/100⟩
end Berstein.TernaryAnnulus.Guard
