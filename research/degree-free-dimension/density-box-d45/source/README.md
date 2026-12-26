# Arbitrary binary paired auxiliaries: a universal finite dimension wall via a monochromatic product box

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 11B25, 68T20.

## Theorem

Let F_b(s) be a completely arbitrary bit at every mask and sign pair (b,s) in {0,1}^D x {0,1}^D. For every comparable strict mask inclusion b subset t, W=b XOR t, and every s, require

 F_b(s) != F_b(s XOR W) OR F_t(s) != F_t(s XOR W).

No such F exists for D>=45. In particular dimension <=44 is necessary, independently of any degree in signs or masks, finite-state or block-factor assumptions, common polar, gauge, etc. This strengthens the earlier D63 sign-quadratic wall within the same paired subfamily. It does NOT determine optimum arbitrary binary dimension, give an impossibility at D6 or similar, constrain arbitrary multibit maps at this dimension, or bound global Erdos #160 or C4c. The upper bound is analytical using independently replayable finite root-constant D5 certificate [1]; no Lean or peer review claimed.

This paired criterion is exactly the repair of every proper 4AP obtained by encoding each pair in digits (t_i,3-t_i), inner t_i=1+s_i when b_i=0 and outer t_i=3s_i when b_i=1, in radix B>=8. The two norms are 5D+4|b| and 5D+4|t|, and actual AP words (t,s),(b,s),(b,s XOR W),(t,s XOR W) have unequal nonzero common difference and distinct inner/outer norms. Thus at least one same-norm pair must receive distinct extra bits.

## Elementary density-box lemma

Suppose S subset X x Y with finite |X|=q>=2, |Y|=M>=1 and density >=delta. For each y let n_y=|{x:(x,y) in S}|. Sum n_y >=qM delta. Let k=floor(q delta), h=q delta−k. For every integer n>=0,

 binom(n,2) >= binom(k,2)+k(n−k),

because difference (n−k)(n−k−1)/2 is nonnegative for integer n−k. Thus sum_y binom(n_y,2) >= M[binom(k,2)+kh]. The left counts common suffixes over every unordered distinct prefix pair. By averaging, there exist distinct a0,a1 in X whose common suffix set S' has density at least

 delta'=(binom(k,2)+kh)/binom(q,2).

Every y in S' satisfies {a0,a1} x {y} subset S. Repeating on successive independent coordinate blocks yields an actual product set of two choices per chosen block, not necessarily Hales-Jewett wildcard patterns; the arbitrary distinct bit strings are sufficient because their XOR gives the required nonempty direction. Density losses exact and no probabilistic independence assumed in S. Integer convex inequality also valid at k=0 or k=q.

## Explicit five-block monochromatic box

At D=45 restrict attention to F_0, and choose a color class of density >=1/2 by pigeonhole. Partition sign coordinates into blocks of lengths 4,4,6,10,21. Apply lemma to first four blocks, treating remaining blocks jointly as suffix. The exact lower density data are:

| m | q | k | h | delta' |
|---:|---:|---:|---:|---:|
|4|16|8|0|7/30|
|4|16|3|11/15|13/300|
|6|64|2|58/75|191/151200|
|10|1024|1|1387/4725|1387/2474841600|

The last suffix has 2^21 possibilities. Its size is at least 5681152/4833675>1, hence at least two. Choose two distinct bit strings in this final common suffix as well. Therefore the original color class contains a product of five two-point sets, i.e. all 32 combinations.

For each block i let a_i^0,a_i^1 be its two distinct selected sign strings, W_i their nonzero XOR, extended by zero outside block i. They have disjoint nonempty support. Let x^0 concatenate all a_i^0, and phi(c)=XOR_i c_i W_i for c in {0,1}^5. Then phi injective, and F_0(x^0 XOR phi(z)) is constant for every z; there is no assumption the root row is constant elsewhere.

## Restriction to the certified impossible root-constant D5 paired family

Define H_c(z)=F_{phi(c)}(x^0 XOR phi(z)). If c strict subset c', then phi(c) strict subset phi(c') because W_i nonempty disjoint. Original differing mask direction is phi(c XOR c') and sign difference equals this same vector. The common affine sign offset cancels in differences, preserving the actual original paired AP orientation for every z (on changed digits signs may be either bit, both orientations allowed). Hence validity of original F gives validity of H for every abstract comparable pair. Weighted norms of the original grouped masks need not match abstract norms numerically, but the two paired equality relations are exactly preserved and the outer/inner weights differ strictly. The abstract H has constant root by the product box. This contradicts [1] for arbitrary root-constant D5. No sign-degree premise appears in this restriction.

For D>45 freeze all extra mask coordinates and sign coordinates to zero. The restriction preserves comparability, nonzero differences, original pair inequalities, and arbitrariness of sign functions. Thus D>=45 impossible. The theorem holds at every radix for the paired family; no asymptotic norm-box or global coloring claim. The argument is a quantitative reusable product-box reduction: any certified arbitrary root-constant capacity r implies an unconditional binary dimension obstruction once an (r+1)-fold product box is forced in one root color class. It is intentionally an explicit sufficient threshold, not an optimum among all box methods.

## Evidence

verify.py checks exact density arithmetic, the convex integer inequality controls, synthetic constructive box selection in small examples, physical 5-group AP pullbacks with arbitrary affine sign offsets, and every hash in the upstream finite certificate manifest if present. AI-assisted research, theorem formulation, algorithmic verification; no canonical changes or publication.

[1] Exact root-constant arbitrary Boolean D5 impossibility, Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed SHA256SUMS 66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912. 1024 direct truth-table vars,13567 exact clauses, 27209 independently RUP-checked additions incl empty at line50572; no auxiliary gates/degree constraints. Explicit D4 independent witness.

[2] Previous affine-event D63 sign-quadratic theorem SHA295ee46860722e0aa200ea4db59a06b175ff25e09e5868e292ef7e5ed28df2b6, preserved as specialized structural result, but not needed in this new proof.
