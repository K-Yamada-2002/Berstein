import SevenProfile
namespace Berstein.SevenGuard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def profile : Profile := p false [1,2,3] [1,3,3]
end Berstein.SevenGuard.C0
