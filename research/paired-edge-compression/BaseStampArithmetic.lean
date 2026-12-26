/-!
Arithmetic supports the parity proof only; cyclic reindexing, carry interface,
realized-label count, graph compression and all asymptotics remain analytic.
-/
namespace Erdos160.BaseStamp

theorem half_step_span (q d : Nat) (hq : q = 2*d+1) (hd : 2 ≤ d) :
    q-1 < 3*d := by omega

theorem odd_cyclic_count_impossible (q ones total : Nat)
    (hOdd : q % 2 = 1) (hFour : total = 4*ones)
    (hWindows : total % 2 = q % 2) : False := by omega

theorem exact_log_comparison : 2^19 < 3^12 := by decide
theorem coefficient_comparison : 3 * 250534^2 < 19 * 100000^2 := by decide

#print axioms half_step_span
#print axioms odd_cyclic_count_impossible
#print axioms exact_log_comparison
#print axioms coefficient_comparison
end Erdos160.BaseStamp
