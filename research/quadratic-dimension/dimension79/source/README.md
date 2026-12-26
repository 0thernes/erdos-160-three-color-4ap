# Arbitrary mask-dependent binary sign-quadratic auxiliaries: explicit dimension wall D≤78

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Theorem, exact scope

A binary auxiliary F_b(s) on the full paired-digit 4AP subfamily that is of sign degree at most two at every mask b, with completely arbitrary mask dependence (including varying arbitrary polar matrices/radicals), cannot repair all paired ABBA progressions when D≥79. Thus any such binary-sign-quadratic auxiliary has dimension at most78. This is an explicit nonoptimal upper bound on dimension within this architecture; no claim of construction up to78. Proof uses an analytical dimension reduction and the exact root-constant D6 computational theorem [1], with independently replayable RUP certificate. It does not assume low degree in mask, shared radical, gauge consistency, block factorization or constant original baseline. Does NOT bound general Boolean higher-sign-degree maps, multibit auxiliaries, proper selected subfibers, all actual full-box source geometries, or global Erdős #160/C4c.

## 1. Arithmetic interface and the 15-rectangle identity

The paired-digit encoding on D coordinates in base B≥8 uses two digits (t_i,3−t_i), t_i=1+s_i for inner mask bit b_i=0 and t_i=3s_i for outer b_i=1. Norm 5D+4|b|. Any comparable mask pair b≤b' with W=b XOR b' nonempty, orientation signs s, yields a proper integer AP with word sequence (b',s),(b,s),(b,s+W),(b',s+W) up to reversal. In changed coordinates the digit t runs0,1,2,3 or reverse, inactive coordinates fixed, radix is injective. Outer/inner norms distinct ABBA.

Write F_b(s)=c_b+A_b·s+Q_b(s) over F₂, homogeneous squarefree quadratic Q_b with alternating polar B_b. Pair derivative is d_b(W,s)=A_b·W+Q_b(W)+(B_bW)·s. To repair each such progression, d_b,d_b' cannot both vanish for any s. If BOTH B_bW and B_b'W nonzero, their affine forms must have identical linear vectors (distinct nonzero would be linearly independent over F₂ so common zero exists). With equal nonzero vectors, avoiding common zero forces opposite constants, hence discrepancy R=d_b+d_b'=1 for all orientations. This holds even fully varying radicals.

The 15-rectangle exact identity [2] in four abstract bits: triples (l,u,s) encoded decimal
 (0,3,9),(0,7,10),(0,11,2),(0,15,2),
 (1,3,8),(1,7,10),(1,11,2),(1,15,2),
 (2,3,8),(2,7,8),(2,11,0),(2,15,0),
 (3,7,8),(3,11,0),(3,15,0).
For each W=l XOR u, all corners (l,s),(l,s+W),(u,s),(u,s+W) occur an even number of times in this list. Lower⊂upper and W nonzero. Sum of 15 R values therefore zero for arbitrary binary F. Embed the abstract coordinates as four nonempty pairwise disjoint original-coordinate groups U_i, with a common base mask A disjoint from all, signs outside groups fixed zero. Unions preserve comparability, XOR and repeated corners, so exact same identity. If every one of 15 edges has both polar vectors nonzero, R all1, contradiction. Thus some endpoint has polar-null direction. This deduction uses actual paired progression validity, no constant discrepancy assumption.

## 2. Random embedding and exact endpoint distributions

Independently assign each of D coordinates uniformly to six categories A(fixed1), C(fixed0), U1..U4. Probability some U_i empty ≤4(5/6)^D. On complement apply embedded 15-rectangle, hence at least one of 30 edge endpoint null events occurs.

For an abstract edge l≤u, full lower b=A union groups selected by l; upper b'=A union groups selected by u; W=groups selected by l XOR u. Conditional on full lower mask b, the relevant (zero) coordinates are independently uniform among C and groups not selected by l, because conditioning factors coordinatewise. W bits on those relevant coordinates are thus iid Bernoulli p_cut=w/(5−|l|), w=|l XOR u|; outside zero. Conditional on upper b', relevant (one) coordinates independently uniform among A and groups selected by u, W bits iid Bernoulli p_cut=w/(1+|u|). This conditional calculation is unconditional of group nonemptiness; union error above handles the exceptional cases.

Define relevant-size inclusion probability p_size: lower zeros occur iid with (5−|l|)/6; upper ones iid with (1+|u|)/6. For endpoint let α=max(p_cut,1−p_cut), and rank r the rank of B at that mask restricted to relevant columns (all zero-mask columns or all one-mask columns). Given mask, fix all W bits outside r independent relevant columns; B W=0 determines at most one assignment on those r columns because map injective there. Each assignment probability≤α^r by conditional independence. Hence probability of endpoint null given mask ≤α^r.

Exact histogram of (α,p_size) across the thirty endpoints (computed directly from listed 15 edges, check.py):
  (3/4,2/3) ×8; (1/2,2/3) ×8; (3/5,5/6) ×6; (2/3,1/2) ×6; (4/5,5/6) ×2.
In particular each relevant size has binomial distribution with parameter ≥1/2. No independence of null events is used; ordinary union bound suffices.

For an endpoint-specific positive integer R and group-size requirement m_R, call endpoint **good** when r<R and its relevant size≥m_R. If no endpoint with positive probability is good, conditional null-probability estimate and splitting into r≥R versus r<R implies
 Pr(endpoint null) ≤ α^R + Pr(Bin(D,p_size)<m_R).
More generally the additional Pr(good) may be added if it exists. Thus if total below one when dropping all Pr(good), contradiction to Section1:
 4(5/6)^D + Σ_endpoint [α^R + binomial tail] < 1
guarantees existence of at least one realized good endpoint. This is a joint rank/size conclusion, not separate averages. All group embedding configurations with nonempty groups have a null endpoint; when empty we charge full exceptional probability.

## 3. Six disjoint radical-null groups at a good endpoint

At the chosen mask b (lower) or b' (upper), the constant derivative on radical K=ker B is linear in W: ell(W)=A·W+Q(W), since Q restricted to radical has zero polar. Extend ell from radical to a linear functional on F₂^D (basis extension). Augment relevant columns of B by one row ell. Their rank≤r+1≤R because r<R integer. Any nonempty group of these columns summing zero defines nonempty W in relevant coordinate support with B W=0 and ell(W)=0: the derivative F_mask(s+W)+F_mask(s) is zero for ALL s. Such directions are radical-null for actual binary cut.

We require six nonempty pairwise disjoint groups. Elementary dependency bounds for any m columns of rank≤R:
- if m≥R+1, some nonempty zero-sum group of size≤R+1 by linear dependence;
- if Σ_{j=0}^k binom(m,j)>2^R, two distinct subsets of ≤k columns have equal sums in the span of size≤2^R. Their symmetric difference is a nonempty zero-sum group of size≤2k (or ≤m).
Select any group by one bound, delete its used columns, and repeat; rank cannot increase.

The following checked table gives thresholds m_R and six-step induction. Each row lists pairs (number of available columns sufficient for j groups, maximum size of first dependency), j=1..6. First pair uses rank bound; later pairs use subset-sum bound with k=group size/2. In every pair m−group_size≥previous threshold. Thus from last threshold one gets six disjoint groups by descending induction.

 R=7:  (8,8),(14,6),(18,4),(22,4),(26,4),(30,4).
 R=9:  (10,10),(16,6),(22,6),(28,6),(32,4),(36,4).
 R=11: (12,12),(20,8),(26,6),(32,6),(38,6),(44,6).
 R=14: (15,15),(25,10),(33,8),(41,8),(47,6),(53,6).
 R=15: (16,16),(26,10),(34,8),(42,8),(50,8),(58,8).

Choose thresholds per endpoint type:
 |α|p_size|multiplicity|R|m_R|
 |---|---|---:|---:|---:|
 |3/4|2/3|8|11|44|
 |1/2|2/3|8|9|36|
 |3/5|5/6|6|14|53|
 |2/3|1/2|6|7|30|
 |4/5|5/6|2|15|58|
At D=79 the union expression of Section2 with these exact rational choices is 0.9961625452617515... <1 (verify.py uses integer fractions, not floating comparisons; exact positive slack printed). For D≥79 it cannot increase, because group empty bound decreases and Bin(D,p) lower tail at a fixed m_R decreases by coupling extra independent Bernoulli trials. Therefore a good endpoint and six disjoint radical-null groups always exist.

Simpler conservative crosschecks (not the strongest threshold): with group size≤R+1 only, endpoint-specific threshold table at D121 gives union <1; uniform rank threshold R=10 and relevant lower probability1/2 at D163 gives 1−4(5/6)^D−Σ α^10>30 Pr(Bin(D,1/2)<66); original more conservative rank cutoff20 at D1000 yields some rank<20 with probability>8/375 and binomial relevant-size lower tail Pr(Bin(1000,1/6)<126)<8/375, producing six groups ≤21. Exact numerical checks included. These are all weaker proofs of the same type, not other theorems.

## 4. Pullback to the certified impossible root-constant D6 structure

Let six groups G_j be the nonempty disjoint relevant coordinate sets from Section3. Their indicator vectors W_j independent due disjoint supports. Define Ψ(c)=sum_j c_j W_j over F₂. Chosen full original mask b_*.
- Chosen endpoint lower: all W_j in its zero coordinates. Abstract mask c maps to original b_*+Ψ(c), toggling those groups 0→1. Comparable abstract c≤c' maps to original comparable in same order.
- Chosen endpoint upper: all W_j in its one coordinates. Same mapping toggles 1→0, so comparable order reverses; original pair-cut OR symmetric, hence still valid.
For abstract sign vector z define
 H_c(z)=F_{b_*+Ψ(c)}(Ψ(z)), with other original sign coordinates fixed zero.
At each c, mask fixed, sign substitution linear ⇒ H_c has degree≤2 in six sign bits. For any abstract proper comparable c≤c' and sign z, original masks differ by nonempty union of G_j on W=c+c', and original signs differ by Ψ(W). These are precisely admissible paired AP orientations of the original geometry, with each changed original position traversing t=0,1,2,3 or reverse. If upper case reverses order, inner and outer pair roles swap but OR remains unchanged. Therefore H repairs every abstract six-coordinate paired progression (proof requires only the actual comparable-mask OR relation; original weighted group norms may differ from abstract unweighted norms, but each has strict ABBA and same pair equality constraints).

At root c=0, H_0(z)=F_{b_*}(Ψ(z)). Every W_j is radical-null at b_* so translating by W_j changes F by zero at all signs. Inductively H_0 is constant on the six-dimensional sign cube. Thus H is a root-constant binary sign-quadratic D6 auxiliary, which the exact certified finite theorem [1] proves impossible. Contradiction. This completes D≤78 for the stated architecture, irrespective varying radicals or mask degree or nonlinear sign-quadratic coefficients.

## Evidence and scope

verify.py exact rectangle histogram and corner parity, integer/rational union inequality, dependency induction and conservative crosschecks, actual group-restriction comparable mask/orientation AP controls, and verifies the source finite certificate manifest bytes if available (required proof status is separately replayable). No solver needed here. This theorem depends explicitly on the finite RUP-certified D6 premise, not on a solver-only result. Independent reviews requested. AI-assisted mathematical formulation and certificate verification; no formal Lean/Palomar/peer-review or global claim.

[1] Certified impossibility of root-constant arbitrary mask-dependent binary sign-quadratic D6 paired auxiliary, SHA256SUMS e7c5f40149670094aaf95b0fff268fef0376e8c222f9fe1708a37f35ef83bfa0, 96,377-clause semantic-encoding verified and 78,308 RUP additions including final empty, raw proof archive independently replayable.
[2] Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction, SHA f0f2bd3da5ab0c18fa529946e86018f5c15edd741a66ee411bcdf49b180e05b9; independent cc2654d7eced0fa209a1128e8d1a85ffcefb5a3ff3470d6b76e660542fd799ff.
