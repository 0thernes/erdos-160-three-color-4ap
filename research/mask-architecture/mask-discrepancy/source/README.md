# Mask-dependent nonlinear auxiliaries: a cubic discrepancy interface, exact obstruction, and four-coordinate construction

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020: 05C15, 05D10, 05D05, 11B25.

## Abstract

For the paired-digit norm ABBA subfamily, we construct genuinely mask-dependent Boolean auxiliary labels using only ceil(D/4) bits, improving the exact full-coordinate projection cost ceil(D/2). We prove an exact 15-rectangle identity forcing every endpoint-discrepancy function independent of base mask and orientation to have algebraic degree at most three, even when the labels are arbitrary functions. This gives a sharp ceil(D/3) bound when one requires every direction to have a nonzero discrepancy, and a sharp ceil(D/4) bound when the zero-discrepancy directions are handled by an affine baseline. An exponential lower remains for arbitrary nonlinear baselines in the direction-only discrepancy architecture via a polynomial rank argument. The unrestricted Boolean OR condition is not resolved, and no global Erdős #160/4c bound is claimed.

## 1. Actual arithmetic interface

Use the paired-digit words of [1], in base B≥8 and 2D digits. Each block (t_i,3−t_i) has t_i∈{0,1,2,3}. In inner/outer bit b and orientation s, t_i=1+s_i for b_i=0 and t_i=3s_i for b_i=1. The norm is exactly 5D+4|b|. For any comparable b≤b' coordinatewise, W=support(b XOR b') nonempty, and any s, the four word points (b',s),(b,s),(b,s XOR W),(b',s XOR W) form a nonconstant coordinatewise AP: every changing block traverses t=0,1,2,3 or reverse. They also form a proper integer AP by injective digit encoding (reverse if necessary). The norm pattern is ABBA.

For a shared k-bit auxiliary F(b,s)∈F₂^k define
 d_b(W,s)=F(b,s)+F(b,s+W),
 R(b,b',s)=d_b(W,s)+d_b'(W,s).
All vector additions XOR. The necessary and sufficient condition on this subfamily is that d_b and d_b' are not both zero. Nonzero R is sufficient, not necessary: both cuts may be the same nonzero vector. This paper restricts arithmetic claims to those paired-word progressions, not all possible box APs or arbitrary source stamp systems.

## 2. Explicit cubic mixed-discrepancy realizations

For each nonempty coordinate set T of size at most 3 define a Boolean function F_T(b,s):
- |T|=1, T={i}: b_i s_i.
- |T|=2, T={i,j}, i<j: b_i s_j.
- |T|=3, T={i,j,k}: b_i s_j s_k + b_j s_i s_k + b_k s_i s_j.

Their mixed endpoint discrepancy equals product_{i∈T} W_i identically, independent of b,s. For the singleton, the mixed difference is W_i²=W_i; for pair, W_iW_j. For triple first differencing b gives W_i s_j s_k+W_j s_i s_k+W_k s_i s_j. Differencing s by W yields each s-linear term twice (cancel), and three copies of W_iW_jW_k (one remains). This holds for all b,b'=b+W and s even without comparability.

For a block C of size at most 3 set F_C=sum_{∅≠T⊆C}F_T. Its discrepancy equals OR_{i∈C}W_i over F₂, since 1+product(1+W_i)=sum of all nonempty monomials. Partition D coordinates into blocks of ≤3; their F_C bits give nonzero R for every W≠0. Thus k=ceil(D/3) suffices for the strong nonzero discrepancy version.

Better, partition into blocks of ≤4. For each block take the first up to three coordinates C, and, if a fourth j exists, use one bit F_C(b,s)+s_j. The common linear bit cancels from R. For any nonzero W select a block it hits. If it hits C, R bit is one, so at least one cut nonzero. Otherwise it hits the fourth coordinate only; F_C depends exclusively on C, so the two derivatives of that bit both equal 1, independent of b,s. The disjunction holds. Hence k=ceil(D/4) suffices for the actual OR condition on the paired-word subfamily. In these constructions F(0,s) is affine (zero or the chosen leftover coordinates). This is an actual fully specified mask-dependent nonlinear family, but still exponential palette and no demonstrated negligible overhead on Behrend scales.

## 3. Exact 15-rectangle identity for direction-only discrepancies

Suppose arbitrary F has R(b,b',s)=P(W) with P independent of b,s whenever b≤b', W=b+b'≠0. Set P(0)=0. This hypothesis is strong: no assumption that all valid F satisfy it. Coordinates of F and P are Boolean.

The following certificate consists of 15 triples (b,b',s) in the 4-cube, written as decimal encodings of bit masks (least significant bit coordinate1):
 (0,3,9), (0,7,10), (0,11,2), (0,15,2),
 (1,3,8), (1,7,10), (1,11,2), (1,15,2),
 (2,3,8), (2,7,8), (2,11,0), (2,15,0),
 (3,7,8), (3,11,0), (3,15,0).
For each use the four corners (b,s),(b,s XOR W),(b',s),(b',s XOR W). Every b is contained in b'. The W masks, in order, are
 3,7,11,15,2,6,10,14,1,5,9,13,4,8,12.
They exhaust all 15 nonzero masks exactly once. Every individual (b,s) corner occurs an even number of times (exact verifier and parity list are provided). Summing R over these triples therefore cancels identically for **every** F.

Embed the four abstract coordinates as any four pairwise disjoint nonempty groups of original coordinates U₁,...,U₄: replace each bit mask by the union of its selected U_i, all other coordinates fixed zero. Disjointness preserves XOR, comparability and all repeated corners. Thus
 sum_{∅≠I⊆[4]} P(1_{union_{i∈I}U_i})=0.
This proves P has algebraic normal form of degree at most 3. To see this without assuming polynomial regularity, let Q be the unique multilinear polynomial of degree≤3 matching P at masks of weight≤3 (determine its coefficients by triangular inclusion-exclusion over F₂). For any mask of weight≥4, split its support into four nonempty disjoint groups. The identity expresses P at the full mask as the sum on proper unions. Q satisfies the identical relation because substitution of four disjoint group bits yields degree≤3 in those four variables, so its full 4-dimensional parity sum vanishes. Induction on weight gives P=Q. This argument applies componentwise to arbitrary k-bit F. The construction in Section2 realizes every degree≤3 Boolean P of zero constant term, so the characterized direction-only discrepancy space is exactly the space of such polynomials (componentwise). No higher-degree direction-only bit can be used even if F itself is of arbitrary degree.

## 4. Sharp bounds for two explicit interfaces

Elementary Boolean parity lemma: if polynomials P₁,...,P_r of degrees with total <D have just one common zero on F₂^D, a contradiction follows by expanding product_j(1+P_j). This is the common-zero indicator in F₂; after multilinear reduction every monomial has degree<D, hence sums to zero over F₂^D (there is an unused coordinate). But exactly one zero would give sum one. The lemma requires no external Chevalley-Warning machinery.

(a) If one requires direction-only R=P(W) and P(W)≠0 for every W≠0, all zero-constant components have degree≤3 and unique common zero0. Hence 3k≥D. Section2 gives equality at k=ceil(D/3), so exact bit cost within this stronger interface.

(b) Suppose instead actual OR cuts, direction-only R=P(W), and baseline F(0,s)=a+L s affine over F₂. For any W with P(W)=0, compare b=0,b'=W. The two derivatives are equal and must be nonzero when W≠0. Hence L(W)≠0. Thus joint polynomials (P,L) have unique common zero0. Their total degrees are ≤3k+k=4k, so D≤4k. Section2 attains k=ceil(D/4) within this interface.

The baseline condition is important. For k=1 it can be removed: if P(W)=0 then derivative F(0,s+W)+F(0,s) equals one for all s when W≠0. The set C of W with constant derivative (including zero) is a linear subspace; constant derivative value is a linear function on C because differences telescope under translation. Extend this functional to all F₂^D. Every nonzero W with P(W)=0 lies in C and has value one. Apply the same degree sum 3+1 parity lemma to P and the extended functional. Therefore D≤4 for a binary direction-only discrepancy label even with arbitrary nonlinear baseline. This does not exclude a binary label in D≥5 whose discrepancy depends on b or s.

## 5. Arbitrary baseline in direction-only architecture: exponential lower

Retain actual OR and direction-only R=P(W), with arbitrary F(0,s). Let A be a color class in its baseline palette. For distinct s,t∈A, W=s+t, the first derivative for b=0 is zero, so the other for b'=W must be nonzero: P(W)≠0. Define H(W)=product_{j=1}^k(1+P_j(W)), degree≤3k. Then H(s+t) equals one on the diagonal of A×A, zero off diagonal. Its matrix over F₂ has rank |A|.

Expand H(s+t) into multilinear monomials in s,t (reducing powers on bits). Each term has total degree≤3k, so at least one side has degree≤floor(3k/2). Partition terms by such a side and collect all low-degree monomials. This represents the matrix as a sum of at most 2 sum_{j=0}^{floor(3k/2)} binom(D,j) rank-one matrices (take binom=0 for j>D). Hence |A| is at most this number; there are ≤2^k baseline classes. Exact necessary inequality:
 2^D ≤ 2^{k+1} sum_{j=0}^{floor(3k/2)} binom(D,j).

If k≥D/3 then a linear lower is already immediate. Otherwise put a=k/D and use the binomial entropy bound at floor(3k/2)/D≤1.5a<1/2. It follows that
 1 ≤ a + H₂(1.5a) + 1/D,
where H₂ is the binary entropy. The continuous left-hand function a+H₂(1.5a) is increasing from 0 to >1 on [0,1/3]; its unique level-one root is approximately 0.1733089. Thus liminf k/D ≥ that root in this exact interface. This is an asymptotic lower strictly for direction-only discrepancy, not a solution for arbitrary OR labels. The 1/D error is explicit.

## 6. Research scope and evidence

At Behrend-like paired block scale N=B^{2D}, log B=Θ(D), any linear-in-D bit cost gives Ω(sqrt(log N)) log auxiliary overhead. Our actual constructions are scoped to the paired-word subfamily, so do not establish an all-box or all-scale #160 bound. The exact lower interfaces are relevant when a full no-carry norm class family contains the paired subfamily and auxiliary has their stated structure. Arbitrary mask-dependent F with direction discrepancy depending on b,s is a genuine escape not excluded. The direction-only restriction was not inferred from OR. An allowed repair can use both equal nonzero cuts, a fact central to the ceil(D/4) construction.

The finite controls verify the full rectangle certificate, cubic identities and constructions on all masks/signs for dimensions up to 6, exact paired orientation geometry source-bound in [1], and arithmetic rank/degree thresholds. No formal Lean or Palomar replay; proof analytical. AI assistance supported formulation, computation, and verification. No public or canonical changes here.

[1] A. S. Donahue, Scale chains and auxiliary-color barriers for no-carry norm colorings, Dec 26 2026, private packet SHA256SUMS e9299051f012a53e984fd6a7d2e45f854e2164c47527ba35f456a51a71fa1850; independent review SHA337a891b9fc3edb7571fe08a73408e72d5d3b602bb2bb6349beafccc32d1afce.
