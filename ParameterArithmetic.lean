/-!
Exact natural-number budget elimination for the scoped Erdős 160 palette frontier.
These are arithmetic support lemmas, not a formalization of the analytic shell,
entropy, radius, center, or asymptotic statements. No Mathlib dependency.
-/
namespace Erdos160.ParameterFrontier

theorem palette_quartic_budget (A X n l : Nat)
    (hCoarse : X * X ≤ A * A * n)
    (hFine : n * X * l ≤ A * A) :
    X * X * X * l ≤ A * A * A * A := by
  calc
    X * X * X * l = (X * X) * (X * l) := by ac_rfl
    _ ≤ (A * A * n) * (X * l) := Nat.mul_le_mul_right _ hCoarse
    _ = (A * A) * (n * X * l) := by ac_rfl
    _ ≤ (A * A) * (A * A) := Nat.mul_le_mul_left _ hFine
    _ = A * A * A * A := by ac_rfl

theorem abstract_power_elimination (A X W u v w : Nat)
    (hCoarse : X ^ u ≤ A ^ u * W)
    (hFine : W * X ^ v ≤ A ^ (v + w)) :
    X ^ (u + v) ≤ A ^ (u + v + w) := by
  calc
    X ^ (u + v) = X ^ u * X ^ v := Nat.pow_add ..
    _ ≤ (A ^ u * W) * X ^ v := Nat.mul_le_mul_right _ hCoarse
    _ = A ^ u * (W * X ^ v) := by rw [Nat.mul_assoc]
    _ ≤ A ^ u * A ^ (v + w) := Nat.mul_le_mul_left _ hFine
    _ = A ^ (u + v + w) := by rw [← Nat.pow_add, Nat.add_assoc]

theorem radius_constant : 5000 * 10000 = 50000000 := by decide

#print axioms palette_quartic_budget
#print axioms abstract_power_elimination
#print axioms radius_constant
end Erdos160.ParameterFrontier
