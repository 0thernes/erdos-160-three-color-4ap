# Five-coordinate mask-dependent linear auxiliary for paired norm progressions

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 11B25.

This is an exact constructive extension of the paired-word norm geometry and direction-only discrepancy obstruction [1,2]. One-bit labels can repair every comparable-mask paired progression on five coordinates if the sign-linear coefficient itself depends on the entire five-bit mask. This strictly exceeds the four-coordinate binary limit within the direction-only discrepancy interface. No optimality of this finite block, no full-box or global h(N)/C4c claim.

## Explicit witness

Number bit coordinates 0..4, encode mask b and sign s as integers 0..31. Let the coefficient row A[b] be, in mask order,
 19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,
 24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15.
Define F(b,s)=popcount(A[b] AND s) mod2. This is linear in sign bits at fixed b, nonlinear in b, and fully specified. The table was discovered using a Boolean satisfiability solver; verification uses no solver and no unproved optimality.

For any b proper subset of b', put W=b XOR b'. In the paired-digit geometry (block digits (t,3−t), t=1+s_i on inner bit0 and 3s_i on outer bit1), the four points (b',s),(b,s),(b,s XOR W),(b',s XOR W) form a proper integer AP up to reversal. Outer norm 5D+4|b'|, inner norm 5D+4|b|, so their original norms are ABBA. The auxiliary derivative at a fixed row b is
 F(b,s)+F(b,s XOR W)=popcount(A[b] AND W) mod2
independent of s. The AP acquires at least three labels iff the two derivative bits at b,b' are not both zero. The table has exactly 211=3^5−2^5 proper comparable mask pairs: 94 pairs (0,1),91 (1,0),26 (1,1), none (0,0). This is verified exhaustively by the 32-row table in verify.py, including direct all-sign checks of the auxiliary equalities and actual digit progression geometry.

The discrepancy R=d_b+d_b' is **not** direction-only: for W=2, b=0→b'=2 gives (1,1) and R=0; b=1→b'=3 gives (1,0) and R=1. This explicitly avoids the cubic degree barrier of [2], and demonstrates why it cannot be extended to arbitrary mask-dependent labels.

## Every dimension by exact block composition

Partition any D coordinates into groups of five, except possibly a shorter terminal group. On each group use the same table (zero pad unused mask/sign coordinates); output the tuple of its bits, i.e. at most 2^{ceil(D/5)} auxiliary labels. For any proper comparable pair b<b' with nonempty W there exists a changed group. In that group the restricted mask pair is proper comparable, and the verified table splits the inner or outer same-norm pair. Therefore the full auxiliary tuple splits at least one of those pairs. All unchanged groups are irrelevant. This is an analytic all-D theorem **for the specified paired-word test family**, not a result that covers every AP in the ambient norm-colored box. Padding a shorter group restricts the five-coordinate condition, so needs no separate assumptions.

At a Behrend-like scale N=B^{2D}, log B=Θ(D), this improves the paired-family sufficient bit cost D/4 to D/5, but still gives Θ(sqrt(log N)) overhead, not negligible. No lower bound for arbitrary auxiliary or linear-mask interface is proved. The next targets are arbitrary growing mask-dependent sparse linear tables or nonseparable sign functions, and extension of any such construction to actual full-box/carry geometry.

## Source provenance and verification

[1] Scale chains and auxiliary-color barriers for no-carry norm colorings, SHA256SUMS e9299051f012a53e984fd6a7d2e45f854e2164c47527ba35f456a51a71fa1850; independent review 337a891b9fc3edb7571fe08a73408e72d5d3b602bb2bb6349beafccc32d1afce.
[2] Mask-dependent nonlinear auxiliaries: a cubic discrepancy interface, SHA256SUMS c611cd4e8abd3e6205f8a5e4d1fa81c3b6338b2815840549aa985f70a0d49498. 
Exact verifier included, no solver dependency. AI assistance supported formulation, solver discovery, proof editing and verification. No Lean/Palomar or peer-review claim.
