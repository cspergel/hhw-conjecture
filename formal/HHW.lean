import Std

namespace HHW

-- The low bit records whether the newest item is defective.
inductive Exact : Nat → Nat → Nat → Prop where
  | empty : Exact 0 0 0
  | good : Exact n d x → Exact (n+1) d (2*x)
  | bad : Exact n d x → Exact (n+1) (d+1) (2*x+1)

def inputs : Nat → Nat → List Nat
  | 0, 0 => [0]
  | 0, _+1 => []
  | n+1, 0 => (inputs n 0).map (fun x => 2*x)
  | n+1, d+1 => (inputs n (d+1)).map (fun x => 2*x) ++
                 (inputs n d).map (fun x => 2*x+1)

theorem covered (hx : Exact n d x) : x ∈ inputs n d := by
  induction hx with
  | empty => simp [inputs]
  | @good n d x _ ih =>
    cases d with
    | zero => exact List.mem_map.mpr ⟨x, ih, rfl⟩
    | succ d =>
      simp only [inputs, List.mem_append]
      exact Or.inl (List.mem_map.mpr ⟨x, ih, rfl⟩)
  | @bad n d x _ ih =>
    simp only [inputs, List.mem_append]
    exact Or.inr (List.mem_map.mpr ⟨x, ih, rfl⟩)

-- A leaf predicts a complete bit mask. A node consumes one response.
inductive Strategy : Nat → Type where
  | leaf (x : Nat) : Strategy h
  | ask (q : Nat) (legal : 0 < q ∧ q < 2^27)
      (miss hit : Strategy h) : Strategy (h+1)

def run : Strategy h → Nat → Nat
  | .leaf y, _ => y
  | .ask q _ m t, x => if x &&& q == 0 then run m x else run t x

def solves (h : Nat) (xs : List Nat) : Prop :=
  ∃ s : Strategy h, ∀ x ∈ xs, run s x = x

-- The oracle supplies a proposed query for each preorder position.
-- Returning zero means failure. Start the cursor at one.
def leafEnd (xs : List Nat) (i : Nat) : Nat :=
  match xs with
  | [_] => i+1
  | _ => 0

def check (word : Nat → Nat) : Nat → List Nat → Nat → Nat
  | 0, xs, i => if word i = 0 then leafEnd xs i else 0
  | h+1, xs, i =>
    let q := word i
    if q = 0 then leafEnd xs i else
    if q < 2^27 then
      let j := check word h (xs.filter fun x => x &&& q == 0) (i+1)
      if j = 0 then 0 else check word h (xs.filter fun x => x &&& q != 0) j
    else 0

theorem leaf_ok (a : leafEnd xs i ≠ 0) : solves h xs := by
  unfold leafEnd at a
  split at a
  · rename_i x
    exact ⟨.leaf x, by simp [run]⟩
  · contradiction

theorem sound (word : Nat → Nat) (h : Nat) (xs : List Nat) (i : Nat)
    (ok : check word h xs i ≠ 0) : solves h xs := by
  induction h generalizing xs i with
  | zero =>
    simp only [check] at ok
    split at ok
    · exact leaf_ok ok
    · contradiction
  | succ h ih =>
    simp only [check] at ok
    split at ok
    · exact leaf_ok ok
    · rename_i ne
      split at ok
      · rename_i lt
        split at ok
        · contradiction
        · rename_i left
          obtain ⟨m, hm⟩ := ih _ _ left
          obtain ⟨t, ht⟩ := ih _ _ ok
          refine ⟨.ask (word i) ⟨Nat.pos_of_ne_zero ne, lt⟩ m t, ?_⟩
          intro x hx
          simp only [run]
          split
          · rename_i e
            exact hm x (List.mem_filter.mpr ⟨hx, e⟩)
          · rename_i e
            exact ht x (List.mem_filter.mpr ⟨hx, by simpa using e⟩)
      · contradiction

def query (b : ByteArray) (i : Nat) : Nat :=
  let offset := (i-1)*5
  let digit := fun j => (b.get! (offset+j)).toNat - 32
  digit 0 + 64*(digit 1 + 64*(digit 2 + 64*(digit 3 + 64*digit 4)))

end HHW

namespace HHW

private def data := (include_str "tree.ascii").toUTF8

theorem upper : ∃ s : Strategy 25, ∀ x, Exact 27 9 x → run s x = x := by
  have ok : check (query data) 25 (inputs 27 9) 1 ≠ 0 := by native_decide
  obtain ⟨s, hs⟩ := sound _ _ _ _ ok
  exact ⟨s, fun x hx => hs x (covered hx)⟩

#print axioms upper
end HHW
