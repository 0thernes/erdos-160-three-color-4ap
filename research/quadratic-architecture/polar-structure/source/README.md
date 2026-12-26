# Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Scope and main results

For arbitrary mask-dependent binary sign-quadratic auxiliaries on the actual paired-digit ABBA family, affine derivative compatibility constrains polar matrices. If they share a common radical, the polar family has exact affine alternating trilinear structure and rank at most two. Even with fully varying radicals, a 15-rectangle identity gives a probabilistic low-restricted-rank requirement on at least one Bernoulli mask distribution. These are **binary sign-quadratic architecture** results, not bounds for arbitrary higher-sign-degree labels, multi-bit outputs, all norms, selected subfibers or global Erdős #160/4c.

## 1. Actual arithmetic test and affine derivative criterion

Use D paired positions (t_i,3−t_i) in base B≥8, with t_i=1+s_i for mask b_i=0 and 3s_i for b_i=1. Each block norm is 5 or 9, total 5D+4|b|. For comparable b≤b' and W=b XOR b'≠0, the four points (b',s),(b,s),(b,s+W),(b',s+W) form a proper integer AP up to reversing direction: in changed positions t traverses 0,1,2,3 or reverse; inactive positions fixed, radix map injective. Norms ABBA. Thus at least one of the binary auxiliary differences must be 1.

Write F_b(s)=c_b+A_b·s+Q_b(s) over F₂, Q_b homogeneous squarefree quadratic, B_b its alternating polar matrix (symmetric zero diagonal in characteristic2). Arbitrary dependence on mask b permitted. Then
 d_b(W,s)=A_b·W+Q_b(W)+(B_b W)·s,
since c cancels and polarization gives Q_b(s+W)+Q_b(s)=Q_b(W)+sᵀ B_b W.
The two affine functions d_b,d_b' have no common zero iff at least one is constant1, OR both have nonzero identical linear vector and opposite constants. Proof: if neither constant1 and one constant0, the other affine function either zero or has a zero; if both nonconstant distinct, over F₂ their linear forms are independent, so simultaneous equations onto F₂² and common zero; if same nonzero vector, no common zero precisely when constants opposite. In particular whenever both polar vectors B_bW,B_b'W are nonzero, they are equal and the endpoint discrepancy R=d_b+d_b' is identically1 for that edge. This criterion is exact per paired transition and all orientations.

## 2. The rectangle identity and common-radical rank wall

Recall exact 15-rectangle parity certificate from [2]. Abstract 4-bit masks encoded 0..15; triples (b,b',s):
 (0,3,9),(0,7,10),(0,11,2),(0,15,2),
 (1,3,8),(1,7,10),(1,11,2),(1,15,2),
 (2,3,8),(2,7,8),(2,11,0),(2,15,0),
 (3,7,8),(3,11,0),(3,15,0).
Each comparable pair b≤b', W=b XOR b' nonzero, all 15 W once. Each corner (b,s),(b,s+W),(b',s),(b',s+W) occurs an even number of times; exact check included. Sum of all 15 R values is zero for ANY Boolean function F, not just polynomial. Embedding four coordinates as any four pairwise disjoint nonempty original groups U_i preserves XOR, comparability and repeated corners; may add a common base mask A disjoint from all groups, and set sign outside groups fixed. Thus if both polar vectors nonzero on every edge of such an embedded certificate, all 15 R=1 by Section1, contradiction (odd). At least one endpoint polar derivative must vanish.

If all B_b have common radical K (kernel), and their entries arbitrary mask-dependent, rank r=D−dim K. Were r≥4, choose four coordinate unit vectors independent modulo K (columns generating quotient, select basis subset). Their nonzero sums all outside K. Embed the certificate in these four singleton coordinates: every W outside common K makes both polar vectors nonzero. Contradiction. Thus r≤3, and alternating rank is even, so r≤2. The elementary even-rank fact: if alternating bilinear form not zero, choose vectors u,v with pairing1. Their nondegenerate dimension2 span has orthogonal complement giving a direct sum (subtract the appropriate u,v pairings); iterate. In rank2, every B_b descends to a nondegenerate alternating form on same two-dimensional quotient F₂^D/K. The only such form in any fixed quotient basis has matrix [[0,1],[1,0]] (nonzero off-diagonal entry must1), so all B_b are identical. Rank0 all B_b zero. This covers the earlier common polar case and, in particular, cannot have nonsingular varying polar matrices at D≥4. It does not say that all valid varying radicals are common.

## 3. Exact ANF structure of compatible common-radical polar families

This is an additional structural fact independent of the rank-wall shortcut. Under common radical K, validity implies B_b W=B_b' W for every comparable b≤b' (W outside K: both nonzero and equal; inside K: both zero). We characterize a homogeneous coefficient row.

Let arbitrary scalar coefficient functions a_i(b) over F₂ satisfy
 Σ_{i∈W}(a_i(b)+a_i(b+W))=0 whenever b has all W coordinates zero.
Use Boolean multilinear ANF. For singleton W={i} this says a_i independent of b_i. For W={i,j}, because each row independent of its own bit, the relation becomes Δ_j a_i(b)=Δ_i a_j(b) on b_i=b_j=0. Equality on all remaining bits gives exact coefficient consistency: for every S containing i,j and no other restriction, coefficient of monomial b^{S\{i}} in a_i equals coefficient of b^{S\{j}} in a_j. For any nonempty S these coefficients are therefore common across i∈S (singleton vacuous). Define a squarefree potential P(b) with that coefficient on b^S and arbitrary constant. Then a_i=∂_i P formally (Boolean discrete derivative matches multilinear derivative).

For W any triple of coordinates, the sum of derivatives of a_i for i∈W can be evaluated monomial by monomial. Let a potential monomial have support S. If |S∩W|=0 no contribution. If size1 the i-th derivative no longer sees any changed coordinate, difference0. If size2 the two identical terms cancel. If size3 the three identical terms leave b^{S\W} on the outside coordinates (all W bits zero at b, one at b+W). The relation for this triple thus forces every potential monomial with S⊇W to have coefficient0, since outside bits arbitrary and ANF unique. Vary triples: P degree≤2. Thus a_i affine, with coefficient of b_j symmetric in i,j and zero on own i.

Apply rowwise to B_b[j,i]. Each entry has form C_{ji}+Σ_ℓ T_{jiℓ} b_ℓ, with T_{jiℓ}=T_{jℓi}, zero if i=ℓ. Polar symmetry B_b[j,i]=B_b[i,j] yields symmetry in j,i; diagonal zero yields all repeated-index coefficients zero. Therefore C alternating and T a fully symmetric three-index array with repeats zero (equivalently alternating trilinear form in characteristic2). Write B_b=C+T(b,−,−). Conversely any such family satisfies B_b W=B_b+W W by symmetry and repeated-variable cancellation.

For Q_b(s) chosen homogeneous squarefree with polar B_b, at comparable masks the difference
 Q_b(W)+Q_b'(W)=Σ_{i<j}(B_b+B_b')_{ij}W_iW_j
 = Σ_{i<j<ℓ} T_{ijℓ} W_iW_jW_ℓ,
since each unordered distinct triple counted three times, i.e. once modulo2. On W outside K the affine derivative criterion then forces (A_b+A_b')·W=1+T_3(W), where T_3 is this cubic. Summing over any embedded four-coordinate certificate outside K again contradicts 15 ones plus zero sum of a cubic polynomial on a four-dimensional Boolean cube (unused coordinate parity for each degree≤3 monomial), and sum of endpoint discrepancy zero for the sign-linear function A_b·s. This corroborates Section2 and explicit common-radical classification.

## 4. Varying-radical probabilistic restriction

No common radical assumption now. For a mask b let
 r_out(b)=rank of B_b restricted to columns indexed by zero coordinates of b,
 r_in(b)=rank of B_b restricted to columns indexed by one coordinates of b.
We show an exact average low-rank necessity for every valid binary sign-quadratic refinement, without asserting all masks low rank.

Independently assign each original coordinate uniformly to one of six categories: A (fixed base mask1), C (fixed0), U₁,U₂,U₃,U₄ (four abstract groups). Set sign bits outside groups zero. All four groups nonempty except probability≤4(5/6)^D by union bound. In a certificate edge with abstract lower mask l and upper u, full lower b=A∪groups indexed by l, full upper b'=A∪groups indexed by u, W=groups indexed by l XOR u. On event of all groups nonempty, Section2 implies some edge endpoint polar vector vanishes. Hence probability at least 1−4(5/6)^D of the union of the 30 endpoint null events.

Conditional on a fixed full lower mask b, every coordinate outside b independently belongs to any of the 5−|l| categories C or unused group, equally likely (original assignments independent and conditioning on coordinate-membership events factors). Among them |l XOR u| categories make W. Thus W bits on zero coordinates iid Bernoulli p=|l XOR u|/(5−|l|), zero on ones. Since W nonempty abstractly, denominator≥2, includes C not in W, and at most5; hence 1/5≤p≤4/5. Analogously conditional on upper b', inside each one coordinate independently among 1+|u| categories A and selected groups; p'=|l XOR u|/(1+|u|)∈[1/5,4/5], outside W zero. (The distributions are not conditioned on nonemptiness of all groups; use unconditional bounds plus the union failure estimate.)

For fixed b of restricted rank r, choose r independent columns of B_b in the relevant coordinate set. Condition on all other Bernoulli bits; equation B_bW=0 determines at most one assignment of those r bits (the corresponding linear map injective). Each possible assignment has probability at most max(p,1−p)^r≤(4/5)^r. Therefore the exact necessary inequality, sum over the 15 abstract edges, is
 1−4(5/6)^D ≤ Σ_edges [ E_b (4/5)^{r_out(b)} + E_b' (4/5)^{r_in(b')} ].
Here each b is distributed iid Bernoulli((1+|l|)/6), each b' iid Bernoulli((1+|u|)/6). The expectations differ with edge; no independence between endpoint events assumed, only union bound.

For any integer threshold R≥1, E(.8)^rank ≤ Pr(rank<R)+(.8)^R. Thus the sum of the 30 low-rank probabilities is at least 1−4(5/6)^D−30(4/5)^R. At D≥32,R=20, exact rational inequality 1−4(5/6)^32−30(4/5)^20>16/25=0.64. At least one of the 30 endpoint Bernoulli mask distributions (parameter in [1/6,5/6]) gives probability > (16/25)/30 = 8/375 of its relevant restricted rank <20. This yields a dimension-independent rank bottleneck in some distribution despite arbitrary mask-varying radicals. It does not assert that every mask has low full rank, or even that both ranks at this endpoint are low; no universal coefficient follows.

## 5. Evidence and open scope

verify.py checks exact 15 corner parity, exhaustive scalar homogeneous row classification on 3 bits, alternating trilinear cubic identity and quotient rank2 uniqueness, exact conditional Bernoulli distribution of each edge on small embeddings, and rank conditional probability on finite matrices; rational 0.64 bound exact. All proofs analytical, no Lean or Palomar. AI-assisted formulation and verification.

Bounded solver searches for D6 rank-one cross-sign slice changes were inconclusive; common rank2 canonical column types have fifteen solver UNSAT and one unknown from that test, not certified and not asserted as a global D6 disproof in this packet. A separate analytic obstruction addresses the remaining special pattern. Fully varying radicals, higher degree sign and direct sublinear-bit schemes remain new research opportunities.

[1] Scale chains and auxiliary-color barriers for no-carry norm colorings, SHA e9299051f012a53e984fd6a7d2e45f854e2164c47527ba35f456a51a71fa1850.
[2] Mask-dependent nonlinear auxiliaries: cubic discrepancy interface, SHA c611cd4e8abd3e6205f8a5e4d1fa81c3b6338b2815840549aa985f70a0d49498; independently reviewed cb78f64ebce0cc33ebec202787ae57ab1aadf724437d617bde479bd8ba0068be.
