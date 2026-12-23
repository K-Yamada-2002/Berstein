from pathlib import Path
t=Path('r43-delivery/R43Pad.lean').read_text()
t=t.replace('R43Profile','SevenProfile').replace('R43Guard','SevenGuard')
a=t.index('def checkAllPads');b=t.index('private theorem longest',a)
t=t[:a]+'''def checkAllPads : Bool :=
  (suffixStates p0).all (fun s =>
    !hasBan p0 (s ++ (2 :: sep64)) &&
    (!(s.isEmpty || [1].isSuffixOf s) || !hasBan p0 (s ++ (1 :: sep64))))

theorem check_all_pads : checkAllPads = true := by decide +kernel

theorem pad_one_ends_one (w : List Nat) (h : outwardPad w = 1) : [1] <:+ w := by
  unfold outwardPad at h
  split at h
  · rename_i H
    rcases Bool.or_eq_true_iff.mp H with q | q
    · exact (show [1] <:+ [2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
    · exact (show [1] <:+ [3,1,2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
  · simp at h

'''+t[b:]
a=t.index('  have same');b=t.index('\n\ntheorem nonempty',a)
t=t[:a]+'''  have rule := Bool.and_eq_true_iff.mp (List.all_eq_true.mp check_all_pads c hs.1)
  have legal : Avoids p0 (c ++ (outwardPad w :: sep64)) := by
    have cases_pad : outwardPad w = 1 ∨ outwardPad w = 2 := by
      unfold outwardPad
      split <;> simp
    rcases cases_pad with h | h
    · have test : c.isEmpty || [1].isSuffixOf c = true := by
        by_cases emp : c = []
        · simp [emp]
        · have suf : [1] <:+ c :=
            List.suffix_of_suffix_length_le (pad_one_ends_one _ h) hcw (by
              have := List.length_pos_iff.mpr emp; simp; omega)
          simp [List.isSuffixOf_iff_suffix.mpr suf]
      rw [h]
      apply (noBan_iff _ _).1
      simpa [test] using rule.2
    · rw [h]
      exact (noBan_iff _ _).1 (by simpa using rule.1)
  apply legal_extend p0 c w _ ⟨hcw,complete⟩ hw legal
  simp [p0]
'''+t[b:]
a=t.index('theorem nonempty_bans')
t=t[:a]+Path('R39Pad.lean').read_text()[Path('R39Pad.lean').read_text().index('theorem bans_eq'):]
t=t.replace('rfl | rfl | rfl <;>','rfl | rfl <;>').replace('end Berstein.R39Guard','end Berstein.SevenGuard')
Path('SevenPad.lean').write_text(t)
u=Path('R39Ready.lean').read_text().replace('R39','Seven').replace('c4 | c5\n','c4 | c5 | c6 | c7\n')
u=u.replace('import SevenCase5\n','import SevenCase5\nimport SevenCase6\nimport SevenCase7\n')
u=u.replace('  | .c5 => C5.profile','  | .c5 => C5.profile\n  | .c6 => C6.profile\n  | .c7 => C7.profile')
start=u.index('  · exact',u.index('C4.noncentral'))
end=u.index('#print axioms readyOf',start)
last=u[start:end]
u=u[:end]+last.replace('C5','C6')+last.replace('C5','C7')+u[end:]
Path('SevenReady.lean').write_text(u)
