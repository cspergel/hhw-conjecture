import Std

namespace HHW.SavingGrid

/-- a,b,c are savings at n-2,n-1,n in the current row.
    x,y,z are the preceding row at n-3,n-2,n-1. -/
def tile (a b c x y z : Nat) : Prop :=
  c = a+2 ∧ b = a+1 ∧ x = a+1 ∧ y = b+1 ∧ z = c+1

theorem localStep {a b c x y z : Nat}
    (ab : b ≤ a+1) (bc : c ≤ b+1)
    (xy : y ≤ x+1) (yz : z ≤ y+1)
    (ta : a > 0 → x ≥ a+1) (tc : c > 0 → z ≥ c+1) :
    (c-1 > x-1 ↔ tile a b c x y z) ∧ c-1 ≤ x-1+1 := by
  unfold tile
  omega

def sumFirst (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => sumFirst f n + f n

theorem telescope (h u : Nat → Nat) (h0 : h 0 = 0)
    (ht : ∀ i, h (i+1) ≤ h i + u i) (n : Nat) :
    h n ≤ sumFirst u n := by
  induction n with
  | zero => simp [sumFirst, h0]
  | succ n ih => rw [sumFirst]; have := ht n; omega

theorem compare (f g : Nat → Nat) (n : Nat)
    (h : ∀ i, i < n → f i ≤ g i) : sumFirst f n ≤ sumFirst g n := by
  induction n with
  | zero => simp [sumFirst]
  | succ n ih =>
    rw [sumFirst, sumFirst]
    exact Nat.add_le_add (ih (fun i hi => h i (by omega))) (h n (by omega))

theorem halfSum (k : Nat) :
    sumFirst (fun i => i / 2) (2*k+1) = k*k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [show 2*(k+1)+1 = (2*k+1)+1+1 by omega, sumFirst, sumFirst, ih]
    simp only [Nat.succ_mul, Nat.mul_succ]
    omega

/-- Rows indexed by step, columns in increasing order of n in the final row. -/
theorem area (H U : Nat → Nat → Nat) (d j k : Nat)
    (start : ∀ i, H 0 i = 0)
    (step : ∀ t i, H (t+1) i ≤ H t i + U t i)
    (floorBound : ∀ i, i < 2*k+1 → i/2 ≤ H d (j+i)) :
    k*k ≤ sumFirst (fun i => sumFirst (fun t => U t (j+i)) d) (2*k+1) := by
  rw [← halfSum]
  apply compare
  intro i hi
  exact Nat.le_trans (floorBound i hi) (telescope (fun t => H t (j+i))
    (fun t => U t (j+i)) (start _) (fun t => step t _) d)

#print axioms localStep
#print axioms area
end HHW.SavingGrid
