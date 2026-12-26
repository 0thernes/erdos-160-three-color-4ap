# Arbitrary mask-dependent binary sign-quadratic auxiliaries: explicit dimension wall D≤62

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Theorem, exact scope

A binary auxiliary F_b(s) on the full paired-digit 4AP subfamily that is of sign degree at most two at every mask b, with completely arbitrary mask dependence (including varying arbitrary polar matrices/radicals), cannot repair all paired ABBA progressions when D≥63. Thus any such binary-sign-quadratic auxiliary has dimension at most62. This is an explicit nonoptimal upper bound on dimension within this architecture; no claim of construction up to62. Proof uses an analytical dimension reduction and the exact root-constant D5 computational theorem [1], with independently replayable RUP certificate. It does not assume low degree in mask, shared radical, gauge consistency, block factorization or constant original baseline. Does NOT bound general Boolean higher-sign-degree maps, multibit auxiliaries, proper selected subfibers, all actual full-box source geometries, or global Erdős #160/C4c.

## 1. Arithmetic interface and the 15-rectangle identity

The paired-digit encoding on D coordinates in base B≥8 uses two digits (t_i,3−t_i), t_i=1+s_i for inner mask bit b_i=0 and t_i=3s_i for outer b_i=1. Norm 5D+4|b|. Any comparable mask pair b≤b' with W=b XOR b' nonempty, orientation signs s, yields a proper integer AP with word sequence (b',s),(b,s),(b,s+W),(b',s+W) up to reversal. In changed coordinates the digit t runs0,1,2,3 or reverse, inactive coordinates fixed, radix is injective. Outer/inner norms distinct ABBA.

Write F_b(s)=c_b+A_b·s+Q_b(s) over F₂, homogeneous squarefree quadratic Q_b with alternating polar B_b. Pair derivative is d_b(W,s)=A_b·W+Q_b(W)+(B_bW)·s. To repair each such progression, d_b,d_b' cannot both vanish for any s. If BOTH B_bW and B_b'W nonzero, their affine forms must have identical linear vectors (distinct nonzero would be linearly independent over F₂ so common zero exists). With equal nonzero vectors, avoiding common zero forces opposite constants, hence discrepancy R=d_b+d_b'=1 for all orientations. This holds even fully varying radicals.

The 15-rectangle exact identity [2] in four abstract bits: triples (l,u,s) encoded decimal
 (0,3,9),(0,7,10),(0,11,2),(0,15,2),
 (1,3,8),(1,7,10),(1,11,2),(1,15,2),
 (2,3,8),(2,7,8),(2,11,0),(2,15,0),
 (3,7,8),(3,11,0),(3,15,0).
For each W=l XOR u, all corners (l,s),(l,s+W),(u,s),(u,s+W) occur an even number of times in this list. Lower⊂upper and W nonzero. Sum of 15 R values therefore zero for arbitrary binary F. Embed the abstract coordinates as four nonempty pairwise disjoint original-coordinate groups U_i, with a common base mask A disjoint from all, signs outside groups fixed zero. Unions preserve comparability, XOR and repeated corners, so exact same identity. If every one of 15 edges has both polar vectors nonzero, R all1, contradiction. Thus some endpoint has polar-null direction. This deduction uses actual paired progression validity, no constant discrepancy assumption.

## 2. A stronger affine event and biased random embedding

On each embedded rectangle list, sum of 15 discrepancies is zero. Hence some edge has discrepancy zero at its specified sign orientation. Validity of the paired cut OR at that orientation implies both cuts equal1 there. If both endpoint polar vectors were nonzero, the exact affine OR criterion would require equal polar vectors and opposite constants, so discrepancy would be identically1. Thus at least one endpoint has zero polar and constant cut1 on this W.

Choose deterministically for each mask b a linear extension ell_b of W -> A_b·W+Q_b(W) from ker(B_b) to the full sign space; possible because Q restricted to its radical is additive. Define augmented matrix M_b with B_b rows and this one ell_b row. Constant cut1 is *exactly* M_b W=(0,1), not a mere polar-null event; if B_b W=0 the extension agrees with the actual constant derivative. Hence every nonempty group embedding has this affine event at some one of 30 endpoints. At each fixed mask, the matrix is determined independently of the random W.

Assign each coordinate independently to A(fixed1) and C(fixed0), each probability x=9/50, and four groups U_i each probability y=4/25. These sum to1. Probability any U_i empty ≤4(1−y)^D. For abstract comparable edge l⊂u and w=|l XOR u|, conditional on the lower mask b the zero coordinates are independently among C and the unselected groups, with W membership probability wy/p where p=x+(4−|l|)y. For the upper mask b', the one coordinates are independently among A and selected groups, with W membership probability wy/p where p=x+|u|y. Conditional distributions factor since all coordinates independent. Relevant size ~Bin(D,p). Let α=max(wy/p,1−wy/p). Given mask, r=rank(M_b restricted to relevant columns); fixing all W bits outside an independent set of r columns permits at most one assignment of remaining bits solving the fixed affine target (0,1). Thus probability ≤α^r, valid equally when target inaccessible. No conditioning on nonempty groups is needed; their exceptional probability is charged separately.

Choose R,m_R per endpoint. Good means r≤R and relevant size≥m_R. If no good endpoint occurs with positive probability, whenever size≥m_R one must have rank≥R+1; below m_R use bound1. Therefore endpoint affine-event probability ≤α^(R+1)+(1−α^(R+1)) P(Bin(D,p)<m_R). Summing all 30 endpoints and the empty-group bound yields a contradiction if total<1. This uses the rank of the augmented matrix directly, rather than restricting the polar rank and then paying an extra row. It does not infer constant1 from polar-null alone.

## 3. Five disjoint radical-null groups

At a good endpoint the augmented relevant columns have rank≤R outright. Any zero-sum group of these columns gives direction W with B_b W=0 and ell_b(W)=0, so translation by W fixes F_b at every sign. The exact dependency argument below is unchanged; no extra rank is added.

We require five nonempty pairwise disjoint groups. Elementary dependency bounds for any m columns of rank≤R:
- if m≥R+1, some nonempty zero-sum group of size≤R+1 by linear dependence;
- if Σ_{j=0}^k binom(m,j)>2^R, two distinct subsets of ≤k columns have equal sums in the span of size≤2^R. Their symmetric difference is a nonempty zero-sum group of size≤2k (or ≤m).
Select any group by one bound, delete its used columns, and repeat; rank cannot increase.

The following checked table gives thresholds m_R and five-step induction. Each row lists pairs (number of available columns sufficient for j groups, maximum size of first dependency), j=1..5. First pair uses rank bound; later pairs use subset-sum bound with k=group size/2. In every pair m−group_size≥previous threshold. Thus from last threshold one gets five disjoint groups by descending induction.

 R=6: (7,7),(11,4),(15,4),(19,4),(23,4).
 R=8: (9,9),(15,6),(21,6),(25,4),(29,4).
 R=9: (10,10),(16,6),(22,6),(28,6),(32,4).
 R=12: (13,13),(21,8),(29,8),(35,6),(41,6).
 R=13: (14,14),(22,8),(30,8),(37,6),(43,6).

Exact endpoint histogram for x=9/50,y=4/25, with rank choices:

| α | p | multiplicity | R | m_R |
|---|---|---:|---:|---:|
| 25/41 | 41/50 | 2 | 12 | 41 |
| 16/25 | 1/2 | 2 | 6 | 23 |
| 24/41 | 41/50 | 4 | 12 | 41 |
| 8/11 | 33/50 | 4 | 9 | 32 |
| 32/41 | 41/50 | 2 | 13 | 43 |
| 25/33 | 33/50 | 4 | 9 | 32 |
| 17/25 | 1/2 | 4 | 6 | 23 |
| 17/33 | 33/50 | 8 | 8 | 29 |

At D=63 the exact rational union upper is 0.9685687507781574...<1. The union expression cannot increase with D, by coupling extra independent Bernoulli trials; therefore a good endpoint and five disjoint null groups always exist for every D≥63. The same stronger affine-event argument at unbiased x=y=1/6 proves D≥64 using rank thresholds 9,8,13,6,13 in the prior corresponding endpoint order, with exact union upper 0.9771356572728105. Bias is a separate exact refinement. Earlier D70 and D79 bounds remain valid historical weaker versions; no claim D63 is optimal.

## 4. Pullback to the certified impossible root-constant D5 structure

Let five groups G_j be the nonempty disjoint relevant coordinate sets from Section3. Their indicator vectors W_j independent due disjoint supports. Define Ψ(c)=sum_j c_j W_j over F₂. Chosen full original mask b_*.
- Chosen endpoint lower: all W_j in its zero coordinates. Abstract mask c maps to original b_*+Ψ(c), toggling those groups 0→1. Comparable abstract c≤c' maps to original comparable in same order.
- Chosen endpoint upper: all W_j in its one coordinates. Same mapping toggles 1→0, so comparable order reverses; original pair-cut OR symmetric, hence still valid.
For abstract sign vector z define
 H_c(z)=F_{b_*+Ψ(c)}(Ψ(z)), with other original sign coordinates fixed zero.
At each c, mask fixed, sign substitution linear ⇒ H_c has degree≤2 in five sign bits. For any abstract proper comparable c≤c' and sign z, original masks differ by nonempty union of G_j on W=c+c', and original signs differ by Ψ(W). These are precisely admissible paired AP orientations of the original geometry, with each changed original position traversing t=0,1,2,3 or reverse. If upper case reverses order, inner and outer pair roles swap but OR remains unchanged. Therefore H repairs every abstract five-coordinate paired progression (proof requires only the actual comparable-mask OR relation; original weighted group norms may differ from abstract unweighted norms, but each has strict ABBA and same pair equality constraints).

At root c=0, H_0(z)=F_{b_*}(Ψ(z)). Every W_j is radical-null at b_* so translating by W_j changes F by zero at all signs. Inductively H_0 is constant on the five-dimensional sign cube. Thus H is a root-constant binary sign-quadratic D5 auxiliary, which the exact certified finite theorem [1] proves impossible. Contradiction. This completes D≤62 for the stated architecture, irrespective varying radicals or mask degree or nonlinear sign-quadratic coefficients.

## Evidence and scope

verify.py exact rectangle histogram and corner parity, integer/rational union inequality, dependency induction, actual group-restriction comparable mask/orientation AP controls, and verifies the source finite certificate manifest bytes if available (required proof status is separately replayable). No solver needed here. This theorem depends explicitly on the finite RUP-certified D5 premise, not on a solver-only result. Independent reviews requested. AI-assisted mathematical formulation and certificate verification; no formal Lean/Palomar/peer-review or global claim.

[1] Certified impossibility of root-constant arbitrary mask-dependent binary sign-quadratic D5 paired auxiliary, SHA256SUMS c7b086709b528993717133a090f379d5fbd66389f2ecc4ce44b620e24fa29427, 23,584-clause semantic-encoding verified and 48,230 RUP additions including final empty, raw proof archive independently replayable.
[2] Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction, SHA f0f2bd3da5ab0c18fa529946e86018f5c15edd741a66ee411bcdf49b180e05b9; independent cc2654d7eced0fa209a1128e8d1a85ffcefb5a3ff3470d6b76e660542fd799ff.

[3] Earlier D79 proof and thresholds, SHA d694e0b05e5b2ef9eb9df4a5c9be01a831fb78c86527e80e0de3e1d342759318; historical independent review applies to that earlier proof, not this new packet.

[4] Earlier five-group D70 proof, SHA 27bf7d53c5861a1ed376e649624d72c8dceee15e0b64a803e43c09fab0591999; not modified. This note changes the endpoint event and probability distribution only; certified D5 finite premise and all-scale restriction remain identical.
