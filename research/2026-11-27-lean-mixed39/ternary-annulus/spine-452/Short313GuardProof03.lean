import Short313GuardCases
namespace Berstein.Short313Release
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem chunkOK3 : chunk3.all guardCaseOK = true := by decide +kernel
end Berstein.Short313Release
