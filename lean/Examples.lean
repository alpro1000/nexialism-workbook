import Nexialismus.Bounds

namespace Nexialismus

/-- A training trip. Two vehicles, at most four pallets in each. -/
theorem shipment {first second : Nat} (a : first ≤ 4) (b : second ≤ 4) :
    ¬ 10 ≤ first + second :=
  belowTarget (Nat.add_le_add a b) (by decide)

/-- In one shift the main line checks up to seven instruments, the reserve line up to two others. -/
theorem inspection {regular spare : Nat} (a : regular ≤ 7) (b : spare ≤ 2) :
    ¬ 10 ≤ regular + spare :=
  belowWithReserve a b (by decide)

/-- When the bound equals the target, success is possible. -/
example : 7 + 3 ≤ 10 ∧ 10 ≤ 7 + 3 := by decide

/-- With the same upper bound a shortfall is possible too. -/
example : 7 + 2 ≤ 10 ∧ ¬ 10 ≤ 7 + 2 := by decide

-- The missing number of places and instruments when both limits are reached.
example : 10 - (4 + 4) = 2 := by decide
example : 10 - (7 + 2) = 1 := by decide

end Nexialismus
