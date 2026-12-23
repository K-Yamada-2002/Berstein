"""Reuse the checked numerical successor derivation and expose its move witness.
Input: original #40 TernaryGraphStep.lean and SparseGrouped.lean.
"""
from pathlib import Path
import sys
s,g=map(lambda x:Path(x).read_text(),sys.argv[1:])
s=s[s.index('theorem next_of_vertex'):s.index('/-- The word-pair geometry')]
g=g[g.index('theorem next_of_grouped'):g.index('theorem spectra_of_grouped_graph')]
condition='Extends s.arms t.arms ∧ totalLength s.arms < totalLength t.arms ∧ x ∈ t.target'
assert s.count(condition)==g.count(condition)==1
s=s.replace('theorem next_of_vertex','theorem vertex_with_moves').replace(condition,condition+' ∧ MoveTrace s t')
s=s.replace('refine ⟨t,⟨List.prefix_append _ _,List.prefix_append _ _⟩,?_,?_⟩',
            'refine ⟨t,⟨List.prefix_append _ _,List.prefix_append _ _⟩,?_,?_,?_⟩')
s += '''  · exact ⟨e,f,hel',her',el0',er0',rfl,rfl,rfl,rfl⟩

'''
g=g.replace('theorem next_of_grouped','theorem grouped_with_moves').replace(condition,condition+' ∧ MoveTrace s t')
g=g.replace('exact next_of_vertex','exact vertex_with_moves')
g=g.replace('(checks : checkGeometry ', '(checks : SparseGrouped.checkGeometry ').replace(':= checkGeometry_cell', ':= SparseGrouped.checkGeometry_cell')
print('''import SparseGrouped
import FixedExceptionAtlas

namespace Berstein.FixedExceptionSuffix
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.SparseGraph
open Berstein.TernaryGraphLift Berstein.SemanticAtlas Berstein.SparseGrouped
open Berstein.PrefixPath Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
open Berstein.Mixed39.Grouped
variable {I : Input} {p : Profile} {M : Model I p} {alive : ByteArray}

/-- The words and side indices of a child come from two actual moves
in the successor table, not arbitrary prefix extensions. -/
def MoveTrace (s t : RealRow I M alive) : Prop :=
  ∃ e f : Nat, e < (side I s.li).transitions.size ∧ f < (side I s.ri).transitions.size ∧
    0 ≤ (move I s.li e).state ∧ 0 ≤ (move I s.ri f).state ∧
    t.li = (move I s.li e).state.toNat ∧ t.ri = (move I s.ri f).state.toNat ∧
    t.left = s.left ++ M.ext e ∧ t.right = s.right ++ M.ext f
''')
# The archived derivations are reused without changing numerical checks.
print(s.strip());print();print(g.strip());print()
print('''#print axioms vertex_with_moves
#print axioms grouped_with_moves
end Berstein.FixedExceptionSuffix''')
