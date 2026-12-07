import TernaryAnnulusCoeffs
import PeriodicLabels

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.CFPrefixBounds
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def prefixWords : Array Word := #[
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three],
[one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two],
[three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one],
[three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three],
[three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one],
[one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three,one,two,one,two,one,three,one,three,two,three,one,three]
]
def greedyWord (i : Nat) : Word := prefixWords[i]?.getD []

def boxOK (i : Nat) : Bool :=
  let E := enclose (greedyWord i) unitBox
  decide ((rawInputBox (i+1)).lo ≤ E.lo ∧ E.hi ≤ (rawInputBox (i+1)).hi)
theorem boxOK_all : (List.range 76).all boxOK = true := by decide +kernel

theorem rootBox : (rawInputBox 0).mem (Real.sqrt 13) := by
  let l : ℚ := (rawInputBox 0).lo
  let h : ℚ := (rawInputBox 0).hi
  have ll : 0 ≤ l := by decide +kernel
  have H : 0 ≤ h := by decide +kernel
  have L : l^2 ≤ 13 := by decide +kernel
  have U : 13 ≤ h^2 := by decide +kernel
  have l' : (0 : ℝ) ≤ l := by exact_mod_cast ll
  have h' : (0 : ℝ) ≤ h := by exact_mod_cast H
  have L' : (l : ℝ)^2 ≤ 13 := by exact_mod_cast L
  have U' : 13 ≤ (h : ℝ)^2 := by exact_mod_cast U
  change (l : ℝ) ≤ Real.sqrt 13 ∧ Real.sqrt 13 ≤ (h : ℝ)
  constructor
  · by_contra! e
    have P := mul_pos (sub_pos.mpr e) (show 0 < (l : ℝ)+Real.sqrt 13 by linarith [sqrt13_bounds.1])
    nlinarith only [P,L',sqrt13_sq]
  · by_contra! e
    have P := mul_pos (sub_pos.mpr e) (show 0 < Real.sqrt 13+(h : ℝ) by linarith [sqrt13_bounds.1])
    nlinarith only [P,U',sqrt13_sq]

noncomputable def coefficientInput (u : Nat → Nat → PartialQuotient) : Nat → ℝ
  | 0 => Real.sqrt 13
  | i+1 => if i < 76 then value 0 (u i) else 0

/-- The 76 raw-tail intervals hold for any continuations of the checked
finite words. The extremal-tail and context semantics remain separate. -/
theorem prefix_coefficientInput_sound (u : Nat → Nat → PartialQuotient)
    (prefOK : ∀ i < 76, pref (u i) (greedyWord i).length = greedyWord i) :
    ∀ i, (rawInputBox i).mem (coefficientInput u i) := by
  intro i
  cases i with
  | zero => exact rootBox
  | succ i =>
    by_cases hi : i < 76
    · have bc := List.all_eq_true.mp boxOK_all i (List.mem_range.mpr hi)
      have H := of_decide_eq_true bc
      have E := value_sound (u i) (greedyWord i).length unitBox (by decide +kernel)
        (by simpa [QBounds.mem,unitBox,Set.mem_Icc] using value_zero_mem_Icc (fun k => u i ((greedyWord i).length+k)))
      change (enclose (pref (u i) (greedyWord i).length) unitBox).mem _ at E
      rw [prefOK i hi] at E
      simp only [coefficientInput, if_pos hi]
      exact ⟨(by exact_mod_cast H.1 : ((rawInputBox (i+1)).lo : ℝ) ≤ (enclose (greedyWord i) unitBox).lo).trans E.1,
        E.2.trans (by exact_mod_cast H.2 : ((enclose (greedyWord i) unitBox).hi : ℝ) ≤ (rawInputBox (i+1)).hi)⟩
    · have rawsize : rawInput.size = 77 := by decide +kernel
      have n : rawInput.size ≤ i+1 := by omega
      have R := Array.getElem?_eq_none (xs := rawInput) n
      simp [coefficientInput,hi,rawInputBox,R,QBounds.mem]

#print axioms prefix_coefficientInput_sound
end Berstein.TernaryAnnulus.Bands
