/- UNTESTED DRAFT (2026-12-19). Written without a Lean toolchain; never compiled. Kernel-verified count for this file: 0.
   What it says: definitions of the ordinary and shortcut Collatz maps on natural numbers, and the exact multiplication identities for the shortcut map.
   What it does NOT say: anything about orbits, convergence or the conjecture. -/
import Mathlib

namespace CollatzRepo

/-- Ordinary map: n/2 if n is even, 3n+1 if n is odd. One step per application. -/
def collatz (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else 3 * n + 1

/-- Shortcut map: n/2 if n is even, (3n+1)/2 if n is odd (the odd step and the forced even step together). -/
def shortcut (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

theorem shortcut_even (n : ℕ) (h : n % 2 = 0) : 2 * shortcut n = n := by
  unfold shortcut
  rw [if_pos h]
  omega

theorem shortcut_odd (n : ℕ) (h : n % 2 = 1) : 2 * shortcut n = 3 * n + 1 := by
  unfold shortcut
  rw [if_neg (by omega)]
  omega

/-- The shortcut step is the ordinary step followed by a halving when the ordinary step produced an even number. -/
theorem shortcut_odd_eq (n : ℕ) (h : n % 2 = 1) : shortcut n = collatz n / 2 := by
  unfold shortcut collatz
  rw [if_neg (by omega), if_neg (by omega)]

end CollatzRepo
