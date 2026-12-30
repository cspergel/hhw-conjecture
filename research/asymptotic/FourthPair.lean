import Std

/- Finite fourth-pair check. Each base-B digit is one coefficient
   after substituting z=(33+X)/200 and multiplying by 200^5. -/
namespace HHW.Fourth

def B : Nat := 2^80
def mon (k : Nat) := (33+B)^k * 200^(5-k)
def bits : Nat → Nat
  | 0 => 0
  | 1 | 2 | 4 => 1
  | 3 | 5 | 6 => 2
  | _ => 3

def pads := [0,1,2,3,4,5,6,7]
def words := [1,2,3,4,5,6,7]
def families := (List.range 255).map (· + 1) |>.filter fun f =>
  pads.all fun i => !(f.testBit i) ||
    [1,2,4].all fun b => f.testBit (i ||| b)

def pairs := [3,5,9,17,33,6,10,18,34,12,20,36,24,40,48]

def factor (m v : Nat) : Nat :=
  if v &&& 9 == 0 then 0
  else if v &&& 18 == 0 then 984
  else if v &&& 36 == 0 then 984
  else if v &&& m == 0 then 0
  else 2752

def rhs (i : Nat) := 2682*mon (bits i) + 5828*mon (bits i+1)

def lhs (m i : Nat) :=
  let first := if i%2 == 0 then 1836*(mon (bits i) + mon (bits i+1)) else 0
  words.foldl (fun acc w =>
    acc + factor m (8*i+w) * mon (bits i + bits w - 1)) first

def check (m f : Nat) : Bool :=
  let is := pads.filter fun i => f.testBit i
  let lo := is.foldl (fun s i => s + rhs i) 0
  let hi := is.foldl (fun s i => s + lhs m i) 0
  (List.range 6).all fun k => decide (lo / B^k % B ≤ hi / B^k % B)

set_option maxHeartbeats 4000000 in
theorem finiteCheck : families.length = 19 ∧
    pairs.all (fun m => families.all (check m)) = true := by
  decide +kernel

theorem noCarry : (8*7*2752 + 8*1836*2 + 8*(2682+5828)) * 200^5 < B := by
  decide

#print axioms finiteCheck
#print axioms noCarry
end HHW.Fourth
