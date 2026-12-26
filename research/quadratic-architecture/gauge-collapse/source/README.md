# Linear gauge collapse for binary sign-quadratic mask-dependent auxiliary maps

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Scope

A binary sign-quadratic map on the actual paired-digit ABBA family may vary its polar form with mask. We give a concrete linear consistency (gauge) criterion under which every valid such map collapses to a sign-linear map of the same one-bit palette. In particular gating a common quadratic or any direct-sum-image family of fixed forms gives no advantage. An explicit compatible D5 polar family has an inconsistent gauge (19-equation contradiction), showing the criterion is not universally automatic. That same example cannot be valid because of an all-nonzero 15-rectangle; inconsistency is **necessary for advantage, never sufficient**. No general binary sign-quadratic or arbitrary higher-degree direct capacity bound, full-box or global #160/4c claim.

## 1. Actual progression and cut criterion

Use D elementary paired digit positions (t_i,3−t_i), inner t=1+s_i at b_i=0, outer t=3s_i at b_i=1, base B≥8. Norm 5D+4|b|. For comparable b≤b', W=b XOR b'≠0 and any sign vector s, the four words (b',s),(b,s),(b,s+W),(b',s+W) form a proper integer AP up to direction reversal. Norm ABBA. A binary auxiliary F_b(s)=c_b+A_b·s+Q_b(s) over F₂, with Q_b homogeneous squarefree quadratic, must have at least one nonzero cut
 d_b(W,s)=A_b·W+Q_b(W)+(B_bW)·s,
where B_b alternating polar matrix. As proved in [1], validity iff either one cut is constant1 or both nonconstant with equal linear parts/opposite constants. Distinct nonzero linear parts are independent over F₂ and imply a common zero. Thus any candidate compatible polar family must obey, for every comparable pair, if both B_bW,B_b'W nonzero then they are equal. Compatibility alone is not sufficiency.

## 2. Exact gauge criterion

Consider a family satisfying that polar compatibility, and define unknown linear forms ell_b (D binary coefficients at each mask b). Impose:
 (R) For all W∈ker B_b, ell_b·W=Q_b(W).
 (E) For each proper comparable b≤b', W=b+b', if B_bW=B_b'W≠0, impose
       (ell_b+ell_b')·W=Q_b(W)+Q_b'(W).
These are ordinary linear equations over F₂; (R) need only use any basis of ker B_b because Q_b restricted to its radical is linear (polar vanishes, Q(0)=0). Gaussian elimination determines exact consistency. If inconsistent, a GF₂ dependency of equations with zero summed coefficient vector and RHS1 certifies it; no solver is required.

Suppose this system has a solution. Normalize Q'_b=Q_b+ell_b·s and A'_b=A_b+ell_b, preserving original F exactly. All normalized Q'_b vanish on their own radical, and Q'_b(W)=Q'_b'(W) on every equal nonzero polar edge. Now strip all Q'_b, using just G_b(s)=A'_b·s. For any proper comparable edge:
- both polar vectors zero: Q' terms vanish, original cuts already A'_bW,A'_b'W, so OR valid;
- exactly one polar zero: its cut must be constant1 for original validity (the other cut nonconstant), and normalized Q' at zero-polar side is0, hence its A' cut is1;
- both nonzero: compatibility makes them equal, original validity forces opposite constants, whose Q' parts agree, so A'_bW+A'_b'W=1.
Thus G repairs all actual paired progressions with same one-bit palette, sign-linear (mask dependence arbitrary). In particular any sign-quadratic construction achieving greater dimension than **all** sign-linear one-bit maps must give a gauge-inconsistent polar family. Such inconsistency is only necessary, because the original derivative criterion may still preclude all F. We do not know unrestricted sign-linear optimal dimension.

## 3. Gated forms and direct-sum-image collapse

Any alternating polar B admits a quadratic refinement q vanishing on its radical K: start with the homogeneous Q_B, whose restriction to K is linear, and add any extension of that linear form to whole space. No uniqueness needed.

Suppose all B_b are in F₂-span of fixed alternating matrices B_j whose image subspaces form a direct sum (zero matrices may be discarded). This includes B_b∈{0,B}, or fixed forms supported on disjoint coordinate groups. Write B_b=sum_j λ_{b,j} B_j; choose normalized refinements q_j vanishing on ker B_j. Set q_b'=sum_j λ_{b,j}q_j. It has polar B_b and differs from Q_b by a linear form (quadratics with same polar and zero constant differ linearly). If B_bW=0, direct sum of images implies every active B_jW=0, so q_b'(W)=0. If B_bW=B_b'W, then every changed coefficient j has B_jW=0, so normalized refinements at masks b and b' have equal values on W. These refinements therefore satisfy the normalization/gauge equations. The mask-dependent coefficients λ arbitrary. Consequently gating a common nonlinear quadratic in signs or choosing among direct-sum-image quadratic components can supply no dimension advantage over sign-linear maps. Coupled overlapping polar images are needed for any possible gauge obstruction.

## 4. Explicit compatible but gauge-inconsistent D5 family

Number coordinates 0..4. Encode an alternating matrix by bits on lexicographically ordered pair indices (01,02,03,04,12,13,14,23,24,34); Q_B(s)=sum of bit-selected s_i s_j. Encode alternating triple array T by bits on lexicographic triples (012,013,014,023,024,034,123,124,134,234). Choose C mask250 and T mask702. For full mask b, let
 B_b(i,j)=C(i,j)+sum_{ℓ distinct i,j} T(i,j,ℓ)b_ℓ,
symmetrizing T across distinct indices and repeating zero. This gives matrix codes in b order:
 250,794,502,534,694,342,954,90,497,529,253,797,957,93,689,337,
 109,909,353,641,545,449,813,205,358,646,106,906,810,202,550,454.
All comparable edges actually have equal polar vectors: (B_b+B_b')W=T(W,−,W)=0, by symmetric alternating T with repeated arguments canceling. Thus the polar family passes compatibility.

The following 19 gauge equations form an explicit inconsistent subsystem. Each entry is (type, b,w) for radical equation at mask b with direction w, or (type,b,b') for edge equation with direction XOR; final RHS in parentheses.
 edge 21,29 (0)
 edge 1,17 (0)
 edge 16,21 (0)
 rad 21,25 (0)
 edge 29,31 (0)
 rad 0,23 (0)
 edge 1,5 (0)
 rad 5,30 (1)
 rad 16,24 (0)
 rad 29,11 (0)
 edge 5,31 (0)
 edge 16,29 (1)
 rad 7,31 (0)
 edge 0,7 (0)
 edge 7,31 (0)
 edge 17,29 (0)
 edge 1,21 (0)
 edge 0,16 (0)
 rad 17,28 (1).
Every radical vector maps to zero as required; every edge is proper comparable and its shared polar vector nonzero. Coefficients of ell variables sum exactly zero (verified by XOR), but RHS sums1 (three ones). Thus no gauge exists, no external proof solver.

This is a **nonvacuous incompatible-gauge example, not a good coloring**. On first four coordinates (0,1,2,3), fifth held zero, the exact 15-rectangle list in [1,3] has every shared polar vector nonzero, so any valid F would require R=1 on all15, impossible by even-corner parity. The exact witness check uses all15. Thus compatibility and gauge inconsistency do not imply even existence of valid quadratic auxiliaries. A viable dimension-improving example must pass all derivative tests as well.

## 5. Finite checks and open search

verify.py regenerates the D5 affine trilinear polar family, verifies every compatible mask pair, all19 equations and odd RHS, and all-nonzero 15-rectangle. It also independently enumerates all D3 polar families satisfying comparable-edge compatibility (42,670 complete families; all gauge consistent), and every affine trilinear family in D3 and D4 (16 and1024 respectively; all gauge consistent). These finite scopes are exact and do not imply general solvability. Bounded heuristic sample of 3,000 D5 affine families found 270 passing singleton-coordinate 15-rectangle screen, none gauge-inconsistent; this sample is NOT a completeness claim and is not used in proofs. A compatible family passing rectangle screens yet gauge-inconsistent, or an actual successful such F, remains a concrete search target; increasing sign degree is another genuinely different escape.

AI-assisted derivation, exact Python controls and certificates, no Lean/Palomar or global result. No public/canonical changes.

[1] Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction, SHA f0f2bd3da5ab0c18fa529946e86018f5c15edd741a66ee411bcdf49b180e05b9, independent cc2654d7eced0fa209a1128e8d1a85ffcefb5a3ff3470d6b76e660542fd799ff.
[2] Rank-two sign-quadratic auxiliaries: cross-mask seam and dimension wall, SHA 6b3ad2e6cb0df7cb95b5ae23fa2b68eb3c74c907b9aa5efe9e286127a2d68eaa.
[3] Mask-dependent nonlinear auxiliaries: cubic discrepancy interface, SHA c611cd4e8abd3e6205f8a5e4d1fa81c3b6338b2815840549aa985f70a0d49498.
