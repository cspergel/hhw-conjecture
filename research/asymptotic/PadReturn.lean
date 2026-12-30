import Std

/- Packed coefficients for the two stages in PAD_RETURN.md. -/
namespace HHW.PadReturn

def B : Nat := 2^80
def mon (k : Nat) := (33+100*B)^k * (200+300*B)^(5-k)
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

def factor (third : Bool) (m v : Nat) : Nat :=
  if v &&& 9 == 0 then 0
  else if v &&& 18 == 0 then 984*2500
  else if !third then
    if v &&& (8*m) == 0 then 2360*46*25
    else if v &&& m == 0 then 2360*54*49 else 0
  else if v &&& 36 == 0 then 984*2500
  else if v &&& (8*m) == 0 then 2752*11*25
  else if v &&& m == 0 then 2752*89*49
  else 0

def rhs (i : Nat) :=
  2500*(2682*mon (bits i) + 5828*mon (bits i+1))

def lhs (h : Bool) (m i : Nat) :=
  let first := if i%2 == 0 then 2500*1836*(mon (bits i) + mon (bits i+1)) else 0
  words.foldl (fun acc w =>
    acc + factor h m (8*i+w) * mon (bits i + bits w - 1)) first

def check (h : Bool) (m f : Nat) : Bool :=
  let is := pads.filter fun i => (h || i < 4) && f.testBit i
  let lo := is.foldl (fun s i => s + rhs i) 0
  let hi := is.foldl (fun s i => s + lhs h m i) 0
  (List.range 6).all fun k => decide (lo / B^k % B ≤ hi / B^k % B)

set_option maxHeartbeats 4000000 in
theorem finiteCheck : families.length = 19 ∧
    [1,2,4].all (fun m => families.all (check true m)) = true ∧
    [1,2].all (fun m => families.all (check false m)) = true := by
  decide +kernel

theorem noCarry : (8*7*5504 + 8*1836*2 + 8*(2682+5828)) * 2500 * 500^5 < B := by
  decide

#print axioms finiteCheck
#print axioms noCarry
end HHW.PadReturn
