namespace Nexialismus

/-- If the upper bound is below the target, the result is not enough to reach the target. -/
theorem belowTarget {actual cap target : Nat}
    (upper : actual ≤ cap) (gap : cap < target) : ¬ target ≤ actual :=
  Nat.not_le_of_lt (Nat.lt_of_le_of_lt upper gap)

/-- Even if the whole reserve is used, the target stays out of reach. -/
theorem belowWithReserve {actual reserve cap extra target : Nat}
    (main : actual ≤ cap) (backup : reserve ≤ extra)
    (gap : cap + extra < target) : ¬ target ≤ actual + reserve :=
  belowTarget (Nat.add_le_add main backup) gap

end Nexialismus
