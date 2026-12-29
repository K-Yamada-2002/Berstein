import HazelChosenPath19
import HazelBranchWidth19
import HazelLongTerminal19
import HazelPhysicalCut19

/-! The necessary width test must refer to the actual selected donor,
not a second existential witness for the same covered coordinate.
Both the bounded short moves and long terminal-only moves are handled. -/
namespace Berstein.HazelChosenWidth19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelRankPilot
open Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelChosenPath19
open Berstein.HazelFlagCensus19 Berstein.HazelCutSafety19
open Berstein.HazelMarkedWords35 Berstein.HazelPhysicalCut19

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

noncomputable def focusRatio (r : ℝ) (side : Bool) : ℝ :=
  if side then r else 1/r

/-- The physical width of the chosen focus divided by the other width
is exactly the appropriate orientation of the canonical child ratio. -/
theorem canonical_focus_eq {r u v R : ℝ} {k : Int}
    (hr : 0<r) (hu : 0<u) (hv : 0<v)
    (hR : R = if k<0 then r*v/u else 1/(r*v/u))
    (side : Bool) :
    (if side then v/((1/r)*u) else u/(r*v)) =
      focusRatio R (newSide side (decide (0≤k))) := by
  rw [hR]
  by_cases hk : k<0
  · have hs : ¬ 0≤k := by omega
    cases side <;> simp [focusRatio,newSide,hk,hs] <;>
      field_simp [hr.ne',hu.ne',hv.ne']
  · have hs : 0≤k := by omega
    cases side <;> simp [focusRatio,newSide,hk,hs] <;>
      field_simp [hr.ne',hu.ne',hv.ne']

theorem focus_ratio_bounds {r : ℝ} (h : (ratioFloor:ℝ)≤r ∧ r≤1)
    (side : Bool) : (ratioFloor:ℝ)≤focusRatio r side ∧
      focusRatio r side≤1/(ratioFloor:ℝ) := by
  have hc : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hc1 : (ratioFloor:ℝ)≤1 := by exact_mod_cast ratio_floor_le_one
  have hr := hc.trans_le h.1
  have h1 : (1:ℝ)≤1/(ratioFloor:ℝ) := by
    apply (le_div_iff₀ hc).mpr
    simpa using hc1
  cases side
  · simp only [focusRatio,Bool.false_eq_true,if_false]
    refine ⟨hc1.trans ?_,?_⟩
    · apply (le_div_iff₀ hr).mpr
      simpa using h.2
    · exact div_le_div_of_nonneg_left (by norm_num) hc h.1
  · exact ⟨h.1,h.2.trans h1⟩

theorem internal_active_of_actual {m : Move} {k i j : Nat}
    (hk : 0<k) (hk' : k<m.word.length)
    (hmon : monitored m.dst=true)
    (hw : walk m.src (m.word.take k)=some i)
    (ha : ActiveWord i (m.word.drop k) j) :
    internalActive m k=some (i,m.word.drop k) := by
  simp [internalActive,hk,hk',hmon,hw,ha.scanned]

/-- Long terminal moves still leave a suffix belonging to the
exhaustive one/two-digit table, including a restricted destination. -/
theorem long_actual_suffix {bounds : WidthBounds} (hc : longWidthCheck bounds=true)
    {m : Move} {k i j b : Nat}
    (hi : i<34) (hk : 0<k) (hk' : k<m.word.length)
    (hmon : monitored m.dst=true) (hb : b<42)
    (hleg : legal m.src m.word m.dst=true)
    (ht : terminalSafe m.src m.word=true)
    (hw : walk m.src (m.word.take k)=some i)
    (ha : ActiveWord i (m.word.drop k) j)
    {r : ℝ} (hr : r≤1/(ratioFloor:ℝ)) :
    r ≤ (bounds m.dst b i (m.word.drop k):ℝ) := by
  have hlen := terminal_safe_sound ht hk hk' hw ha
  have hpos : 0<(m.word.drop k).length := by simp only [List.length_drop]; omega
  have hgood : goodDigits (m.word.drop k) := fun d hd =>
    legal_good_digits hleg d (List.mem_of_mem_drop hd)
  have hwords := wordsExact_complete hgood
  have hmem : m.word.drop k∈wordsExact 1 ++ wordsExact 2 := by
    have hcases : (m.word.drop k).length=1 ∨ (m.word.drop k).length=2 := by omega
    rcases hcases with h|h
    · rw [h] at hwords
      exact List.mem_append_left _ hwords
    · rw [h] at hwords
      exact List.mem_append_right _ hwords
  have hwalk : walk m.src m.word=some j := by
    calc
      walk m.src m.word = walk m.src (m.word.take k ++ m.word.drop k) := by rw [List.take_append_drop]
      _ = some j := by rw [walk_append,hw]; simpa using ha.walked
  have hdst : m.dst∈j::sides[j]!.restrictTo.toList := by
    unfold legal at hleg
    rw [hwalk] at hleg
    simp only [Bool.or_eq_true,beq_iff_eq] at hleg
    rcases hleg with h|h
    · simp [h]
    · simp [h]
  exact long_ratio_bound hc hi hmem (by simp [ha.scanned]) hdst hmon hb hr

/-- The child bin lower bound is necessary once the actual oriented
ratio is bounded. This lemma also handles the zero-prefix flag. -/
theorem ratio_possible_of_focus_bound {bounds : WidthBounds}
    {c : CutCandidate} {other : Nat} {side : Bool} {bin : Int} {r : ℝ}
    (hbin : -419≤bin ∧ bin<0)
    (hr : (cut bin:ℝ)≤r ∧ r≤(cut (bin+1):ℝ))
    (hw : c.s=0 ∨ focusRatio r side ≤
      (bounds c.landing other c.origin (c.word.take c.s):ℝ)) :
    ratioPossible bounds c other side bin=true := by
  unfold ratioPossible
  rcases hw with hz|hw
  · simp [hz]
  · simp only [Bool.or_eq_true,decide_eq_true_eq]
    right
    have hpos : (0:ℝ)<cut bin := by
      exact_mod_cast cut_positive (by omega : -419≤bin ∧ bin≤419)
    cases side
    · simp only [focusRatio,Bool.false_eq_true,if_false] at *
      have H : 1/(cut (bin+1):ℝ)≤1/r :=
        div_le_div_of_nonneg_left (by norm_num) (hpos.trans_le hr.1) hr.2
      have H' := H.trans hw
      exact_mod_cast H'
    · simp only [if_true,focusRatio] at *
      exact_mod_cast hr.1.trans hw

/-- The focus and other moves are the projections of the very donor
selected by the path constructor. -/
def armMove (row : RowData) (d : TraceDonor) (side : Bool) : Move :=
  ⟨source row side,added d side,dest d side⟩

def armShape (n : Node) (side : Bool) : ℝ :=
  if side then n.b else n.a

/-- Necessary upper width bound on a nonempty active suffix that begins
strictly inside the chosen incoming hand. The short and long cases use
different checked tables, but give exactly the same canonical bound. -/
theorem chosen_internal_width (hg : geometryCheck=true)
    {bounds : WidthBounds} (hc : widthCheck bounds=true)
    (hcl : longWidthCheck bounds=true)
    {rows : Array (List (Nat × Nat))} {n m : Node} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n) (hm : Admissible rows m)
    (hchosen : ChosenRel rows n m d q k)
    (ht : terminalOk (canonicalRow rows n.id) d=true)
    (side : Bool) {start origin j : Nat}
    (hi : origin<34)
    (hstart : 0<start) (hstart' : start<(added d side).length)
    (hmon : monitored (dest d side)=true)
    (hw : walk (source (canonicalRow rows n.id) side) ((added d side).take start)=some origin)
    (ha : ActiveWord origin ((added d side).drop start) j) :
    let r := focusRatio m.ratio (newSide side (decide (0≤k)))
    0<r ∧ r≤(bounds (dest d side) (dest d (!side)) origin ((added d side).drop start):ℝ) := by
  let row := canonicalRow rows n.id
  let f := armMove row d side
  let o := armMove row d (!side)
  let r := focusRatio m.ratio (newSide side (decide (0≤k)))
  change 0<r ∧ r≤(bounds f.dst o.dst origin (f.word.drop start):ℝ)
  have hcpos : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hr := focus_ratio_bounds (precise_ratio_uniform hm) (newSide side (decide (0≤k)))
  refine ⟨hcpos.trans_le hr.1,?_⟩
  have ⟨hri,hrj⟩ := canonical_states (rows := rows) hn.1
  unfold ChosenRel at hchosen
  obtain ⟨hdi,hdj,_,_,hL,hR,_,_,_,_,hmR,_,_⟩ := hchosen
  have hfs : f.src<42 := by cases side <;> assumption
  have hos : o.src<42 := by cases side <;> assumption
  have hfd : f.dst<42 := by cases side <;> assumption
  have hod : o.dst<42 := by cases side <;> assumption
  have hfl : legal f.src f.word f.dst=true := by cases side <;> assumption
  have hol : legal o.src o.word o.dst=true := by cases side <;> assumption
  by_cases hshort : d.left.length+d.right.length≤8
  · have hfm : f∈reachMoves := reach_moves_complete hfs hfl (by
      change (added d side).length≤8
      cases side <;> simp [added] <;> omega)
    have hom : o∈reachMoves := reach_moves_complete hos hol (by
      change (added d (!side)).length≤8
      cases side <;> simp [added] <;> omega)
    have hlen : f.word.length+o.word.length≤8 := by
      change (added d side).length+(added d (!side)).length≤8
      cases side <;> simp [added] <;> omega
    have hfshape : Encl sides[f.src]!.shape (armShape n side) := by
      cases side
      · exact hn.2.1.1
      · exact hn.2.1.2.1
    have hoshape : Encl sides[o.src]!.shape (armShape n (!side)) := by
      cases side
      · exact hn.2.1.2.1
      · exact hn.2.1.1
    have hmatch : internalActive f start=some (origin,f.word.drop start) :=
      internal_active_of_actual hstart hstart' hmon hw ha
    let L := actualAxis row.i d.left d.i n.a
    let R := actualAxis row.j d.right d.j n.b
    have hLm : (⟨row.i,d.left,d.i⟩ : Move)∈reachMoves :=
      reach_moves_complete hri hL (by omega)
    have hRm : (⟨row.j,d.right,d.j⟩ : Move)∈reachMoves :=
      reach_moves_complete hrj hR (by omega)
    obtain ⟨hLw,hLp⟩ := move_geometry_sound hg hLm hn.2.1.1
    obtain ⟨hRw,hRp⟩ := move_geometry_sound hg hRm hn.2.1.2.1
    have hu : 0<L.2-L.1 := (show (0:ℝ)<(moveBounds ⟨row.i,d.left,d.i⟩).1 by exact_mod_cast hLp).trans_le hLw.1
    have hv : 0<R.2-R.1 := (show (0:ℝ)<(moveBounds ⟨row.j,d.right,d.j⟩).1 by exact_mod_cast hRp).trans_le hRw.1
    have hpre := precise_ratio_uniform hn
    have hp : 0<n.ratio := hcpos.trans_le hpre.1
    have H := canonical_focus_eq hp hu hv hmR side
    let pre := focusRatio n.ratio (!side)
    have hpr : (ratioFloor:ℝ)≤pre := (focus_ratio_bounds hpre (!side)).1
    let A := actualAxis f.src f.word f.dst (armShape n side)
    let B := actualAxis o.src o.word o.dst (armShape n (!side))
    have heq : (A.2-A.1)/(pre*(B.2-B.1))=r := by
      cases side <;> exact H
    have hactual : (ratioFloor:ℝ)≤(A.2-A.1)/(pre*(B.2-B.1)) := by rw [heq]; exact hr.1
    have H' := focused_ratio_bound hg hc hfm hom hos hod hol hlen hmatch
      hfshape hoshape hpr hactual
    rw [← heq]
    exact H'
  · have hterm : terminalSafe f.src f.word=true := by
      simp [terminalOk,hshort] at ht
      cases side
      · exact ht.1
      · exact ht.2
    exact long_actual_suffix hcl hi hstart hstart' hmon hod hfl hterm hw ha hr.2

/-- A width table can enforce the cutoff in its lookup definition itself.
The proof does not rely on the correctness of the IO parser rejecting
out-of-range key lengths. Check both width predicates on this lookup. -/
def supportedBounds (bounds : WidthBounds) : WidthBounds :=
  fun t b i w => if w.length≤6 then bounds t b i w else 0

theorem supported_bounds_sound (bounds : WidthBounds) : WidthSupport (supportedBounds bounds) := by
  intro t b i w h
  simp [supportedBounds,show ¬ w.length≤6 by omega]

#print axioms supported_bounds_sound

/-- The six-digit limitation is now a consequence of the width
certificate and the actual chosen path, not an assumed bound on a mark. -/
theorem chosen_internal_supported (hg : geometryCheck=true)
    {bounds : WidthBounds} (hc : widthCheck bounds=true)
    (hcl : longWidthCheck bounds=true) (hs : WidthSupport bounds)
    {rows : Array (List (Nat × Nat))} {n m : Node} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n) (hm : Admissible rows m)
    (hchosen : ChosenRel rows n m d q k)
    (ht : terminalOk (canonicalRow rows n.id) d=true)
    (side : Bool) {start origin j : Nat}
    (hi : origin<34) (hstart : 0<start) (hstart' : start<(added d side).length)
    (hmon : monitored (dest d side)=true)
    (hw : walk (source (canonicalRow rows n.id) side) ((added d side).take start)=some origin)
    (ha : ActiveWord origin ((added d side).drop start) j) :
    ((added d side).drop start).length≤6 := by
  have H := chosen_internal_width hg hc hcl hn hm hchosen ht side hi hstart hstart' hmon hw ha
  exact supported_suffix_length hs H.1 H.2

/-- Mark starts in the four literal monitored words are ordinary
states, exactly the domain checked by the long-width table. -/
theorem mark_origin_ordinary {i : Nat} {w : List Nat}
    (hm : (i,w)∈marks) : i<34 := by
  simp only [marks,List.mem_cons,List.mem_nil_iff,or_false,Prod.mk.injEq] at hm
  rcases hm with h|h|h|h <;> rcases h with ⟨rfl,_⟩ <;> decide

/-- A genuine first-cut mark contributes a candidate in the census:
the nonempty incoming suffix and next legal digit determine the
actual ordinary/restricted split. The width test and flag firing
now follow for the same selected donor and actual child ratio. -/
theorem chosen_mark_cut_width (hg : geometryCheck=true)
    {bounds : WidthBounds} (hc : widthCheck bounds=true)
    (hcl : longWidthCheck bounds=true) (hs : WidthSupport bounds)
    {rows : Array (List (Nat × Nat))} {n m : Node} {d : TraceDonor} {q : ℝ} {k : Int}
    (hn : Admissible rows n) (hm : Admissible rows m)
    (hchosen : ChosenRel rows n m d q k)
    (ht : terminalOk (canonicalRow rows n.id) d=true)
    (side : Bool) {start origin next : Nat} {mark : List Nat}
    (hmark : (origin,mark)∈marks)
    (hstart : 0<start) (hstart' : start<(added d side).length)
    (hw : walk (source (canonicalRow rows n.id) side) ((added d side).take start)=some origin)
    (hpre : (added d side).drop start <+: mark)
    (hnext : (mark.drop ((added d side).drop start).length).head?=some next)
    (he : ∃ j, edge (dest d side) next=some j) (z : Nat) :
    let s := ((added d side).drop start).length
    let side' := newSide side (decide (0≤k))
    let bin : Int := (m.id%419:Int)-419
    ∃ last, let c : CutCandidate := ⟨origin,mark,s,dest d side,last⟩
      c∈cutCandidates ∧ ActiveWord c.landing c.remain c.last ∧
      ratioPossible bounds c (dest d (!side)) side' bin=true ∧
      fires (canonicalRow rows n.id) d k (⟨z,side',s,origin,mark⟩ : Flag)=true := by
  let row := canonicalRow rows n.id
  let w := (added d side).drop start
  let s := w.length
  let side' := newSide side (decide (0≤k))
  let bin : Int := (m.id%419:Int)-419
  have hsEq : w = mark.take s := by
    obtain ⟨u,hu⟩ := hpre
    change w++u=mark at hu
    rw [← hu]
    simp [s]
  have hsplit : w++mark.drop s=mark := by
    rw [hsEq,List.take_append_drop]
  obtain ⟨_,j,hA⟩ := mark_active hmark
  rw [← hsplit] at hA
  obtain ⟨mid,hleft,hright⟩ := hA.split
  have hleg : legal (source row side) (added d side) (dest d side)=true := by
    unfold ChosenRel at hchosen
    obtain ⟨_,_,_,_,hl,hr,_,_,_,_,_,_,_⟩ := hchosen
    cases side
    · exact hl
    · exact hr
  have hwalk : walk (source row side) (added d side)=some mid := by
    calc
      walk (source row side) (added d side) =
          walk (source row side) ((added d side).take start ++ w) := by rw [show (added d side).take start ++ w=added d side from List.take_append_drop _ _]
      _ = some mid := by rw [walk_append,hw]; simpa using hleft.walked
  have hrel : StateRel mid (dest d side) := by
    unfold legal at hleg
    rw [hwalk] at hleg
    have H : dest d side=mid ∨ sides[mid]!.restrictTo=some (dest d side) := by
      simpa using hleg
    exact H.imp Eq.symm id
  have hmid : mid<42 := walk_valid_state (by
    have H := mark_origin_ordinary hmark
    omega) hleft.walked
  change (mark.drop s).head?=some next at hnext
  obtain ⟨tail,htail⟩ : ∃ tail, mark.drop s=next::tail := by
    cases hh : mark.drop s with
    | nil => simp [hh] at hnext
    | cons a tail =>
      have E : a=next := by simpa [hh] using hnext
      exact ⟨tail,by simp [hh,E]⟩
  have hactive : ActiveWord (dest d side) (next::tail) j := by
    rw [htail] at hright
    rcases hrel with E|E
    · rw [← E]
      exact hright
    · exact hright.transfer hmid E he
  have hmon : monitored (dest d side)=true := hactive.monitored_of_nonempty (by simp)
  have H := chosen_internal_width hg hc hcl hn hm hchosen ht side
    (mark_origin_ordinary hmark) hstart hstart' hmon hw hleft
  have hlen : s≤6 := supported_suffix_length hs H.1 H.2
  have hq : walk origin (mark.take s)=some mid := by rw [← hsEq]; exact hleft.walked
  obtain ⟨last,hcens,hremain⟩ := mark_cut_in_census hmark hlen hnext hq hrel he
  refine ⟨last,hcens,hremain,?_,?_⟩
  · apply ratio_possible_of_focus_bound (r:=m.ratio)
    · omega
    · exact hm.2.1.2.2
    · right
      change focusRatio m.ratio side'≤(bounds (dest d side) (dest d (!side)) origin (mark.take s):ℝ)
      rw [← hsEq]
      exact H.2
  · have hswap : xor (newSide side (decide (0≤k))) (decide (0≤k))=side := by
      unfold newSide
      cases side <;> cases (decide (0≤k)) <;> decide
    apply internal_fires (start:=start) hstart
    · simpa only [hswap] using hstart'
    · simp only [hswap,s,w,List.length_drop]
    · simpa only [hswap] using hsEq
    · simpa only [hswap] using hw

#print axioms mark_origin_ordinary
#print axioms chosen_mark_cut_width
#print axioms chosen_internal_width
#print axioms chosen_internal_supported
#print axioms canonical_focus_eq
#print axioms focus_ratio_bounds
#print axioms internal_active_of_actual
#print axioms long_actual_suffix
#print axioms ratio_possible_of_focus_bound
end Berstein.HazelChosenWidth19
