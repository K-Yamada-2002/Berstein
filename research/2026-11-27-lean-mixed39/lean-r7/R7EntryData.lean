import DirectChart

/-!
Literal dyadic fixtures extracted from the pinned R7 release. They are inputs
to the kernel-checked DirectChart computation, not asserted comparisons.
-/
namespace Berstein.R7Entry
open Berstein.DirectChart Berstein.GuardTree

def root : Chart :=
  { arms := ⟨[one, one, one, three, three], [one, two, one, three, two]⟩
    leftData := (⟨(109050692442403/140737488355328), (218101384884807/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    rightData := (⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    leftShape := ⟨(5320828392325/17592186044416), (43106071074361/140737488355328)⟩
    rightShape := ⟨(61023404674213/140737488355328), (62138196339125/140737488355328)⟩
    ratioBin := ⟨(265240157170561/281474976710656), (270544960313971/281474976710656)⟩
    geometry := 2067
    bin := -3
    loType := 2
    hiType := 27
    bits := [false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false, false] }

def child0 : Chart :=
  { arms := ⟨[one, one, one, three, three], [one, two, one, three, two, one]⟩
    leftData := (⟨(109050692442403/140737488355328), (218101384884807/281474976710656)⟩, ⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩)
    rightData := (⟨(19324597407303/70368744177664), (77298389629213/281474976710656)⟩, ⟨(222038717379995/281474976710656), (55509679344999/70368744177664)⟩)
    leftShape := ⟨(5320828392325/17592186044416), (43106071074361/140737488355328)⟩
    rightShape := ⟨(12203927160119/17592186044416), (206115331599971/281474976710656)⟩
    ratioBin := ⟨(80836031949615/140737488355328), (164905505177213/281474976710656)⟩
    geometry := 2068
    bin := -28
    loType := 2
    hiType := 30
    bits := [false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false] }

def child1 : Chart :=
  { arms := ⟨[one, one, one, three, three, two], [one, two, one, three, two, two]⟩
    leftData := (⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩, ⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩)
    rightData := (⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩, ⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩)
    leftShape := ⟨(61023404674213/140737488355328), (62138196339125/140737488355328)⟩
    rightShape := ⟨(115286852670777/281474976710656), (119313310435879/281474976710656)⟩
    ratioBin := ⟨1, (287104476244869/281474976710656)⟩
    geometry := 1070
    bin := 0
    loType := 4
    hiType := 29
    bits := [false, false, false, false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false] }

def child2 : Chart :=
  { arms := ⟨[one, one, one, three, three, two], [one, two, one, three, two, three]⟩
    leftData := (⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩, ⟨(55207667254215/70368744177664), (220830669016861/281474976710656)⟩)
    rightData := (⟨(4660364724297/17592186044416), (74565835588753/281474976710656)⟩, ⟨(109050692442403/140737488355328), (218101384884807/281474976710656)⟩)
    leftShape := ⟨(61023404674213/140737488355328), (62138196339125/140737488355328)⟩
    rightShape := ⟨(20447004832309/70368744177664), (83794143574689/281474976710656)⟩
    ratioBin := ⟨(74679998374785/140737488355328), (9521699792785/17592186044416)⟩
    geometry := 1084
    bin := -32
    loType := 1
    hiType := 28
    bits := [false, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, true, false, false, false] }

def children : List Chart := [child0, child1, child2]
end Berstein.R7Entry
