import R39Profile
namespace Berstein.R39Guard.C5
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def profile : Profile := p true [1,1,1,1,3,3] [1,3,3,2,1,1]
end Berstein.R39Guard.C5
