import RootBridge

namespace Berstein.R46RootData
open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree

def chart0 : Chart :=
  { arms := ⟨[one, one, one, three, two, one], [one, two, one, three, three, one]⟩
    leftData := (⟨(19324597407303/70368744177664), (77298389629213/281474976710656)⟩, ⟨(222038717379995/281474976710656), (55509679344999/70368744177664)⟩)
    rightData := (⟨(40894009665901/140737488355328), (81788019331803/281474976710656)⟩, ⟨(222038717379995/281474976710656), (55509679344999/70368744177664)⟩)
    leftShape := ⟨(12203927160119/17592186044416), (206115331599971/281474976710656)⟩
    rightShape := ⟨(13151679867/17179869184), (218101384886355/281474976710656)⟩
    ratioBin := ⟨(84106452307243/281474976710656), (85788581353387/281474976710656)⟩
    geometry := 1352
    bin := -61
    loType := 17
    hiType := 30
    bits := [false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false] }
def root0 : RootBand := ⟨chart0, ⟨(218683839403/50000000000), (437373/100000)⟩⟩

def span : QBounds := ⟨(218683839403/50000000000), (437373/100000)⟩
def roots : List RootBand := [root0]
end Berstein.R46RootData
