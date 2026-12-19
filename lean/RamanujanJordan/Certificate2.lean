import Mathlib

/-!
# j = 2 supersolution certificate, numeric part (blind draft, never compiled)

Unit classes mod 9 are 1,2,4,5,7,8.  The vector `u = (8,16,11,4,2,22)` on them, with
`G1 = max u(1) u(4) u(7) = 11` and `G2 = max u(2) u(5) u(8) = 22`, satisfies `F_2 u = (11/21) u` EXACTLY,
where the weights `(a_s, b_s)` (mass sent to level-1 classes 1 and 2) are
s=1:(16,4)/63, s=2:(32,8)/63, s=4:(1,16)/63, s=5:(8,2)/63, s=7:(4,1)/63, s=8:(2,32)/63.
This file checks only the arithmetic of the six equalities and the two maxima. That these weights are the
weights of the operator `F_2` is checked in `CertificateWeights.lean`; that a supersolution bounds
the stationary masses is a paper argument and is NOT formalized.
-/

namespace RamanujanJordan.Certificate2

theorem maxima : max (max (8 : ℚ) 11) 2 = 11 ∧ max (max (16 : ℚ) 4) 22 = 22 := by
  constructor <;> norm_num [max_def]

theorem eigen_j2 :
    (16 / 63 : ℚ) * 11 + (4 / 63) * 22 = (11 / 21) * 8 ∧
    (32 / 63 : ℚ) * 11 + (8 / 63) * 22 = (11 / 21) * 16 ∧
    (1 / 63 : ℚ) * 11 + (16 / 63) * 22 = (11 / 21) * 11 ∧
    (8 / 63 : ℚ) * 11 + (2 / 63) * 22 = (11 / 21) * 4 ∧
    (4 / 63 : ℚ) * 11 + (1 / 63) * 22 = (11 / 21) * 2 ∧
    (2 / 63 : ℚ) * 11 + (32 / 63) * 22 = (11 / 21) * 22 := by
  norm_num

end RamanujanJordan.Certificate2
