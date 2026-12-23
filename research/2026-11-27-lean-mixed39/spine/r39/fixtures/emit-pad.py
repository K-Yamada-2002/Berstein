from pathlib import Path
t=Path('r43-delivery/R43Pad.lean').read_text()
t=t.replace('import R43Profile','import R39Profile').replace('namespace Berstein.R43Guard','namespace Berstein.R39Guard').replace('end Berstein.R43Guard','end Berstein.R39Guard')
a=t.index('theorem pad_states');b=t.index('private theorem longest',a)
t=t[:a]+'''theorem old_pad_eq (s : List Nat) :
    outwardPad s = if [2,1,3,1].isSuffixOf s then 1 else 2 := by
  unfold outwardPad
  by_cases h : [2,1,3,1].isSuffixOf s = true
  · simp [h]
  · have hn : [3,1,2,1,3,1].isSuffixOf s ≠ true := by
      intro H
      apply h
      have hs : [2,1,3,1] <:+ [3,1,2,1,3,1] := ⟨[3,1],rfl⟩
      exact List.isSuffixOf_iff_suffix.mpr (hs.trans (List.isSuffixOf_iff_suffix.mp H))
    have h1 : [2,1,3,1].isSuffixOf s = false := Bool.eq_false_iff.mpr h
    have h2 : [3,1,2,1,3,1].isSuffixOf s = false := Bool.eq_false_iff.mpr hn
    simp [h1,h2]

'''+t[b:]
t=t.replace('  have extra : [3,1,2,1,3,1] ∈ suffixStates p0 := by decide +kernel\n','')
t=t.replace('simp [outwardPad,same _ short,same _ extra]','rw [old_pad_eq,old_pad_eq,same _ short]')
t=t.replace('theorem nonempty_bans (l r : List Nat) : ∀ b ∈ (p l r).bans, b ≠ [] := by simp [p,p0]',
'''theorem bans_eq (low : Bool) (l r : List Nat) : (p low l r).bans = p0.bans := by
  cases low <;> rfl

theorem avoids_same (low : Bool) (l r w : List Nat) : Avoids (p low l r) w ↔ Avoids p0 w := by
  unfold Avoids
  rw [bans_eq]

theorem nonempty_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b ≠ [] := by
  rw [bans_eq]
  simp [p0]''')
t=t.replace('theorem non_two_bans (l r : List Nat) : ∀ b ∈ (p l r).bans, b.any','theorem non_two_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b.any')
t=t.replace('simp [p,p0] at h','rw [bans_eq] at h\n  simp [p0] at h').replace('rfl | rfl | rfl | rfl | rfl <;> decide +kernel','rfl | rfl | rfl <;> decide +kernel')
t=t.replace('theorem short_bans (l r : List Nat) : ∀ b ∈ (p l r).bans, b.length ≤ sep64.length := by simp [p,p0,sep64]',
'''theorem short_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b.length ≤ sep64.length := by
  rw [bans_eq]
  simp [p0,sep64]''')
t=t.replace('theorem cap_gt_two (l r : List Nat) : (2 : ℝ) < ((p l r).cap : ℝ) := by norm_num [p,p0]',
'''theorem cap_gt_two (low : Bool) (l r : List Nat) : (2 : ℝ) < ((p low l r).cap : ℝ) := by
  cases low <;> norm_num [p,p0,p1]''')
t=t.replace('theorem pad_legal (l r w : List Nat) (hw : Avoids (p l r) w) :\n    Avoids (p l r) (w ++ (outwardPad w :: sep64)) :=\n  outward_one_side w hw',
'''theorem pad_legal (low : Bool) (l r w : List Nat) (hw : Avoids (p low l r) w) :
    Avoids (p low l r) (w ++ (outwardPad w :: sep64)) :=
  (avoids_same _ _ _ _).2 (outward_one_side w ((avoids_same _ _ _ _).1 hw))''')
Path('R39Pad.lean').write_text(t)
lines=['import R39Pad']+[f'import R39Case{i}' for i in range(6)]
lines += ['namespace Berstein.R39Guard',
  'open Berstein.GuardCases Berstein.GuardedFamily',
  'inductive Kind where | c0 | c1 | c2 | c3 | c4 | c5',
  'def profileOf : Kind → Profile']
for i in range(6):lines.append(f'  | .c{i} => C{i}.profile')
lines+=['theorem readyOf (k : Kind) : Ready (profileOf k) := by','  cases k']
for i in range(6):lines += ['  · exact ⟨nonempty_bans _ _ _, non_two_bans _ _ _, short_bans _ _ _, by decide +kernel,',
                             f'      by decide +kernel, cap_gt_two _ _ _, pad_legal _ _ _, C{i}.noncentral⟩']
lines+=['#print axioms readyOf','end Berstein.R39Guard']
Path('R39Ready.lean').write_text('\n'.join(lines)+'\n')
