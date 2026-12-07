import SevenProfile
namespace Berstein.SevenGuard.C1
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def profile : Profile := p false [1,2,1,2] [1,2,1,2]
end Berstein.SevenGuard.C1
