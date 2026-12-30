import FibreKraft

/- Exact integer schedule checks for adaptive triple blocks.
   The interpretation of the action factors is in PENDING_KRAFT.md. -/
namespace HHW.Fibre

inductive Plan where
  | stop
  | step (factor : Nat) (next : Plan)
  | query (left right : Plan)

namespace Plan

def height : Plan → Nat
  | stop => 0
  | step _ t => t.height + 1
  | query l r => max l.height r.height + 1

-- n is the remaining exponent of the common denominator 1000^n.
def slots : Plan → Nat → Nat → List Nat
  | stop, n, a => [a*1000^n]
  | step k t, n, a => t.slots (n-1) (k*a)
  | query l r, n, a => l.slots (n-1) (500*a) ++ r.slots (n-1) (500*a)

def cost : Plan → Nat → Nat
  | stop, n => 1000^n
  | step k t, n => k*t.cost (n-1)
  | query l r, n => 500*(l.cost (n-1) + r.cost (n-1))

private theorem join (xs ys : List Nat) :
    total (xs ++ ys) = total xs + total ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total,ih,Nat.add_assoc]

theorem slotSum (t : Plan) (n a : Nat) :
    total (t.slots n a) = a*t.cost n := by
  induction t generalizing n a with
  | stop => simp [slots,total,cost]
  | step k t ih => rw [slots,ih,cost]; ac_rfl
  | query l r il ir =>
    rw [slots,join,il,ir,cost,Nat.mul_add,Nat.mul_add a]
    congr 1 <;> ac_rfl

private theorem rowSum (rs : List Row) : used rs = total (rs.map Row.slots) := by
  induction rs with
  | nil => rfl
  | cons r rs ih => simp [used,total,ih]

-- x/scale represents a terminal weight divided by its path probability.
theorem certificate (t : Plan) (rs : List Row) (scale : Nat)
    (matchRows : rs.map Row.slots = t.slots t.height 1)
    (pass : t.cost t.height ≤ 1000^t.height)
    (encoding : ∀ r ∈ rs, ∀ x ∈ r.entries,
        x*r.entries.length*(1000^t.height) = (atoms rs).length*scale*r.slots) :
    product (atoms rs) ≤ scale^(atoms rs).length := by
  have pos : 0 < 1000^t.height := Nat.pow_pos (by decide)
  apply fibreKraft rs (1000^t.height) (1000^t.height) scale pos pos
  · rw [rowSum,matchRows,slotSum,Nat.one_mul]
    exact pass
  · intro r hr x hx
    exact ⟨1,1,by decide,Nat.le_refl _,by simpa using encoding r hr x hx⟩

def repeatHit := step 1342 (step 500 stop)
def shared := step 1342 (step 1342 (step 500 stop))
def sharedWaiting := step 1391 (step 1391 (step 500 stop))
def splitReturn (k u : Nat) :=
  let single := step u stop
  let repeatX := step 500 stop
  step k (query (query (query repeatX repeatX) (query repeatX stop))
                (query (query single single) (query single single)))
def oneReturn := step 1160 (query stop repeatHit)
def twoReturns := step 1160 (step 1160 (query stop (step 1342 (step 500 repeatHit))))
def openThrough : Nat → Plan
  | 0 => step 500 stop
  | n+1 => step 1069 (query (openThrough n) (openThrough n))

def passes (p : Plan) := p.cost p.height ≤ 1000^p.height
theorem examples :
    passes shared ∧ passes sharedWaiting ∧
    passes (splitReturn 1342 613) ∧ passes (splitReturn 1391 653) ∧
    passes oneReturn ∧ passes twoReturns ∧
    passes (step 1342 (openThrough 5)) ∧
    ¬ passes (step 1342 (openThrough 6)) := by
  unfold passes
  decide

#print axioms certificate
#print axioms examples
end Plan
end HHW.Fibre
