import OutwardSharpArms
import TagPolynomial
namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PeriodicLabels
set_option maxRecDepth 8000
def testFloor : ℚ := 2186738308677499956303/500000000000000000000
def profile : Profile := ⟨[1,1,1,3,3], [1,2,1,3,2], [[1,3,1,3], [3,1,3,1], [2,1,3,1,2], [3,1,1,1,3,1,2,1,3], [3,1,2,1,3,1,1,1,3], [1,3,1,2,1,2,1,3,1], [3,1,2,1,2,1,3], [1,3,1,1,1,3,1,2,1,2,1,2,1,3], [3,1,1,1,3,1,2,1,2,1,2,1,3,1,1,1,3,1,2,1,2,1,2]], testFloor⟩
def inwardLabel : Label := prepend [one,two,one,two,one,two,one,three,one,one,one,two,one,three,one,one,one,three,one,two,one,two,one,two,one,three,one,one,one,three,two] ⟨[], [three,one,three,two]⟩
def commonLabel : Label := prepend [one,one,one,three,one,two,one,two,one,two,one,two,one,three,one,one,one,three,one,two,one,two,one,two] ⟨[], [one,two,one,three,one,one,one,three,one,two,one,two,one,two]⟩
def exceptionL : Word := [one,two,one,two,one,two,one,three,one,one,one,two,one,three,one,one,one,three,one,two,one,two,one,two]
def exceptionR : Word := [one,one,one,three,one,two,one,two,one,two,one,two,one,three,one,one,one,three,one,two,one,two,one,two]
noncomputable def peakCap : ℝ := 3 + val inwardLabel + val commonLabel
end Berstein.SecondGuard
