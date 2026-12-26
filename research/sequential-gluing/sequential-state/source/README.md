# Sequential-state and group-product barriers for paired-digit norm refinement

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 20D15, 68Q45, 11B25.

## Abstract

We characterize the exact forbidden trajectory in any sequential auxiliary on the paired-digit ABBA subfamily. Stationary finite-state machines have polynomial width horizons; even position-dependent bounded width cannot work for indefinitely long words, via a finite reachable-set safety argument. For arbitrary position-dependent group-product scores and reversible finite-state transitions, direct interval-prefix collision gives polynomial bounds without Hales–Jewett. Stationary nilpotent transition groups admit an explicit Thue–Morse collision. These are memory/architecture restrictions, not exponential lower bounds for arbitrary direct auxiliary maps or global #160/4c. Small exact controls distinguish hidden state width from output bit count.

## 1. Arithmetic and state interface

Each of D paired digit positions (t_i,3−t_i), t_i∈{0,1,2,3}, has norm 5 for inner t=1,2 and 9 for outer t=0,3. Any word quadruple made by choosing at every coordinate either a common symbol t (inactive), or 0,1,2,3 (active forward), or 3,2,1,0 (active reverse), with at least one active coordinate, is a nonconstant coordinatewise 4AP. Radix B≥8 encodes 2D digits injectively, so it is a proper integer AP, possibly reversed. Every active position contributes outer norm9 and inner norm5; inactive contributes the same to all four. Thus total norms form ABBA (strict outer>inner). In the comparable-mask formulation of [1], inactive positions fixed, active positions are exactly W of b≤b' and signs freely choose forward/reverse.

A deterministic machine has q hidden states, fixed initial x0, and transformations δ_{i,t} for position i and symbol t. Auxiliary label is state itself or any readout of final state (possibly position-dependent). If the two outer final states coincide and the two inner final states coincide, the auxiliary fails on this AP regardless of readout; call this an **active target**. Once state equality in each pair holds, padding by any common inactive symbols preserves it, including arbitrary later position-dependent transitions. Thus if a D-length machine is valid, no prefix length≤D can have reached an active target. This argument bounds **hidden state width**, not just output alphabet when there is extra internal memory.

## 2. Stationary finite machines: shortest forbidden word

Assume the transformations δ_t do not depend on position. Track four states and a flag indicating whether an active coordinate occurred. From initial (x0,x0,x0,x0,flag0), at an inactive t apply δ_t to all and leave flag; at active forward apply δ0,δ1,δ2,δ3 separately and set flag1, reverse use opposite order. Only q possible inactive flag0 states (all four equal). Active non-target tuples admit the quotient by simultaneous reversal (a,b,c,d)↔(d,c,b,a), because transitions include both active orientations and inactive transitions commute with reversal. The fixed points of this involution are exactly target-shaped tuples (a,b,b,a), q². The non-target orbits number M=(q⁴−q²)/2. Any quotient path can be realized in the original tuple system: for any chosen representative, use the displayed transition or its reversal-conjugate (an allowed choice), yielding a representative of the next orbit. Thus quotient reachability is exact.

Hales–Jewett [3] on alphabet4 and q labels applied to the map word→final state at a sufficiently large length guarantees a monochromatic combinatorial line: fixed symbols except nonempty wildcard positions all traversing 0,1,2,3. By Section1 this is a genuine proper paired AP with ABBA norm, all states equal and thus active target. Hence the finite stationary transition graph has a path to a target. A shortest such path has no repeated non-target or inactive orbit before the endpoint, since any repeated orbit allows removing its intervening segment in the exact quotient. At most q+M such vertices (including initial), hence at most q+M edges to first target. Common padding yields a bad AP at every greater length. Any stationary q-state valid machine therefore satisfies D<q+(q⁴−q²)/2. For q=1 the target occurs at one symbol, as the bound states. This is logarithmic-in-D lower on state bits, not an exponential palette lower.

## 3. Position-dependent finite width: finite safety sequence

Even nonstationary layer transitions of width q can be encoded by the same quotient (state IDs all chosen in [q] at every layer; dummy unreachable states pad smaller widths). After a prefix retain the set I of reachable inactive common states, and set S of reachable active non-target reversal orbits. If any active target is ever reached, no continuation can repair that prefix witness because of common padding. For a safe prefix, next (I,S) or failure is determined exactly by its current pair of reachable sets and its four chosen transformations. Inactive from I preserves inactive; active from I creates active; every transition from S stays active; target checks are made on each generated tuple. The quotient is exact as above. There are at most 2^q·2^M possible pairs of sets.

If a safe sequence has repeated reachable-set pair at two boundary layers, repeat the entire intervening segment of four-transformation choices forever. Because the update is deterministic on the exact set-pair state, every repeated segment would remain safe. This constructs an infinite transformation schedule of width q, whose sufficiently long finite prefix colors alphabet4 words by q hidden states. Hales–Jewett again forces a target, contradiction. Thus all D+1 boundary set-pairs of a valid finite machine are distinct:
 D+1 ≤ 2^{q+(q⁴−q²)/2}.
This bound concerns width even for arbitrary layer dependence; it is deliberately weak but explicit and does not require a numerical Hales–Jewett upper bound. An arbitrary direct function may need extremely large hidden state space and is not ruled out by it.

## 4. Stronger interval collision for arbitrary reversible layers

Assume all δ_{i,t} are permutations of [q]. Write P_t(j)=δ_{j,t}∘...∘δ_{1,t} as prefix permutation (P_t(0)=identity). Let x_j=P_0(j)(x0). At boundary j define signature
 U_j=(P_3(j)^{-1}(x_j), P_1(j)^{-1}(x_j), P_2(j)^{-1}(x_j)) ∈ [q]^3.
If U_a=U_b for 0≤a<b≤D, use a common t0 prefix through a, activate all-forward on the contiguous interval (a,b], and use common t0 suffix thereafter. Track t at boundary b is
 P_t(b) P_t(a)^{-1}(x_a),
where juxtaposition means composition rightmost first. For t=0 this equals x_b. For t=3,1,2 signature equality gives P_t(a)^{-1}(x_a)=P_t(b)^{-1}(x_b), so their values also equal x_b. The active interval is nonempty; suffix preserves equality. Therefore all D+1 signatures distinct for any valid schedule, D+1≤q³. This proof does not assume the permutations generate a small group, use stationarity, or need Hales–Jewett. It is still a hidden-width bound; no lower on arbitrary direct palette follows.

## 5. Position-dependent group-product score

Suppose the output score is a word product in a group G, F(t)=g_{1,t1}...g_{D,tD}, arbitrary elements depending on position and symbol. Prefix products P_t(j)=g_{1,t}...g_{j,t}. For a<b,
 P_t(a)^{-1}P_t(b)=P_u(a)^{-1}P_u(b)
iff P_t(b)P_u(b)^{-1}=P_t(a)P_u(a)^{-1}; this is exact group cancellation, no commutativity. If boundary signatures
 V_j=(P_0(j)P_3(j)^{-1}, P_1(j)P_2(j)^{-1})
coincide, use common t0 outside nonempty interval (a,b] and active all-forward there. Products on outer pair intervals equal, also inner pair equal; identical outside factors preserve those equalities. Hence all D+1 signatures distinct. For finite group |G|=q, D+1≤q² (state itself need not be counted separately). If the full global realized score image has at most K group elements, independent of full mask, then also D+1≤K³ even with huge ambient group. Indeed set L_t(j)=score of word first j symbols t, rest t0; common suffix cancels in ratios, so P_t(j)P_u(j)^{-1}=L_t(j)L_u(j)^{-1}. L_0(j) is fixed, giving at most K possibilities for first ratio; second at most K². This image bound requires actual global score values (an injective common recoding is fine), not separate labels per mask or lossy postcompression. The finite group bound only needs equality of scores to imply label equality on each fixed mask, so remains a necessary state bound under further readout.

## 6. Stationary nilpotent groups: explicit complementary-word collision

If g_t independent of position and G has nilpotence class c≥1, for generators a,b define complementary words X_1=ab, Y_1=ba and X_{r+1}=X_rY_r, Y_{r+1}=Y_rX_r. They have length2^r and exchange letters a,b (not necessarily reverse entire word). In any group, X_1^{-1}Y_1 belongs to γ2=[G,G]. If X_r^{-1}Y_r∈γ_{r+1}, write Y_r=X_r h with h∈γ_{r+1}. Then X_{r+1}^{-1}Y_{r+1}=(X_rY_r)^{-1}(Y_rX_r) is a commutator of X_r,Y_r; modulo γ_{r+2} the element h is central because [G,γ_{r+1}]=γ_{r+2}. Thus X_r,Y_r commute in that quotient, and the next difference lies in γ_{r+2}. At class c, γ_{c+1}=1, so X_c=Y_c as evaluated group elements.

Use orientation word X_c of length2^c in the two formal symbols forward/reverse on **all active positions**, with its complement word on the opposite pair. For outer products substitute a=g0,b=g3; for inner a=g1,b=g2. Both pairs have equal products simultaneously by the same word identity. Actual ABBA AP, and common suffix padding for any D≥2^c. Class1 yields ab=ba length2, class2 yields abba=baab length4; these are included in controls. Hence a stationary finite class-c group-product map needs D<2^c. A trivial group (class0) already fails at D=1. This does not imply that increasing c provides a valid construction, nor apply to position-dependent group elements.

## 7. Countermodels and exact finite checks

The direct five-coordinate one-bit table [2] is valid on this subfamily despite D+1>2². It is not a group-product score in a 2-element group, nor a width2 sequential automaton (below); hidden width and actual output size are different. Conversely the position-dependent abelian two-coordinate construction F=(1−b_1)s_1+b_2 s_2 over F₂ is valid D=2 (each coordinate is an independent local bit contribution, and any active set has nonzero pair-difference vector). This explicitly shows the stationary class1 bound D<2 cannot be imposed on nonstationary group scores. None of the polynomial horizon bounds prove exponential arbitrary-map lower or existence of matching constructions.

verify.py tests:
- exact state reachability for all 256 stationary two-state deterministic four-symbol machines, and all 1,296 three-state stationary permutation machines;
- complete reachable safe-set graph over all 256 possible per-layer transformations at width2, with no cycles, maximum accepted horizon2; explicit safe path witness retained in result;
- deterministic permutation schedules at D=q³, group-product schedules at D=|S3|², and interval collision equalities checked by direct trajectory/products;
- exact class1 and class2 nilpotent complementary words, class2 in upper-unitriangular 3×3 group over F₂.

These checks support the proof interfaces and width2 exact optimum only, no higher-width optimum or formal Lean, Palomar, global claim. AI-assisted derivation/verification. No canonical or public changes.

[1] Scale chains and auxiliary-color barriers for no-carry norm colorings, SHA e9299051f012a53e984fd6a7d2e45f854e2164c47527ba35f456a51a71fa1850, independent 337a891b9fc3edb7571fe08a73408e72d5d3b602bb2bb6349beafccc32d1afce.
[2] Five-coordinate mask-dependent linear auxiliary, SHA ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a; independent 3500530ed6868d7180eeb5d63cb4ae27c34e784b8b0e4ea3aff1ed18545c232f.
[3] A. W. Hales and R. I. Jewett, Regularity and positional games, Trans. AMS 106 (1963), 222–229, https://doi.org/10.2307/1993764.
