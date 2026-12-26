# Exact root-constant binary sign-quadratic paired auxiliary capacity: dimension four

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25, 68T20.

## Exact theorem

There is no binary auxiliary F_b(s) on the D=5 paired-digit comparable-mask family such that:
 (i) F_b is a Boolean polynomial of sign degree≤2, with **arbitrary mask dependence**, not necessarily common quadratic or common radical;
 (ii) F_0(s) is constant in all sign bits;
 (iii) every proper comparable-mask paired progression receives at least three refined (norm,auxiliary) labels.

This proves a root-constant finite obstruction on the specified actual paired word family only, not all D5 quadratic maps (baseline constant needed here), not arbitrary higher-sign-degree/multibit, not full-box or global #160/C4c. The finite theorem is a computational certificate independently checked through RUP, not merely solver status. No Lean/Palomar or peer-review claim.

## Exact attainment at D4, even sign-linear

Let row coefficient masks in b order 0..15 be
 0,15,6,13,12,9,3,10,10,3,9,12,5,6,15,8.
Set F_b(s)=popcount(A_b AND s) mod2. Root b=0 constant zero, sign degree1. Every proper comparable b≤b' has at least one nonzero cut on W=b XOR b'; exact verifier checks all65 mask edges and all16 orientations, 1040 actual proper integer paired APs with exact norms and cuts. An optional sign-quadratic variant adds polar code30 at mask15 only (lex pair order), all other masks polar zero; verified as well, but no need for this extra term.

Any root-constant sign-quadratic auxiliary in any larger dimension D≥5 restricts to five coordinates by holding remaining masks/signs fixed at zero; comparability, proper paired AP cut property, sign degree≤2, and constant baseline preserved. Thus the certified D5 impossibility and D4 witness establish **exact maximum dimension four for root-constant binary sign-quadratic auxiliaries**, also exact for root-constant sign-linear. This does not apply to nonconstant baseline (existing D5 one-bit linear table has nonconstant root).
## Actual arithmetic and exact equations

For each of D paired digit positions (t_i,3−t_i) in radix B≥8, t_i=1+s_i on b_i=0 (inner), t_i=3s_i on b_i=1 (outer). Squared norm of the block is5 or9, total5D+4|b|. Given comparable b≤b' and W=b XOR b'≠0, any sign s yields the proper integer AP up to reversing order:
 (b',s),(b,s),(b,s XOR W),(b',s XOR W).
Indeed changed positions traverse t=0,1,2,3 or reverse while all others fixed; radix map injective. Original norm pattern ABBA. At least one of the two auxiliary pair cuts must be nonzero.

Write F_b(s)=c_b+A_b·s+Q_b(s) where Q_b homogeneous squarefree quadratic, B_b its alternating polar matrix over F₂. Offsets c_b cancel on pair cuts, so omit without loss; baseline F0 constant implies B0=0 and A0=0 by uniqueness of Boolean ANF. The derivative cut is exactly
 d_b(W,s) = A_b·W+Q_b(W)+(B_bW)·s.
Write U=B_bW,V=B_b'W, a=A_bW+Q_b(W), c=A_b'W+Q_b'(W). For all sign s the cuts have no common zero **iff**:
 (U=0 AND a=1) OR (V=0 AND c=1) OR (U≠0 AND V≠0 AND U=V AND a XOR c=1).
Proof: a constant1 cut suffices. A constant0 cut requires other constant1, since nonconstant affine functions have a zero. Both nonconstant unequal vectors are linearly independent over F₂, hence both equations cut=0 have simultaneous solution. Equal nonzero vectors avoid simultaneous zero exactly when opposite constants. This is exact, not a relaxation.

Additional necessary equations at every nonzero b follow by taking lower mask0, upper mask b and W=b. Root cut is identically zero, so upper cut must be1 for all signs: B_b b=0 and A_b b+Q_b(b)=1. These root anti-periodic equations are included to strengthen the proof search, but are implied by the actual paired condition and root constant assumption. They are not an extra restriction.

## Exact Boolean circuit and CNF

D=5, 32 masks, 211=3^5−2^5 proper comparable pairs. Variables B[b][i,j] for each mask and i<j (10), and A[b][i] (5). Alternating polar matrix has offdiagonal B entries symmetrical and diagonal zero. Boolean circuit uses only OR and XOR gates (AND via De Morgan), a single pinned false variable. For each b,W compute exact polar vector, null indicator, quadratic value and constant as finite XOR expressions on coefficients. For each edge add exactly the three-case disjunction above; baseline coefficient zeros and implied root anti-periodic equations. See netlist.json (gate DAG and variable mappings).

Tseitin clauses are exact logical equivalences, not one-way implications: for y=OR(x_i), clauses (not y OR all x_i) and (y OR not x_i) for each i; for y=a XOR b, four standard truth-table clauses. Each gate output defined once, depends only on prior variables. Thus the base coefficient assignment satisfies arithmetic conditions iff it extends to circuit output clauses and gate definitions. CNF has 6,041 variable IDs, 23,584 clauses,5,560 gates.

Independent verify-encoding.py does not run the encoder or a solver. It checks coefficient IDs, gate topological order and exact full set of Tseitin clauses. It interprets each XOR as exact affine expression over coefficient variables and OR/negation structurally, and regenerates expected polar vectors/quad values/constant and EVERY root/edge condition directly from the mathematical definitions. It then compares the multiset of remaining semantic clauses after removing matched gate definitions. This independently binds the DRUP input to all 211 actual comparable constraints and 31 implied root masks. No assumptions from proposed witnesses or earlier tables.

## Certified empty clause

Exact original CNF and compressed DRUP proof archive included, with raw/archive hashes in receipt.json; netlist hash also pinned. Glucose3 generated proof with 48,230 conflicts; solver status alone is not the evidence. Standalone Rust checker independently verified each of 48,230 RUP additions using unit propagation with negated candidate clause, ignored 38,925 deletions, and verified final empty clause at trace line87,155. Ignore-deletion checking is sound by induction: keeping all original/previously derived clauses retains logically equivalent stronger representation, since each accepted addition is a consequence of this representation and hence of original CNF; any accepted RUP/empty clause is a logical consequence of the original. No RAT-only step accepted. This certifies theorem with exact input.

Reproduction: Python3 + rustc, run replay.py. It checks pinned CNF/netlist/archive hashes, independently verifies encoding, decompresses proof into temporary directory, compiles standalone RUP checker, checks every addition and empty clause, then rejects synthetic unjustified unit proof. No SAT solver needed for replay. AI-assisted formulation, certificate discovery and checker. No public or canonical changes at this stage.
