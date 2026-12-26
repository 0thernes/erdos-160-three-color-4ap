# Rank-two sign-quadratic auxiliaries: a cross-mask seam and finite dimension wall

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Scope

We prove a separate analytic obstruction for binary paired-word auxiliaries F_b(s)=Q(s)+A_b·s+c_b with a **common** sign-quadratic Q of polar rank exactly two, while A_b and c_b may depend arbitrarily on the full mask. A cross-mask identity forces an old slice's outgoing coefficients to be affine on its complement. Four disjoint radical groups plus one disjoint nonradical group are then impossible. Every rank-two polar in D≥10 has such groups; also the D=6 column pattern four zeros and two independent nonzero columns is impossible. Together with [1], all common-radical nonzero sign-quadratic binary forms in D≥10 are excluded; sign-linear rank0 remains open. No claim that other rank-two D6 types are impossible here; solver searches are not certificates. No arbitrary varying radical, higher sign-degree, general paired-coloring, all-box or global #160/4c lower.

## 1. Arithmetic and restriction to group coordinates

Use the actual paired-digit ABBA family: for each position (t_i,3−t_i) in base B≥8, t_i=1+s_i if mask b_i=0, 3s_i if b_i=1; squared norm5 or9. Every proper comparable-mask transition b≤b' with W=b XOR b'≠0 gives proper integer 4AP up to reversal with signs s,s+W in its inner and outer pair (orient changed coordinates forward/reverse). Need one binary auxiliary difference nonzero. For common quadratic Q of polar B, pair cut at b equals A_b·W+Q(W)+sᵀBW. If BW≠0, both cut vectors are same nonconstant linear function of s with possibly differing constants; absence of common zero is equivalent to opposite constants. Thus
 (A_b+A_b')·W=1  whenever b≤b', BW≠0.                 (1)
Offsets c cancel.

Let K=ker B. Suppose U₁,...,U_d are nonzero vectors in K with pairwise disjoint supports and V another nonzero vector with disjoint support, BV≠0. Restrict original masks and signs to these d+1 group directions (everything outside groups fixed zero). Group bits embed as unions, preserving comparability, XOR and actual paired progressions. Denote old (radical) group masks by b∈F₂^d and added bit e. On the old radical coordinate span, Q restricted is linear since polar zero there, and Q(W) additive on that span. Fixed added sign contribution also has zero polar with radical W. Absorb this common radical linear form into the old coefficient rows. Let X_b be the resulting old row at full group mask (b,0), Y_b at (b,1) (one coefficient per radical group, sum over its original coordinates). Both are valid binary sign-linear tables on old radical groups for transitions keeping e fixed. Let c_b,d_b denote the original coefficient A at (b,0),(b,1) on added group V; this is separate from canceled mask-only offsets. The added group is nonradical, hence any new-active difference W+V with old radical W has nonzero polar. Formula (1) for all comparable b≤S (including equality) gives
 X_b·(S+b)+Y_S·(S+b)+c_b+d_S=1.                       (2)
The absorbed common radical linear form cancels in this equation. Taking S=b shows d_b=1+c_b. Thus exactly
 X_b·(S+b)+Y_S·(S+b)=c_b+c_S                         (3)
for all subset masks b⊂S (equality allowed).

## 2. Cross-mask seam forces outgoing affine coefficients

Use (3) with b=0: Y_S·S=X_0·S+c_0+c_S. For arbitrary b⊂S rearrange:
 Y_S·b= X_0·S+c_0+c_b+X_b·(S+b).                    (4)
In particular for e_i⊂S,
 Y_{S,i}=(X_0+X_{e_i})·S+c_0+c_{e_i}+X_{e_i,i}.
Sum this singleton formula over i∈b and compare with (4). For fixed b, identity holds for all supersets S of b. Comparing coefficient of any unrestricted bit S_j, j∉b, gives
 X_{b,j}=X_{0,j}+Σ_{i∈b}(X_{0,j}+X_{e_i,j}).          (5)
This is an affine function on complementary positions. No assumption about mask-degree of X,Y or c was used. Incoming coefficients X_{b,j} for j∈b are not constrained by (5).

Use validity of X at old top mask S=all d ones. For every nonempty W⊂S set lower b=S\W. The old two cuts X_{S\W}·W and X_S·W must not both vanish. Formula (5) for j∈W implies first expression, extended to all Boolean W, is
 G(W)=Σ_j W_j[ X_{0,j}+Σ_i (1+W_i)(X_{0,j}+X_{e_i,j}) ].
Thus G has degree≤2 after multilinear reduction. The second L(W)=X_S·W is linear. At W=0 both vanish; validity says this is the unique common zero. The elementary Boolean parity lemma [2] applied to (1+G)(1+L) gives d≤3: if d>3, degree≤3<d, sum over Boolean cube zero mod2 because each monomial misses a coordinate; unique zero would give sum1. Contradiction. Therefore **four disjoint nonempty radical groups and one disjoint nonradical group cannot occur** in any valid binary common-quadratic auxiliary.

## 3. Packing radical groups for rank two

Rank2 B means its standard coordinate columns lie in a 2-dimensional F₂ image, so there are exactly three possible nonzero column types (at least two occur), plus zero. Reserve one coordinate V having any nonzero type. Of the remaining M=D−1 coordinates, take every zero column as a singleton radical group, pair equal nonzero columns into radical groups (sum cancels), and if one leftover of all three distinct nonzero types remains, group that triple (their sum is zero in F₂²). All groups are nonempty and disjoint and avoid V. If z zero columns among remaining, n=M−z nonzero, with ℓ∈{0,1,2,3} odd-type leftovers, number of groups is
 z + (n−ℓ)/2 + 1_{ℓ=3}.
If n even, ℓ=0 or2, giving ≥z+(n−2)/2; if n odd, ℓ=1 or3, giving z+(n−1)/2. In either case ≥floor((M−1)/2). For M≥9 (D≥10) this gives at least4 radical groups. Hence common sign-quadratic rank2 impossible in D≥10 for binary auxiliary. At D=6 with four zero columns and two independent nonzero columns, reserve one nonzero and use the four zero singleton groups, same contradiction. More generally the exact packing criterion above may rule out other column patterns below D10, but no completeness claim about smaller dimensions.

If polar family varies with b but shares common radical rank2, [1] proved all such polar forms coincide (unique nondegenerate alternating form on F₂² quotient), so the same wall applies. Rank≥4 common radical is already impossible by [1], rank0 reduces to ordinary sign-linear and is not ruled out. Fully varying radicals can evade this fixed group restriction; [1] gives only an average rank bottleneck, not an unrestricted disproof.

## 4. Evidence and open search

verify.py independently checks the seam identity consequences on every basis vector of its homogeneous linear solution space for d≤5 (hence all solutions), exhaustive degree≤2/linear unique-zero obstruction at d=4, radical-group packing for all sorted type counts through D=32, and actual paired-word arithmetic. These checks support the analytic arguments, not any untested smaller-dimension classification. Solver searches over the other 15 canonical rank2 D6 column types were UNSAT statuses only and have not been proof-certified in this packet. The former unknown type with four zero columns is resolved analytically here. No model claimed. AI-assisted derivation/verification; no Lean or Palomar and no public/canonical changes.

[1] Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction, SHA f0f2bd3da5ab0c18fa529946e86018f5c15edd741a66ee411bcdf49b180e05b9.
[2] Direct algebraic-degree obstruction and sharp low-degree mask-linear constructions, SHA fd9ff0126d28a3c0be322b3d7be4fa960d4dcd7aa9c3a22313604a6c70508fb4.
