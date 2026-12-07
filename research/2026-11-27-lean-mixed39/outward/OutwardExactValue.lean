import OutwardCombined

namespace Berstein.OutwardGuard

theorem larger_eq_radicals : largerException =
    1345911311/615483554 - Real.sqrt 10/446326 + 6*Real.sqrt 252590/1379 := by
  obtain ⟨z,w,hz,zz,hw,ww,eq⟩ := larger_exact
  have ez : z = Real.sqrt 10 := by rw [← zz, Real.sqrt_sq hz.le]
  have ew : w = Real.sqrt 252590 := by rw [← ww, Real.sqrt_sq hw.le]
  simpa only [ez,ew] using eq

#print axioms larger_eq_radicals
end Berstein.OutwardGuard
