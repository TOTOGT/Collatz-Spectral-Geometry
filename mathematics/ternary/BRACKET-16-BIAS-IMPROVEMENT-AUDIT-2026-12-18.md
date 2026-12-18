# Audit: bracket 12 -> 16 and the 2.62% bias bound (2026-12-18)

Provenance: derivation pasted by the collaborator channel; audited by Claude. Status: hand proof, conditional on the limit law of the earlier audit; unrefereed; BiasTheorem16.lean UNTESTED, kernel-verified count 0. The original 1.96% theorem (PERSISTENT-TERMINAL-RESIDUE-BIAS-AUDIT, BiasTheorem.lean) is preserved unchanged; this is a dependent strengthening. No Collatz bound changes, no novelty claim.

## 1. The stopping argument (re-derived)
D(t) = h(t+27) - h(t), with h = 0 on s<=0. For t>=1 both t and t+27 are positive, so harmonicity of h at each gives 43 D(t) = 16 D(t+27) + 27 D(t-16), with D(t-16) = h(t+11) - h(t-16) (h(t-16)=0 if t<=16): correct. D is bounded on t>=-15: 12 <= D <= 42 (from s<=h<=s+15). Run the walk with steps +27 (q) and -16 (p) from t>=1 until the first time tau it is <=0; it exits at a point in [-15,0] (down-step is -16 from a point >=1), and tau<finite a.s. (mean-zero nonconstant walk, recurrent in the downward direction). D(S_{n and tau}) is a bounded martingale, so D(t) = E[D(S_tau)], and on the boundary D(j-27)=h(j) for j = t+27 in [12,27] (t in [-15,0], h(t)=0). Hence D(t) >= min_{12<=j<=27} h(j). Verdict: valid (no new idea needed beyond optional stopping for a bounded martingale).

## 2. The finite certificate (re-computed in exact integers)
h_0 = max(s,0), h_{n+1}(s) = (16 h_n(s+27) + 27 h_n(s-16))/43 for s>0, 0 for s<=0. The operator is order-preserving, h is a fixed point, h >= h_0, so h >= h_n by induction; h_n is monotone in s, so min_{12<=j<=27} h(j) >= h_10(12). Computed with Python integers (audit_D_certificate.py): 43^10 h_10(12) = 346257535378391040 exactly (the pasted numerator), 43^10 = 21611482313284249, ratio 16.021924 > 16, margin 473818365843056 over 16*43^10 in scaled integers. Table values reproduced (n=1,4,10,20,50,100: 14.511628, 15.340676, 16.021924, 16.449549, 16.784259, 16.956649; the paste's last digits for n=20 and 100 differ by one in the sixth decimal, rounding only). The sixteen values h_10(12..27) are all > 16 (min 16.0219) and h_10 <= h_exact checked for s<=300. Consequently h(t+27)-h(t) > 16 for all t>=-15.
Remark: numerically the true minimum of D is 17.4099 (= min h(j) over the boundary), so 16 is not sharp and 17 would need more than 100 iterations (h_100(12)=16.957 < 17) or a different certificate.

## 3. Consequence (re-derived)
Replace 12 by 16 in the pairing proof: O_s - 16/59 >= 16q/((1+q)^2 h(s)) = 11008/(3481 h(s)); class bound B(s0) >= 11008/(3481 (s0+15+688/11)); at s0=43 it equals 0.0262333382, so B(s0) > 0.0262 for all 43 classes and TV mod 3^a > 0.0262. The ratio to the old bound is exactly 4/3. Numerical class range [0.0477, 0.0694] unchanged, so the proved bound is about 55 percent of the numerical minimum.
Dependencies: limit law (unrefereed), sum-to-one lemma, harmonic bounds s<=h<=s+15, uniqueness of h, and this stopping argument.

## 4. Lean (untested)
BiasTheorem16.lean: Hn (natural-number recursion), cert10 (all sixteen boundary values, decide), lower_iterate_le (abstract, hypotheses on h), constants 11008/3481 and 0.0262 < 11008/(3481(s0+15+688/11)). The stopping argument is NOT formalised; it stays in this note. Inverse-tree landing question kept separate (see the deep landing note).
