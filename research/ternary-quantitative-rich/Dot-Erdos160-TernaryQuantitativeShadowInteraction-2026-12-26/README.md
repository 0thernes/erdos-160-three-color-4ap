# Quantitative odd-dependency diagram, robust ternary shadow, and unavoidable joint-conditional equality mass

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05C15,05D10,05C25,11B25,15A63.

## Exact theorems (unrestricted ternary sign rows)

For any function f:V=F2^D→a set of at most three colors, write e_f(w)=|{s:f(s)=f(s+w)}|/2^D, its equality density at direction w.

1. For any odd-length list w_1,...,w_k of nonzero directions with xor sum0, allowing repetitions,

    k * sum_{i=1}^k e_f(w_i) >= 1.

2. Put K=largest odd integer <=D+1 (D>=1). Then all directions w≠0 with e_f(w)<1/K² lie in a set admitting a Boolean linear functional g with g(w)=1 on that set. One may use the weaker threshold <1/(D+1)². Strict inequality matters; no claim for equality at threshold. This is an approximate version of the universal ternary always-cut linear shadow [1], and uses no assumption on f beyond ≤3 colors. For D=1, there is no odd dependency of nonzero vectors at all.

3. For arbitrary three-label mask-dependent paired AP repair F_b(s) with constant root F_0 and D>=5, let e_b(w)=e_Fb(w). There is unavoidable positive aggregate joint-conditional equality density:

 sum_{b proper subset t, 2<=|t|<=5} C(D−|t|,5−|t|) * min(e_b(t xor b),e_t(t xor b)) >= C(D,5)/16.

Consequently unweighted sum on the same edge family is at least D(D−1)/320. Additionally, choosing robust shadows g_b as in theorem2, root g_0=0, gives at least ceil(D(D−1)/20) distinct shadow-missed edges with upper mask size≤5 and BOTH equality densities ≥1/K². The weighted proof below is stronger aggregate mass via local subcubes, independent of ambient sign cube size. No universal upper dimension for three-label repairs, no assumptions of additive or affine signs, no global Erdos #160/C4c density bound. These are interaction inequalities on paired family.

Paired criterion: proper comparable b subset t, W=b xor t nonempty, F_b(s) differs F_b(s xor W) OR F_t(s) differs F_t(s xor W) for every s. It exactly repairs standard paired-digit proper integer AP (outer t,s),(inner b,s),(inner b,s xor W),(outer t,s xor W): digits (v_i,3−v_i), v_i=1+s_i inner or3s_i outer, radix>=8, norms5D+4|mask|. Equality sets of the two cuts are disjoint by criterion. Root constant forces every upper cut for edge0→t always differs, so those edges have min density zero and cannot be joint conditional. This is not all APs in arbitrary full radix box or interval coloring.

## Odd-dependency diagram and quantitative circulation

Inject colors into Z/3. On an oriented edge x→x+w whose endpoint colors are distinct, assign unique integer increment +1 or −1 congruent color difference. Reverse edge negates increment. Whenever a commuting square with directions u,v has all four edges proper, circulation is sum of four ±1, in {−4,−2,0,2,4}, congruent0 mod3 by telescoping, so exactly0. Thus the two walks swapping consecutive u,v have identical integer increment sums whenever their old and new paths are proper. Identical/repeated directions give two identical walks and do not cause any issue.

Fix an odd dependency list w_1,...,w_k (label occurrences by index even if directions repeat). Start path from arbitrary x moving in original order 1,...,k, closed because xor sum0. Reverse order by a deterministic adjacent-swap procedure: move last occurrence to first (k−1 swaps), next last to second (k−2), etc. Each unordered pair of LABELLED occurrences is swapped once, each occurrence involved exactly k−1 times. For the initial walk include all k directed edge occurrences in a diagram. At each adjacent swap include the two new directed edge occurrences along the replacement order (one for each swapped occurrence); old directed edges are already included in previous walk diagram, all other path edges unchanged. Thus diagram contains exactly k + 2*C(k,2)=k² listed occurrences, with **k per labelled generator occurrence** (one initial plus one addition each of its k−1 swaps). Actual physical edges may duplicate and count multiple; this is allowed and bounds the union. Every intermediate path is included.

If for a given starting x all diagram occurrences had different endpoint colors, square argument at every swap would give equality of original and reversed ordered path increments. But reversed list starting from same x traverses the original closed walk backwards (F2 exponent2, each step is own inverse). Thus reversed circulation is negative original, both equal implies original zero, impossible as sum of odd k many ±1. Therefore for every x at least one diagram edge occurrence monochromatic. Let x uniform; every diagram occurrence in direction w_i starts at x plus a fixed offset depending only on previous generator list, so monochromatic probability exactly e_f(w_i), even when directions or offsets repeat. Union bound yields

 1 <= Pr(at least one monochromatic occurrence) bounded above by sum of occurrence probabilities = k * sum_i e_f(w_i).

This proves theorem1. No regularity, graph expansion, random independence or empirical inference. The occurrence accounting is exactly k per labelled generator; not a claim k distinct physical edges per direction. Compared to merely knowing some monochromatic edge per coset of span, this is a polynomial-in-circuit-length bound even for large k.

## Robust binary shadow

Let S be any directions with e_f(w)<1/K². Want solve g(w)=1 for all w∈S. If inconsistent, there exists binary linear dependency among vectors in S with ODD number of coefficients1 (otherwise parity of coefficient sum well-defined on span, defines linear functional, extends by basis). Choose an odd dependency with minimal nonzero support. Any proper dependent subset either is odd (contradict minimal) or even, whose xor removal leaves smaller odd dependency (contradict minimal). Thus every proper subset independent and total length k<=rank(S)+1<=D+1. As k odd, k<=K. Theorem1 yields sum of equality densities on this dependency >=1/k. But e_f(w_i)<1/K² for each, hence sum <k/K²<=1/k, a contradiction. So a linear shadow exists. No root assumption. For rootconstant paired family, choose g_0=0 since e_0(w)=1 for all w. For any edge missed by both linear shadows, neither w in low-density set, so each e>=1/K². Since original paired validity ensures disjoint equality sets and their sum≤1, each also <=1−1/K². These are genuinely conditional orientations, not merely zero-vs-positive statements. Restrict binary shadows to masks/signs in any five-coordinate U, root constant. Prior binary D5 obstruction [2] forces some missed edge b<t⊂U, b nonzero (root→t would have upper e=0 and shadow hit). Each such edge arises for at most C(D−|t|,5−|t|)≤C(D−2,3) choices U. Counting produces at least ceil(C(D,5)/C(D−2,3))=ceil(D(D−1)/20) distinct robust misses, as claimed. This uses binary rootconstant D5 exact certificate rather than unsupported conjecture.

## Stronger aggregate mass by local sign slices

Fix any 5-coordinate set U. For each fixed outside sign offset y (arbitrary bits on complement U), restrict masks b⊂U (outside mask0) and signs s_U+y, all s_U in F2^U. Original full paired repair persists since W lies inside U, outside signs unchanged; root constant in each slice. Exact always-cut shadow theorem [1] (or robust result above with D=5) gives binary row shadows on this 5D slice. Root-constant binary D5 impossibility [2] forces at least one proper comparable edge b<t⊂U missed by both local shadows. Thus both local cut equality sets nonempty (and disjoint, by original OR), with local equality densities e_b^y(W),e_t^y(W)>0. For b=0 the other always cuts, so missed edge has b≠0 and |t|≥2. Pair translation w is fixed-point-free involution on 32 local signs and equality invariant under it, so a nonempty equality set has ≥2 elements. Therefore min(e_b^y,e_t^y)≥2/32=1/16 on some edge, for EVERY offset y. We do not assume same missed edge across offsets.

Define E(U) the proper comparable edges b<t⊂U with b nonzero. For each y sum_{E(U)} min(e_b^y,e_t^y)≥1/16. Since W wholly inside U, full density e_b(W)=average over outside y of e_b^y(W), similarly t. The minimum is concave on real pairs: min(avg x,avg z)≥avg min(x,z), because both averaged coordinates ≥avg minimum. Hence for fixed U,

 sum_{E(U)} min(e_b(W),e_t(W)) >= avg_y sum_{E(U)} min(e_b^y(W),e_t^y(W)) >= 1/16.

Now sum over all C(D,5) choices U. A fixed edge of upper support size k=|t| (2..5) appears exactly C(D−k,5−k) times, because t⊂U already implies b⊂U. This counts multiplicities exactly and gives weighted inequality in theorem3 (including b=0 edges changes nothing, their min0). Nonnegative terms and each multiplicity at most C(D−2,3) (every U containing t must contain a fixed pair in t) yield unweighted lower:

 sum min(e_b,e_t) >= C(D,5)/(16*C(D−2,3)) = D(D−1)/320.

This is a linear-in-number-of-pairs lower aggregate of genuinely overlapping conditional behavior. It does not assert a single conditional fraction independent of all D, no maximum dimension or global construction, and is consistent with explicit rootconstant ternary D5 witness. The strict robust pointwise threshold and this offset-averaged aggregate are complementary.

## Exact evidence

`verify.py` checks exact prior source manifest members, all 6642 ternary color functions on D2,D3 and all their odd triples (46008), all 168 minimal five-circuits in D4 across128 sample functions (21504), 448 repeated-generator odd dependencies and altogether744316 actual diagram starting-point checks; diagram construction verifies exact k² occurrences and k per label, reversal. Also 240 sparse near-binary D6..10 color controls with strict robust threshold (102 nonzero equality low directions found), 1000 exact concavity-min averaging tests, and 3988 exact multiplicity controls D5..12. Prior actual D5 rootconstant nonlinear half-gate model has sum-min mass6 (vs required>=1/16); eight sign-translated slices give same exact average mass and shadow witness; no generality inferred from these examples. Exact replay with Python standard library, no solver/Lean required. AI-assisted theorem formulation and computation; no priority/peer review or canonical/public changes.

[1] TernaryAlwaysCutCayleyShadow SHAa24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979 (exact qualitative always-cut result).
[2] Exact arbitrary root-constant binary D5 contradiction manifest66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912, independent replay PASS6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e.
[3] NonlinearTernaryHalfGate explicit D5 root-constant model SHA2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158.
