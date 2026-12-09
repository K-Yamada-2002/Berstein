import Short313GuardCases
namespace Berstein.Short313Release
set_option maxHeartbeats 0
set_option maxRecDepth 8000
theorem chunkOK2 : chunk2.all guardCaseOK = true := by decide +kernel
end Berstein.Short313Release
