import Std

/- Exact finite certificate for conditional transcript entropy.
   Standalone Lean 4.12.0. No external library or native evaluation. -/
namespace HHW.Fibre

def total : List Nat → Nat
  | [] => 0
  | a :: xs => a + total xs

def product : List Nat → Nat
  | [] => 1
  | a :: xs => a * product xs

private theorem takeOne (p : Nat → Prop) (xs : List Nat)
    (h : ∃ a ∈ xs, p a) :
    ∃ b ys, p b ∧ xs.length = ys.length + 1 ∧
      total xs = b + total ys ∧ product xs = b * product ys := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    by_cases ha : p a
    · exact ⟨a, xs, ha, rfl, rfl, rfl⟩
    · obtain ⟨c,hc,pc⟩ := h
      have hc' : c ∈ xs := (List.mem_cons.mp hc).resolve_left (by
        intro eq
        exact ha (eq ▸ pc))
      obtain ⟨b,ys,hb,hl,hs,hp⟩ := ih ⟨c,hc',pc⟩
      refine ⟨b,a::ys,hb,?_,?_,?_⟩
      · simp [hl]
      · simp only [total,hs]; omega
      · simp only [product,hp]; ac_rfl

private theorem cap (xs : List Nat) (d : Nat) (h : ∀ a ∈ xs, a ≤ d) :
    total xs ≤ xs.length*d ∧ product xs ≤ d^xs.length := by
  induction xs with
  | nil => simp [total,product]
  | cons a xs ih =>
    have ha := h a (by simp)
    obtain ⟨hs,hp⟩ := ih (fun b hb => h b (by simp [hb]))
    simp only [total,product,List.length_cons,Nat.succ_mul,Nat.pow_succ]
    exact ⟨by omega, by rw [Nat.mul_comm a]; exact Nat.mul_le_mul hp ha⟩

private theorem lower (xs : List Nat) (d : Nat) (h : ∀ a ∈ xs, d ≤ a) :
    xs.length*d ≤ total xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    have ha := h a (by simp)
    have hs := ih (fun b hb => h b (by simp [hb]))
    simp only [List.length_cons,Nat.succ_mul,total]
    omega

theorem amgm (xs : List Nat) (d : Nat) (bound : total xs ≤ xs.length*d) :
    product xs ≤ d^xs.length := by
  by_cases all : ∀ a ∈ xs, a ≤ d
  · exact (cap xs d all).2
  have high : ∃ a ∈ xs, d < a := by
    exact Classical.byContradiction fun nh => all fun a ha =>
      Nat.le_of_not_gt (fun hh => nh ⟨a,ha,hh⟩)
  obtain ⟨a,ys,ha,hl,hs,hp⟩ := takeOne _ xs high
  rw [hl,Nat.succ_mul,hs] at bound
  have low : ∃ b ∈ ys, b ≤ d := by
    apply Classical.byContradiction
    intro nh
    have := lower ys d (fun b hb => Nat.le_of_lt (Nat.lt_of_not_ge (fun he => nh ⟨b,hb,he⟩)))
    omega
  obtain ⟨b,zs,hb,hl',hs',hp'⟩ := takeOne _ ys low
  let c := a-d+b
  have l : (c::zs).length = ys.length := hl'.symm
  have h : total (c::zs) ≤ (c::zs).length*d := by
    rw [l,total]
    dsimp only [c]
    omega
  have step : a*b ≤ c*d := by
    have m := Nat.mul_le_mul_left (a-d) hb
    have e : (a-d)*b + d*b = a*b := by
      rw [← Nat.add_mul,Nat.sub_add_cancel (Nat.le_of_lt ha)]
    dsimp only [c]
    rw [Nat.add_mul,Nat.mul_comm b d]
    omega
  have ih := amgm (c::zs) d h
  rw [l,product] at ih
  rw [hl,Nat.pow_succ,hp,hp',← Nat.mul_assoc]
  calc
    _ ≤ (c*d)*product zs := Nat.mul_le_mul_right _ step
    _ = (c*product zs)*d := by ac_rfl
    _ ≤ _ := Nat.mul_le_mul_right _ ih
termination_by xs.length
decreasing_by simp only [List.length_cons] at *; omega

/- A row is one public transcript. Its slots represent D times its
   Kraft weight. Each entry encodes one equally weighted output atom. -/
structure Row where
  slots : Nat
  entries : List Nat

def atoms : List Row → List Nat
  | [] => []
  | r :: rs => r.entries ++ atoms rs

def used : List Row → Nat
  | [] => 0
  | r :: rs => r.slots + used rs

def Valid (D K N scale : Nat) (r : Row) : Prop :=
  ∀ x ∈ r.entries, ∃ f g : Nat, 0 < g ∧ K*f ≤ D*g ∧
    (x * r.entries.length) * (D*g) = (N*scale*r.slots)*f

private theorem scaled (xs : List Nat) (a b : Nat)
    (h : ∀ x ∈ xs, x*a ≤ b) : total xs*a ≤ xs.length*b := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have hh := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    rw [total,Nat.add_mul,List.length_cons,Nat.succ_mul]
    omega

theorem rowBound {D K N scale : Nat} {r : Row}
    (h : Valid D K N scale r) (hd : 0 < D) :
    total r.entries * K ≤ N*scale*r.slots := by
  have one (x : Nat) (hx : x ∈ r.entries) :
      x * (r.entries.length * K) ≤ N*scale*r.slots := by
    obtain ⟨f,g,hg,hc,he⟩ := h x hx
    apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos hd hg)
    calc
      _ = (x*r.entries.length*(D*g))*K := by ac_rfl
      _ = (K*f)*(N*scale*r.slots) := by rw [he]; ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right _ hc
  have hs := scaled _ _ _ one
  by_cases e : r.entries = []
  · simp [e,total]
  have p : 0 < r.entries.length := by
    cases hh : r.entries with
    | nil => contradiction
    | cons => simp
  apply Nat.le_of_mul_le_mul_left _ p
  exact (show r.entries.length * (total r.entries * K) =
      total r.entries * (r.entries.length * K) by ac_rfl) ▸ hs

private theorem appendTotal (xs ys : List Nat) :
    total (xs ++ ys) = total xs + total ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total,ih,Nat.add_assoc]

private theorem aggregate (rs : List Row) (D K N scale : Nat)
    (hd : 0 < D) (h : ∀ r ∈ rs, Valid D K N scale r) :
    total (atoms rs)*K ≤ N*scale*used rs := by
  induction rs with
  | nil => simp [total,atoms,used]
  | cons r rs ih =>
    rw [atoms,appendTotal,Nat.add_mul,used,Nat.mul_add]
    exact Nat.add_le_add (rowBound (h r (by simp)) hd)
      (ih (fun a ha => h a (by simp [ha])))

theorem fibreKraft (rs : List Row) (D K scale : Nat)
    (hd : 0 < D) (hk : 0 < K) (budget : used rs ≤ K)
    (h : ∀ r ∈ rs, Valid D K (atoms rs).length scale r) :
    product (atoms rs) ≤ scale^(atoms rs).length := by
  apply amgm
  apply Nat.le_of_mul_le_mul_left _ hk
  rw [Nat.mul_comm K, Nat.mul_comm K]
  exact Nat.le_trans (aggregate rs D K _ scale hd h)
    (Nat.mul_le_mul_left _ budget)

/- A block stops at its first hit. The left slots correspond to
   the earlier, shorter transcripts. -/
def firstSlots : Nat → List Nat
  | 0 => []
  | n+1 => 2^n :: firstSlots n

theorem firstBudget (l : Nat) : total (firstSlots l) + 1 = 2^l := by
  induction l with
  | zero => rfl
  | succ n ih =>
    rw [firstSlots,total,Nat.pow_succ]
    omega

def FirstValid (l N scale : Nat) (r : Row) : Prop :=
  ∀ x ∈ r.entries, ∃ p q : Nat, 0 < p ∧ (2^l-1)*q ≤ p ∧
    (x*r.entries.length)*(2^l*p) = (N*scale*r.slots)*(p+q)

theorem firstHit (rs : List Row) (l scale : Nat)
    (hl : 0 < l) (slots : used rs ≤ total (firstSlots l))
    (h : ∀ r ∈ rs, FirstValid l (atoms rs).length scale r) :
    product (atoms rs) ≤ scale^(atoms rs).length := by
  have hd := firstBudget l
  have hk : 0 < total (firstSlots l) := by
    cases l with
    | zero => omega
    | succ n =>
      rw [firstSlots,total]
      omega
  apply fibreKraft rs (2^l) (total (firstSlots l)) scale (by omega) hk slots
  intro r hr x hx
  obtain ⟨p,q,hp,hm,he⟩ := h r hr x hx
  refine ⟨p+q,p,hp,?_,he⟩
  have e : 2^l-1 = total (firstSlots l) := by omega
  rw [e] at hm
  rw [Nat.mul_add,← hd,Nat.succ_mul]
  omega

/- Two outside classes, with all inside masks of weight two.
   The first query uses bit 0 and the second uses bit 1. -/
def classX : List Nat := [5,6,10,18,34,66,12,20]
def classY : List Nat := [5,9,17,33,65,6,12,20]

def first (xs : List Nat) := xs.filter fun x => x % 2 == 1
def second (xs : List Nat) := xs.filter fun x => x % 4 == 2
def neither (xs : List Nat) := xs.filter fun x => x % 4 == 0

theorem exampleCounts :
    ((first classX).length, (second classX).length, (neither classX).length) = (1,5,2) ∧
    ((first classY).length, (second classY).length, (neither classY).length) = (5,1,2) := by
  decide

def samples (a b : Nat) : List Row :=
  [⟨2,List.replicate ((first classX).length + 3*(first classY).length) a⟩,
   ⟨1,List.replicate ((second classX).length + 3*(second classY).length) b⟩]

theorem tightExample :
    product (atoms (samples 1 1)) ≤ 1^(atoms (samples 1 1)).length := by
  apply firstHit _ 2 1 (by decide) (by decide)
  intro r hr x hx
  refine ⟨6,2,by decide,by decide,?_⟩
  simp only [samples,List.mem_cons,List.not_mem_nil,or_false] at hr
  rcases hr with hr | hr <;> subst r <;>
    simp [first,second,classX,classY] at hx <;>
    subst x <;> decide

/- Concrete two-probe weighted comparison. Rows are outside classes.
   Columns are the depth-adjusted counts for hit, then miss-hit. -/
def x2 : List Nat := [5,6,10,18,34,12,20,24]
def y2 : List Nat := [3,5,9,17,33,65,6,12]
def score (xs : List Nat) (a b : Nat) :=
  2*(first xs).length*a + 4*(second xs).length*b

theorem weightedWitness :
    x2.length = 8 ∧ y2.length = 8 ∧
    score x2 6 5 = 92 ∧ score y2 6 5 = 92 ∧
    score x2 2 1 < 3*8 := by decide

theorem weightedDual (a b : Nat) :
    4*score x2 a b + 7*score y2 a b = 92*(a+b) := by
  change 4*(2*a+16*b) + 7*(12*a+4*b) = 92*(a+b)
  omega

#print axioms fibreKraft
#print axioms firstHit
#print axioms tightExample
#print axioms weightedWitness
#print axioms weightedDual
end HHW.Fibre
