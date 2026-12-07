import RootBridge

namespace Berstein.OutwardSecondRootData
open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree

def chart0 : Chart :=
  { arms := ⟨[one, one, one, three, three], [one, two, one, three, two]⟩
    leftData := (⟨(109050692442403/140737488355328), (218101384884807/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    rightData := (⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    leftShape := ⟨(5320828392325/17592186044416), (43106071074361/140737488355328)⟩
    rightShape := ⟨(61023404674213/140737488355328), (62138196339125/140737488355328)⟩
    ratioBin := ⟨(265240157170561/281474976710656), (270544960313971/281474976710656)⟩
    geometry := 6307
    bin := -3
    loType := 15
    hiType := 15
    bits := [false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false, false] }
def root0 : RootBand := ⟨chart0, ⟨(2186738308677499956303/500000000000000000000), (109336921/25000000)⟩⟩

def span : QBounds := ⟨(2186738308677499956303/500000000000000000000), (109336921/25000000)⟩
def roots : List RootBand := [root0]
end Berstein.OutwardSecondRootData
