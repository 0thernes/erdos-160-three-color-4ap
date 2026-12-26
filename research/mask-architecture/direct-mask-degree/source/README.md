# Direct algebraic-degree obstruction and sharp low-degree mask-linear constructions

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 11B25, 12D10.

## Abstract

For the actual paired-digit comparable-mask progression family, any direct k-bit refinement whose coordinate functions have bounded Boolean algebraic degree must use linearly many bits. The proof uses only comparable pairs with lower mask zero, not a direction-only discrepancy or block factorization. In the sign-linear interface with mask coefficient degree r, the exact lower D≤k(r+2) is attained for r=1,2,3 by explicit constructions. A 2-SAT criterion characterizes one-coordinate gluing of given sign-linear binary tables; an explicit eight-clause contradiction rules out one fixed-table extension, not arbitrary six-coordinate solutions. Unrestricted growing-degree direct nonlinear functions remain open; no full-box or global #160/4c claim.

## 1. Actual paired geometry

On D paired digit positions in base B≥8, each (t_i,3−t_i) has t_i=1+s_i for b_i=0 and t_i=3s_i for b_i=1. Norm is 5D+4|b|. For any b≤b' coordinatewise with W=b XOR b' nonzero and any s, the four word points ordered (b',s),(b,s),(b,s XOR W),(b',s XOR W) are a nonconstant coordinatewise progression with each changing t_i traversing 0..3 or its reverse. They are a proper integer AP by radix injectivity, up to reversing sign of step. Outer and inner norms distinct ABBA. A shared k-bit auxiliary F(b,s)∈F₂^k repairs every such AP iff its two pair differences are never both zero:
 F(b,s)+F(b,s+W) ≠0 OR F(b',s)+F(b',s+W) ≠0.
This is the condition on this subfamily, not every other full-box AP.

## 2. General direct algebraic-degree obstruction

Every Boolean function has a unique multilinear algebraic normal form (ANF) over F₂. Do not presume low degree unless explicitly hypothesized. For any valid F, take b=0, b'=W, s=0 for every W≠0, and define vector polynomials
 P(W)=F(0,0)+F(0,W), Q(W)=F(W,0)+F(W,W).
At W=0 both vanish. For every other W the paired condition says not both vanish. Hence the 2k coordinate equations have unique common zero0.

Elementary parity lemma: if Boolean polynomials R_j have summed degrees <D, then product_j(1+R_j) has degree<D after reducing x_i²=x_i, so its sum over F₂^D is zero mod2 (every monomial misses a variable). This is the indicator of common zeros: they cannot number exactly one. Identically zero components may be omitted, nonzero constant components cannot occur here since P(0)=Q(0)=0. Therefore
 D ≤ sum_{i=1}^k (deg P_i + deg Q_i)
where zero polynomial degree is counted as zero. In particular if F coordinates have total degree≤r then D≤2kr. If bidegrees are ≤(r_b,r_s), then P degree≤r_s and Q≤r_b+r_s, so D≤k(r_b+2r_s). Only sign-dependent terms matter since sign-independent terms cancel in pair differences; these bounds may be sharpened by actual P,Q degrees.

For sign-linear F(b,s)=a(b)+A_b s with k rows, suppose each entry of A_b as function of mask b has ANF degree≤r. Affine offset a(b) cancels. Then P=A_0 W linear, Q=A_W W degree≤r+1. Consequently
 D ≤ k(r+2).
For r=0 the rows never depend on mask; P=Q and every nonzero W must have A_0W nonzero, giving the stronger exact D≤k (attained by the identity sign map). For arbitrary r≥1 the bound above is global across all coordinates and does not assume separability, block independence, or direction-only discrepancy. At Behrend paired scale N=B^{2D}, log B=Θ(D), any bounded-degree direct sign-label construction needs Ω(D) bits and cannot yield o(sqrt(log N)) overhead. For sublinear k, some actual degree or the average degree sum must diverge. No bound for arbitrary unbounded-degree F is asserted.

## 3. Sharp sign-linear mask degree r=1,2,3

One-bit explicit base cases:
- r=1, d=3, F(b,s)=b_1 s_1+b_2 s_2+b_1 s_2+s_3 (1-based coordinates). On the first two coordinates the endpoint discrepancy is W_1+W_2+W_1W_2=OR(W_1,W_2); if neither changes and W_3=1 both cut bits equal1. Thus exact.
- r=2, d=4, coefficient row mask A[b] in decimal b order 0..15:
 7,6,12,9,8,3,2,13,12,9,7,6,2,13,8,3.
- r=3, d=5, coefficient row mask A[b] in decimal b order 0..31:
 4,25,15,30,1,21,14,3,28,3,18,21,28,31,23,25,
 23,30,20,5,19,25,21,18,13,18,27,8,13,4,31,15.
For table cases F(b,s)=popcount(A[b] AND s) mod 2. A direct finite check tests every proper comparable mask pair, verifying parity(A[b]&W) or parity(A[b']&W) nonzero; orientation s cancels by linearity. Separate Möbius transform of each column gives its exact ANF degree, max2 and max3 respectively. Tables were solver-discovered, no solver is needed for certification and no optimality solver claim is used.

For arbitrary D and each r∈{1,2,3}, partition into blocks of size r+2, last smaller (restrict unused mask/sign bits to zero). Output each block's one-bit label, a vector of length ceil(D/(r+2)). Any proper comparable mask pair activates at least one block; that bit supplies a cut. The global coefficient functions have degree≤r, and the general lower is k≥ceil(D/(r+2)), so this is exact minimal bit count **within the sign-linear mask-degree-r interface** on the paired family. This is not optimality among arbitrary sign-linear functions of higher degree or arbitrary nonlinear F.

## 4. Exact one-coordinate gluing criterion (binary sign-linear case)

For given two valid D-coordinate binary sign-linear row tables A^0,A^1, use them as rows depending on the added mask bit e∈{0,1}. Add a coefficient c^e_b (one bit) multiplying the added sign bit. For transitions not changing e, the old table suffices and the added sign contribution cancels. For transitions changing e=0→1, old masks b≤b' may be equal, W=b XOR b'. The added sign bit flips, so their two derivatives are
 parity(A^0_b & W)+c^0_b, parity(A^1_b' & W)+c^1_b'.
Thus a valid D+1 extension of this form is EXACTLY a 2-SAT problem: for every comparable b≤b', forbid c^0_b=parity(A^0_b&W) and c^1_b'=parity(A^1_b'&W) simultaneously. This includes equality W=0, forbidding both new coefficients zero. Conversely, if the clauses hold, every changed or unchanged added-coordinate transition is repaired. It is a possible growing-table search interface, not a guarantee suitable pairs exist.

For the **fixed** five-coordinate one-bit table A from [1], no extension with both slices A^0=A^1=A is possible, even arbitrary row-dependent added coefficients. Exact small contradiction: encode c^0_b as variable b+1, c^1_b' as variable 33+b', negation by negative index. Each comparable pair gives clause (x,y), with x positive index if parity(A_b&W)=0, negative if 1, and similarly y. Its implications are ¬x→y and ¬y→x. The following paths occur:
 1→−35→3→−39→−1
 −1→−36→4→40→1.
The first four implications arise from comparable pairs (0,2),(2,2),(2,6),(0,6); second from (0,3),(3,3),(3,7),(0,7). Either assignment of variable1 yields contradiction. The included verifier certifies all eight implications exactly from the actual table. This is not a proof that no pair of different five-coordinate tables can glue, nor that no direct D6 solution exists. Bounded search for other tables was inconclusive and omitted from this proof.

## 5. Evidence and next gate

verify.py checks the exact tables, Möbius degree transforms, every proper comparable pair in the base constructions, direct block compositions on small dimensions, and the explicit gluing certificate. Algebraic parity argument is analytical; no Lean, Palomar, peer review or global bound. AI-assisted solver discovery, formulation and verification. The unrestricted direct-map challenge now sharply requires growing algebraic degree to achieve negligible overhead; no such scalable construction is provided here. Independently compressed block summaries cannot be reaggregated away by the prior theorem [2].

[1] Five-coordinate mask-dependent linear auxiliary, SHA ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a; independent review 3500530ed6868d7180eeb5d63cb4ae27c34e784b8b0e4ea3aff1ed18545c232f.
[2] Information barriers for independent block aggregation, SHA d1043f1616e0dbedf2c12bc71ddc528004590ec6ad1b00ed49dcd5c9df94cdc1; independent review aac8e4d90743fca25f987351a458aeb10821c93b94b115a800d85209e5f311a0.
