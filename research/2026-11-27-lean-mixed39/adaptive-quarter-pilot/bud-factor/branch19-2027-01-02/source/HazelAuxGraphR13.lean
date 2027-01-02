import HazelWordGeometry

/-! R13 is a sublanguage of Hazel with refined shape states. The old
quadric hulls are auxiliary hulls, not assertions of new extremality.
This finite graph transport preserves the exact old endpoint semantics. -/
namespace Berstein.HazelAuxGraphR13
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
structure AuxSide where
  old : Nat
  next : List (Option Nat)
  shape : Bnd
  restrictTo : Option Nat
  deriving Inhabited

def data : Array AuxSide := #[
  ⟨0,[some 3,some 15,some 13],(616137460196/1099511627776,622766278749/1099511627776),some 46⟩,
  ⟨1,[some 1,some 4,some 11],(670077594795/1099511627776,683167485536/1099511627776),some 47⟩,
  ⟨2,[some 1,some 4,some 11],(691334642738/1099511627776,697572878597/1099511627776),some 47⟩,
  ⟨3,[some 1,some 4,some 11],(701934232004/1099511627776,704646321961/1099511627776),some 47⟩,
  ⟨4,[some 7,some 16,some 28],(416344142240/1099511627776,421360517693/1099511627776),some 48⟩,
  ⟨5,[some 7,some 16,some 28],(401938749180/1099511627776,408176985037/1099511627776),some 48⟩,
  ⟨6,[some 7,some 16,some 28],(395364248872/1099511627776,397577395772/1099511627776),some 48⟩,
  ⟨7,[some 19,some 5,some 8],(794889842119/1099511627776,808713177128/1099511627776),some 49⟩,
  ⟨8,[some 9,some 32,some 29],(294339616653/1099511627776,295333590014/1099511627776),some 50⟩,
  ⟨9,[some 10,none,none],(866709656516/1099511627776,867327718397/1099511627776),none⟩,
  ⟨10,[none,none,some 13],(614654075314/1099511627776,614847285641/1099511627776),none⟩,
  ⟨11,[some 12,some 32,some 29],(301991280836/1099511627776,304621785644/1099511627776),some 50⟩,
  ⟨12,[some 0,none,none],(860976462812/1099511627776,862592444287/1099511627776),none⟩,
  ⟨13,[some 14,some 32,some 29],(308297110996/1099511627776,308936223728/1099511627776),some 50⟩,
  ⟨14,[some 0,some 6,none],(858339070433/1099511627776,858728736597/1099511627776),none⟩,
  ⟨15,[some 17,some 16,some 28],(424943542229/1099511627776,429626930262/1099511627776),some 48⟩,
  ⟨16,[some 18,some 16,some 28],(450339268264/1099511627776,466006597045/1099511627776),some 48⟩,
  ⟨18,[some 19,some 5,some 25],(790592442514/1099511627776,793021561671/1099511627776),some 51⟩,
  ⟨19,[some 19,some 5,some 25],(772220853419/1099511627776,780027177262/1099511627776),some 51⟩,
  ⟨21,[some 2,some 15,some 20],(633534275682/1099511627776,645886007622/1099511627776),some 52⟩,
  ⟨22,[some 21,some 32,some 29],(306490066105/1099511627776,307455124068/1099511627776),some 50⟩,
  ⟨23,[some 0,some 22,none],(859242635286/1099511627776,859832406232/1099511627776),none⟩,
  ⟨24,[some 23,some 16,some 28],(395221596990/1099511627776,395297813456/1099511627776),some 48⟩,
  ⟨25,[some 24,none,none],(808749119632/1099511627776,808790357761/1099511627776),none⟩,
  ⟨26,[none,some 15,some 20],(633508652601/1099511627776,633522342928/1099511627776),none⟩,
  ⟨27,[some 26,some 32,some 29],(295468444799/1099511627776,297671108892/1099511627776),some 50⟩,
  ⟨28,[some 27,none,none],(865259631319/1099511627776,866625870421/1099511627776),none⟩,
  ⟨29,[none,some 15,some 13],(614873487089/1099511627776,615301050450/1099511627776),none⟩,
  ⟨30,[some 30,some 32,some 29],(319484450514/1099511627776,327290774357/1099511627776),some 50⟩,
  ⟨31,[some 30,some 32,some 29],(332551774525/1099511627776,336766180212/1099511627776),some 50⟩,
  ⟨32,[some 0,some 6,some 31],(841707511521/1099511627776,851958534707/1099511627776),some 53⟩,
  ⟨33,[none,some 32,some 29],(291272795268/1099511627776,291993971445/1099511627776),none⟩,
  ⟨17,[some 33,some 16,some 28],(476745349027/1099511627776,485454658782/1099511627776),some 48⟩,
  ⟨20,[some 34,some 5,some 25],(762745447564/1099511627776,766959853251/1099511627776),some 51⟩,
  ⟨21,[some 2,some 35,some 41],(647706558553/1099511627776,649172359512/1099511627776),some 54⟩,
  ⟨15,[some 36,some 16,some 28],(424453226885/1099511627776,424671780801/1099511627776),some 48⟩,
  ⟨18,[some 19,some 5,some 37],(793162957168/1099511627776,793276705770/1099511627776),some 55⟩,
  ⟨27,[some 38,some 32,some 29],(295450020923/1099511627776,295458234392/1099511627776),some 50⟩,
  ⟨28,[some 39,none,none],(866632213642/1099511627776,866637316333/1099511627776),none⟩,
  ⟨29,[none,some 40,some 13],(614869907611/1099511627776,614871503371/1099511627776),none⟩,
  ⟨15,[some 17,some 16,none],(426800726495/1099511627776,429627476779/1099511627776),none⟩,
  ⟨22,[some 42,some 32,some 29],(306234922006/1099511627776,306348670608/1099511627776),some 50⟩,
  ⟨23,[some 0,some 43,none],(859918884546/1099511627776,859988466486/1099511627776),none⟩,
  ⟨24,[some 44,some 16,some 28],(395201434144/1099511627776,395210423816/1099511627776),some 48⟩,
  ⟨25,[some 45,none,none],(808796403536/1099511627776,808801267892/1099511627776),none⟩,
  ⟨26,[none,some 40,some 20],(633505030731/1099511627776,633506645562/1099511627776),none⟩,
  ⟨34,[none,some 15,some 13],(616137460196/1099511627776,622766278749/1099511627776),none⟩,
  ⟨35,[none,some 4,some 11],(670077594795/1099511627776,704646321961/1099511627776),none⟩,
  ⟨36,[none,some 16,some 28],(395201434144/1099511627776,485454658782/1099511627776),none⟩,
  ⟨37,[none,some 5,some 8],(794889842119/1099511627776,808713177128/1099511627776),none⟩,
  ⟨38,[none,some 32,some 29],(294339616653/1099511627776,336766180212/1099511627776),none⟩,
  ⟨39,[none,some 5,some 25],(762745447564/1099511627776,793021561671/1099511627776),none⟩,
  ⟨40,[none,some 15,some 20],(633534275682/1099511627776,645886007622/1099511627776),none⟩,
  ⟨41,[none,some 6,some 31],(841707511521/1099511627776,851958534707/1099511627776),none⟩,
  ⟨40,[none,some 35,some 41],(647706558553/1099511627776,649172359512/1099511627776),none⟩,
  ⟨39,[none,some 5,some 37],(793162957168/1099511627776,793276705770/1099511627776),none⟩
]
def phi (i : Nat) := data[i]!.old
def shape (i : Nat) := data[i]!.shape
def auxEdge (i d : Nat) : Option Nat :=
  if i<56 ∧ 1≤d ∧ d≤3 then (data[i]!.next[d-1]?).getD none else none

def auxWalk (i : Nat) : List Nat → Option Nat
  | [] => some i
  | d::ds => (auxEdge i d).bind (fun j => auxWalk j ds)

def auxLegal (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  match auxWalk i w with
  | none => false
  | some k => j==k || data[k]!.restrictTo==some j

def within (u v : Bnd) : Bool := v.1≤u.1 && u.2≤v.2

def stepCheck (i d : Nat) : Bool :=
  match auxEdge i d with
  | none => true
  | some j =>
    j<56 && edge (phi i) d == some (phi j) &&
    (shape j).1≤1/((d:Rat)+(shape i).2) &&
    1/((d:Rat)+(shape i).1)≤(shape j).2

def restrictCheck (i : Nat) : Bool :=
  match data[i]!.restrictTo with
  | none => true
  | some j => j<56 && phi i≠phi j && sides[phi i]!.restrictTo==some (phi j) &&
    within (shape i) (shape j)

def auxCheck (i : Nat) : Bool :=
  phi i<42 && 0≤(shape i).1 && within (shape i) sides[phi i]!.shape &&
    ([1,2,3] : List Nat).all (stepCheck i) && restrictCheck i

theorem aux_checked : (List.range 56).all auxCheck=true := by decide +kernel

theorem check_at {i : Nat} (hi : i<56) : auxCheck i=true :=
  List.all_eq_true.mp aux_checked i (List.mem_range.mpr hi)

theorem phi_bound {i : Nat} (hi : i<56) : phi i<42 := by
  have H := check_at hi
  simp only [auxCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  exact H.1.1.1.1

theorem within_sound {u v : Bnd} {x : ℝ} (h : within u v=true) (hx : Encl u x) :
    Encl v x := by
  simp only [within,Bool.and_eq_true,decide_eq_true_eq] at h
  exact ⟨(by exact_mod_cast h.1 : (v.1:ℝ)≤u.1).trans hx.1,
    hx.2.trans (by exact_mod_cast h.2 : (u.2:ℝ)≤v.2)⟩

theorem old_shape {i : Nat} {x : ℝ} (hi : i<56) (hx : Encl (shape i) x) :
    Encl sides[phi i]!.shape x := by
  have H := check_at hi
  simp only [auxCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  exact within_sound H.1.1.2 hx

theorem edge_facts {i d j : Nat} (hi : i<56) (h : auxEdge i d=some j) :
    j<56 ∧ edge (phi i) d=some (phi j) ∧ 1≤d ∧ d≤3 ∧
    0≤(shape i).1 ∧ (shape j).1≤1/((d:Rat)+(shape i).2) ∧
    1/((d:Rat)+(shape i).1)≤(shape j).2 := by
  have hd : i<56 ∧ 1≤d ∧ d≤3 := by
    unfold auxEdge at h
    split at h
    · assumption
    · contradiction
  have H := check_at hi
  simp only [auxCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  have hmem : d∈([1,2,3] : List Nat) := by simp; omega
  have hc := List.all_eq_true.mp H.1.2 d hmem
  simp only [stepCheck,h,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at hc
  exact ⟨hc.1.1.1,hc.1.1.2,hd.2.1,hd.2.2,H.1.1.1.2,hc.1.2,hc.2⟩

theorem edge_shape {i d j : Nat} {x : ℝ} (hi : i<56) (h : auxEdge i d=some j)
    (hx : Encl (shape i) x) : Encl (shape j) (1/((d:ℝ)+x)) := by
  obtain ⟨_,_,hd,_,h0,hl,hh⟩ := edge_facts hi h
  have hd' : (1:ℝ)≤d := by exact_mod_cast hd
  have h0' : (0:ℝ)≤(shape i).1 := by exact_mod_cast h0
  have hx0 := h0'.trans hx.1
  have l' : ((shape j).1:ℝ)≤1/((d:ℝ)+(shape i).2) := by exact_mod_cast hl
  have h' : 1/((d:ℝ)+(shape i).1)≤(shape j).2 := by exact_mod_cast hh
  constructor
  · exact l'.trans (one_div_le_one_div_of_le (by linarith) (by linarith [hx.2]))
  · exact (one_div_le_one_div_of_le (by linarith) (by linarith [hx.1])).trans h'

theorem walk_map {i j : Nat} {w : List Nat} (hi : i<56) (h : auxWalk i w=some j) :
    j<56 ∧ walk (phi i) w=some (phi j) := by
  induction w generalizing i j with
  | nil =>
    have h' : i=j := Option.some.inj h
    subst j
    exact ⟨hi,rfl⟩
  | cons d ds ih =>
    change (auxEdge i d).bind (fun k=>auxWalk k ds)=some j at h
    cases he : auxEdge i d with
    | none => simp [he] at h
    | some k =>
      obtain ⟨hk,hm,_,_,_,_,_⟩ := edge_facts hi he
      obtain ⟨hj,hh⟩ := ih hk (by simpa [he] using h)
      exact ⟨hj,by simp [ExactTailChart.walk,hm,hh]⟩

theorem walk_aux_shape {i j : Nat} {w : List Nat} {x : ℝ} (hi : i<56)
    (h : auxWalk i w=some j) (hx : Encl (shape i) x) :
    Encl (shape j) (wordImage w.reverse x) := by
  induction w generalizing i j x with
  | nil =>
    have h' : i=j := Option.some.inj h
    subst j
    exact hx
  | cons d ds ih =>
    change (auxEdge i d).bind (fun k=>auxWalk k ds)=some j at h
    cases he : auxEdge i d with
    | none => simp [he] at h
    | some k =>
      have hk := (edge_facts hi he).1
      have hh := ih hk (by simpa [he] using h) (edge_shape hi he hx)
      simpa [List.reverse_cons,append_image,wordImage] using hh

theorem restriction_facts {i j : Nat} (hi : i<56) (h : data[i]!.restrictTo=some j) :
    j<56 ∧ phi i≠phi j ∧ sides[phi i]!.restrictTo=some (phi j) ∧ within (shape i) (shape j)=true := by
  have H := check_at hi
  simp only [auxCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  have hc := H.2
  simp only [restrictCheck,h,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at hc
  exact ⟨hc.1.1.1,hc.1.1.2,hc.1.2,hc.2⟩

theorem aux_legal_sound {i j : Nat} {w : List Nat} {x : ℝ} (hi : i<56)
    (h : auxLegal i w j=true) (hx : Encl (shape i) x) :
    j<56 ∧ legal (phi i) w (phi j)=true ∧ Encl (shape j) (wordImage w.reverse x) := by
  unfold auxLegal at h
  split at h
  · contradiction
  · rename_i k hk
    obtain ⟨hk0,hkw⟩ := walk_map hi hk
    have hshape := walk_aux_shape hi hk hx
    simp only [Bool.or_eq_true,beq_iff_eq] at h
    rcases h with rfl|hr
    · exact ⟨hk0,by simp [legal,hkw],hshape⟩
    · obtain ⟨hj,_,hmap,hsh⟩ := restriction_facts hk0 hr
      exact ⟨hj,by simp [legal,hkw,hmap],within_sound hsh hshape⟩

#print axioms aux_checked
#print axioms aux_legal_sound
end Berstein.HazelAuxGraphR13
