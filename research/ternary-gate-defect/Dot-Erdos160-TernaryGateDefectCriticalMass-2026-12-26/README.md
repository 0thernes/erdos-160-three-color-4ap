# Ternary binary-gate-plus-defect architecture: critical mass and affine quarter-coset criterion

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10,05C15,11B25,15A63,06E30.

## Scope and theorems

On Boolean sign cube V=F2^D, for each mask b choose an arbitrary defect subset E_b⊂V and affine Boolean gate g_b(s)=a_b·s+c_b. Output label2 when s∈E_b, else g_b(s)∈{0,1}. Arbitrary mask dependence, arbitrary (possibly nonaffine) E, no density independence assumed. This covers actual weight3 mod3 model after relabeling, but not all arbitrary ternary functions (the two nondefect color classes here must respect an affine binary gate). Then:
1. Any proper comparable edge b subset t, W=b xor t, on which both binary gate cuts are zero (a_b·W=a_t·W=0), requires |E_b|+|E_t|>=|V|/2 for the ternary repair to succeed. In particular at least one defect density >=1/4. If all rows have defect density strictly less than1/4, then the binary gates themselves already give valid paired repair. Weak boundary 1/4 does NOT imply binary reduction, and no universal lower bound on density at every mask is claimed.
2. For a defect coset of an affine codimension-two subspace, cut behavior has exact affine description below. If both endpoints on gate-even edge have quarter-coset defects, success precisely when their two cut supports are complementary affine hyperplanes (each nonstable). Uniform affine codimension>=3 small defects cannot enable new repairs beyond binary gate.
3. If constant root is normalized to E_0=empty, g_0 constant, and D>=5, any valid ternary gate+defect table needs at least ceil(D/5) distinct heavy nonroot masks b with |b|<=5 and |E_b|>=|V|/4. This follows from direct binary root-constant D5 finite cert [1] and rooted five-coordinate restriction counting. A structural necessary condition, not arbitrary ternary dimension ceiling, rate or global Erdos #160/C4c.

Paired arithmetic criterion: actual digits (t_i,3−t_i), inner t_i=1+s_i, outer t_i=3s_i, radix>=8, norm 5D+4|b|. Every proper comparable mask pair gives proper integer AP (t,s),(b,s),(b,s xor W),(t,s xor W) with distinct inner/outer norms. Need at least one same-norm pair of auxiliary labels to differ for every s. These statements concern that exact family only.

## Exact cut supports and critical mass

Write one row as F(s)=2 on E and a·s+c elsewhere. Direction w nonzero. At a·w=0, binary labels identical for both points outside E; both points inside also equal label2; exactly one inside makes different labels. Thus cut support C(w)=E△(E+w) (symmetric difference), size2|E|−2|E∩(E+w)|≤2|E|. At a·w=1, both outside binary labels differ, one inside differs from other binary label, and equality only when both inside; equality set E∩(E+w), cut complement. Offset c cancels in equalities.

For edge with both gates even, paired validity requires C_b(w)∪C_t(w)=V, hence |V|≤|C_b|+|C_t|≤2(|E_b|+|E_t|). Divide precisely to get weak ≥|V|/2 and one weak ≥|V|/4. If both defects strictly below quarter, impossible. Therefore globally all defects strict subquarter imply every edge already has a gate-odd endpoint, which is exactly binary gate paired criterion. No approximation, using only set counting. If both exactly quarter, validity forces |C_b|=|C_t|=half and disjoint, plus each defect disjoint from its translate. These are necessary and sufficient for gate-even repair even arbitrary quarter-size defects (cut supports partition cube). In particular sparse shared exceptions alone cannot evade the binary ceiling.

## Affine quarter-coset case

Let E=x+K where K codimension2 linear, so |E|=|V|/4. Translation w in K leaves coset unchanged; outside K gives disjoint parallel coset E+w. If w outside, union E∪(E+w)=x+(K+span(w)), affine codimension1. Thus:
- gate even and w∈K: never cut;
- gate even and w∉K: cut support exactly that affine hyperplane (half);
- gate odd and w∈K: equality exactly E (quarter);
- gate odd and w∉K: always cut.
In both-even edge with two codim2 defects, both must be nonstable and their resulting affine hyperplanes must complement one another (since each half); equivalently same nonzero normal linear functional and opposite constants in F2. Distinct normals yield nonempty intersection and incomplete union. This exact four-case criterion agrees with affine Boolean weight3 mod3 representation on rank3: let u_i Boolean affine forms, gate (u_0 xor u_1 xor u_2), defect E={u_0=u_1=u_2}. Weight%3 labels relabel 0→2,1→1,2→0: on equal bits weight0 or3 gives defect; otherwise weight1/2 gives parity1/0. For rank3 E codim2, gate not constant there (both halves represented). Degenerate rank can produce different-sized cosets, but general set identities still hold. At codim≥3 all E sizes strict subquarter, so any valid construction uniformly using such sparse defects already binary-repairable. This constrains only stated gate+defect architecture, not all possible three-label refinements.

## Heavy-mask count for constant root

Take any five coordinates U⊂[D]. Restrict binary gates to masks/signs on U, extras mask/sign0, constant root. Direct binary D5 obstruction [1] gives proper comparable b⊂t⊂U with both gate cuts zero; because affine gates' cuts independent of sign, this is also a gate miss in full D-dimensional table. Original ternary table valid on every full sign, so full-dimensional mass theorem above applies; at least one endpoint has |E|>=|V|/4. Since E_0=empty, that heavy mask is nonroot and its support size≤5. It need not be both endpoints, nor have quarter density when restricted to sign subcube (we use full mass exactly). Select one heavy mask for each U. A fixed nonempty heavy mask b of size k≤5 can be selected from at most C(D−k,5−k)≤C(D−1,4) choices of U, as U must contain b. Thus number distinct heavy masks ≥ceil(C(D,5)/C(D−1,4))=ceil(D/5). This is a covering-count argument, valid D>=5; no global counting of h(N) or standalone ternary theorem.

## Exact controls and scope

`verify.py` exhausts 29072 arbitrary defect-set/gate/direction identities through D3, 6924 affine codim2 coset/direction cases incl5580 exact hyperplane unions through D4, 4056 multiplicity checks D5..12. Rechecks prior weight3six source hashes and directly relabels its actual table as gate+defect. In that explicit nonconstant-root D6 model there are60 defect sets of size16 (quarter),4 of size32 (half);30 binary-gate-missed edges among665, minimum sum defect sizes over gate misses exactly32=half cube, full cut-support coverage checked. These differ from the universal always-cut shadow selection because this particular parity gate need not honor all always-cut directions; no conflation. Exact arithmetic and structural proof; AI-assisted research, no Lean or peer-reviewed claim, no canonical/public changes.

[1] Root-constant arbitrary Boolean D5 exact finite RUP source SHA66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912, independent PASS6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e.
[2] WeightThreeTernarySix explicit source SHA75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899.
