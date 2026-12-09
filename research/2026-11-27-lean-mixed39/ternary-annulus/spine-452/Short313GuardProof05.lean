import Short313GuardCases
namespace Berstein.Short313Release
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem chunkOK5 : chunk5.all guardCaseOK = true := by decide +kernel
end Berstein.Short313Release
