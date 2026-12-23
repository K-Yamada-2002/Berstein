from pathlib import Path
import sys
p=sys.argv[1];P=p.capitalize()
out=[*(f'import {P}GuardKernel{i}' for i in range(5)),
     'namespace Berstein.GuardCases','open Berstein.Splice20',
     "set_option maxRecDepth 6000",
     f'theorem {p}_guard_kernel : totalReplay {p} (fixtureLookup {p}Cases) = true := by',
     '  unfold totalReplay',
     f'  refine Bool.and_eq_true_iff.mpr ⟨{p}_kernel_bulk, List.all_eq_true.mpr ?_⟩',
     '  intro i hi',
     '  obtain ⟨h1,h2⟩ := List.mem_filter.mp hi',
     '  have hlt := List.mem_range.mp h1',
     '  have hne : i ≠ 20 := by simpa using h2',
     '  have cases : '+ ' ∨ '.join(f'i = {j}' for j in range(41))+' := by omega',
     '  rcases cases with '+' | '.join(['rfl']*41)]
for i in range(41):
    if i==20:
        out+=['  · contradiction']
    else:
        k=i-20
        tag=f'm{-k}' if k<0 else f'p{k}'
        out+=[f'  · have eq : (({i} : ℕ) : Int) - 20 = {k} := by decide',
              f'    rw [eq]; exact {p}_kernel_{tag}']
out+=[f'#print axioms {p}_guard_kernel','end Berstein.GuardCases','']
Path(f'{P}GuardKernel.lean').write_text('\n'.join(out))
