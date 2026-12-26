# Reduced odd-dependency diagram and quantitative equality mass on the even always-cut span

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05C15,05D10,05C25,11B25,15A63.

This strengthens the earlier quantitative shadow lemma [1] by eliminating duplicate initial/final edge occurrences in the reversal diagram. For an arbitrary function F:F2^D→≤3 labels let e(w)=Pr_s[F(s)=F(s+w)]. No assumption of sign-linear forms or roots.

## Reduced diagram theorem

For any odd-length list w_1,...,w_k of nonzero directions, xor sum0, repetitions allowed (k≥3),

 (k−1) * sum_i e(w_i) >= 1.

For k=3 this is exact K4 lower sum≥1/2. It improves the previous k multiplier, which remains valid. No claim of optimality for longer dependencies.

Proof. Label all k occurrences even if vectors repeat. Original path from x and reversed-order path are closed and reverse each other's directed edges. Standard adjacent-swap reversal uses each pair of labelled occurrences once. Build initial path plus two new directed edges for every swap; before deletion there are exactly k occurrences per label (initial one plus one at each of k−1 swaps involving that label). Old paths already in diagram. When swapping any adjacent two OTHER labels, the current directed edge for a fixed occurrence does not change: either both other labels precede or both follow it, and prefix XOR unchanged. Therefore the occurrence's final directed edge is the one appended when that label swapped for the last time (at least one swap since k>=3). If p_i is XOR of vectors preceding label i initially, then in reversed closed order its prefix XOR is XOR of initially following vectors =p_i xor w_i because entire sum0. Hence final directed edge (x+p_i+w_i,x+p_i) is reverse of the initial edge (x+p_i,x+p_i+w_i). The event of equal endpoint labels is identical. Discard the final appended occurrence for each label from union-bound diagram (even if some other physical duplicates also present); initial occurrence retained. Exactly k−1 retained occurrence entries per label. If all retained occurrences proper, discarded copies proper too, hence all original/reversal walks and each commuting square proper. Assign ±1 integer edge increments congruent colors mod3. Square circulation0 since even in [−4,4] and ≡0 mod3; adjacent swaps preserve sum. Original order and reversed closed walk have opposite sums, contradiction because k odd ⇒ sum of k many ±1 cannot vanish. Thus for every starting x some retained occurrence equality. Uniform x gives probability e(w_i) for each retained occurrence of label i (fixed XOR offset), even with repeated vectors. Union bound proves claimed inequality.

## Stronger strict robust shadow

For D>=2, K largest odd integer <=D+1. Directions with e(w)<1/[K(K−1)] admit a common binary linear functional g(w)=1. If inconsistent, choose minimal-support odd dependency from these directions, whose length k odd ≤D+1 (any proper linear relation either odd contradicts minimality or even leaves smaller odd complement). Then k≤K and sum densities <k/[K(K−1)]<=1/(k−1), contradict reduced diagram. Strict threshold; equality not covered. For D=1 every nonzero direction set already admits linear g, denominator exception handled separately. Rooted paired interaction mass theorem [1] still valid and unchanged because its local D5 equality sets have even nonzero cardinality, independent of threshold; its ambient robust-pair density statement strengthens to this threshold. Not an arbitrary ternary dimension ceiling.

## Even always-cut span inequality

Let S={w nonzero:e(w)=0} and g the always-cut linear shadow on span(S). Pick a basis of span from S, with rank r. For any nonzero w in span with g(w)=0, its basis representation has even positive length k (2<=k<=r, because g=1 on basis). More generally any even-length representation of w by always-cut directions suffices. Append w to those k directions to get odd relation of k+1 entries; all other entries have e=0. Reduced diagram gives k*e(w)>=1, so e(w)>=1/k. Thus e(w)>=1/r (or stronger reciprocal largest even<=r), and using shortest even representation potentially improves. If span fills V, all nonzero shadow-even directions have equality density>=1/D (or reciprocal largest even<=D). If both paired endpoints have full-span always-cut sets and both shadows miss W, each equality density at least this; actual conditional edge requires disjoint equality sets. For w xor of two always-cut directions, recovers e(w)>=1/2. This only applies within always-cut span; if span deficient, shadow-even directions outside may have no such bound. No arbitrary ternary paired dimension/rate or global Erdos #160/C4c conclusion.

## Evidence

`python verify.py` checks all source manifest members, exhaustive46008 ternary triangle/function equality masses, 448 sampled repeated-dependency diagrams across dimensions2..8 with explicit first/final reversed occurrence matches and32512 start tests, 240 improved-threshold sparse defect shadows incl94 genuine nonzero-density low directions, 4968 exact even-span mass checks across all ternary D≤3 functions via shortest direction-span representation. Mathematical proof general; finite checks controls. AI-assisted formulation and exact computation; no Lean, canonical/public edits or peer review. Prior [1] immutably preserved.

[1] TernaryQuantitativeShadowInteraction SHA62586b8aaf69d6fd2def9fad3dde2508819c9443f7b607dce395005c38ff4059; qualitative shadow SHAa24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979.
