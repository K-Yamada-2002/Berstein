import B19SharpBase
namespace Berstein.B19Sharp
set_option maxHeartbeats 0
set_option maxRecDepth 9000
def fw := "LRLR.LRL..R.LRL.R.LRL.R....................RRLR..L.RLR.L.RLR.L..RL.R.L..RR.LRL..R..L.RRL..RR..LL..RR.L.RL.R...R.RLR.L..RRL...L.RL..R..LRL.R....................................................................."
def bw := "LRLR.LRL..R.LRL.R.LRL.R..LR.L.R..LL.RLR..L..R.LLR..LL..RR..LL.R.LR.L...L.LRL.R..LLR...R.LR..L..RLR.L...............................................................RRLR..L.RLR.L.RLR.L.........................."
theorem fwOK : validate (bulkBad false) fw = true := by decide +kernel
theorem bwOK : validate (bulkBad true) bw = true := by decide +kernel
end Berstein.B19Sharp
