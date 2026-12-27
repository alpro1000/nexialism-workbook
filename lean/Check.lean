import Examples

open Nexialismus

-- Comparison with a separate record of the required consequences.
example : ∀ a c t : Nat, a ≤ c → c < t → ¬ t ≤ a := @belowTarget
example : ∀ a b c d t : Nat, a ≤ c → b ≤ d → c + d < t → ¬ t ≤ a + b :=
  @belowWithReserve
example : ∀ a b : Nat, a ≤ 4 → b ≤ 4 → ¬ 10 ≤ a + b := @shipment
example : ∀ a b : Nat, a ≤ 7 → b ≤ 2 → ¬ 10 ≤ a + b := @inspection

#print axioms Nexialismus.belowTarget
#print axioms Nexialismus.belowWithReserve
#print axioms Nexialismus.shipment
#print axioms Nexialismus.inspection
