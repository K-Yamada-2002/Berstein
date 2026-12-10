import B19Conditional
namespace Berstein.B19Guard
open Berstein.DirectChart Berstein.GuardTree Berstein.TernaryAnnulus.WideRoot
def releaseChart : Chart :=
  { arms := ⟨[one, one, one, three, three], [one, two, one, three, two]⟩
    leftData := (⟨(109050692442403/140737488355328), (218101384884807/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    rightData := (⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    leftShape := ⟨(5320828392325/17592186044416), (43106071074361/140737488355328)⟩
    rightShape := ⟨(61023404674213/140737488355328), (62138196339125/140737488355328)⟩
    ratioBin := ⟨(265240157170561/281474976710656), (270544960313971/281474976710656)⟩
    geometry := 8489
    bin := -3
    loType := 14
    hiType := 15
    bits := [false, false, false, false, false, false, false, false, false, false, false, false, false, false, true, true, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false, false] }
def releaseEntry : WideGraft := ⟨⟨releaseChart, ⟨(4373473241263/1000000000000), (109336921/25000000)⟩⟩, [14, 15]⟩
end Berstein.B19Guard
