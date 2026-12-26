# Three affine Boolean bits, Hamming weight modulo three: exact nonaffine ternary paired repair in dimension six

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10,05C15,11B25,15A63,06E30.

## Constructive theorem and architecture

There exists a three-label paired auxiliary on D=6 coordinates of the form F_b(s)=wt(L_b s xor z_b) mod3, with arbitrary mask-dependent 3×D Boolean linear maps L_b and affine offsets z_b in F2³. The explicit 64 rows in rows.csv contain a0,a1,a2,z as decimal bit masks; L_b sends s to (a0·s,a1·s,a2·s). Each row realizes all three labels; 14 rows have rank3, 50 rank2. A rank3 row's color classes are preimages of {000,111}, the three weight1 vectors, and the three weight2 vectors. They have cardinalities2:3:3 in the code cube, hence no color class is an affine half of the sign cube; genuinely beyond affine-half architecture. Rank2 rows allowed, exact cut characterization covers every rank/degen. Root not constant (three labels). No D7/D8/D9 existence or optimum claim.

Arithmetic interface: paired digits (t_i,3−t_i) at any radix B>=8, inner t_i=1+s_i, outer t_i=3s_i, squared norm5D+4|b|. Strict comparable b subset t, W=t\b nonempty, actual proper AP (t,s),(b,s),(b,s xor W),(t,s xor W) with outer/inner distinct norms. At least one same-norm auxiliary pair must differ. These are all proper APs in the paired digit subset because integer second differences vanish digitwise (absolute digit second difference <=6<B, recursively reduce radix), each nonconstant 4-term sequence inside digits0..3 is 0,1,2,3 or reverse. This is not the full box of arbitrary radix words or interval.

## Exact equality-system criterion

Let u=L_b s xor z_b and delta=L_b W. Compare wt(u) and wt(u xor delta) mod3.
- wt(delta)=0: identical, equality for every s (empty system of conditions).
- wt(delta)=1: change +1 or −1, never equal (inconsistent equality system).
- wt(delta)=2: change −2,0,+2. Equality iff the two flipped bits u_i,u_j differ, equivalently (a_i xor a_j)·s=1 xor z_i xor z_j.
- wt(delta)=3: change −3,−1,+1,+3. Equality iff all three bits equal (all zero or all one), equivalently (a0 xor a1)·s=z0 xor z1 and (a0 xor a2)·s=z0 xor z2.
This holds even if rank deficient, equations may be contradictory or vacuous. For a comparable edge combine the two masks' respective equality systems. The edge valid iff no sign s solves the combined system of at most four affine Boolean equations, or if either endpoint always differs. Check exact via GF2 elimination (an equation 0=1 certifies inconsistency). No heuristic statement about image size. Finite controls exhaust 30272 single-row/direction cases (all affine maps through D3 incl dependent forms/offsets) against truth comparisons and 48000 independently sampled pair cases.

## Actual witness evidence and composition

The source table was obtained by heuristic row search seeded from earlier affine-half D5 example; discovery not proof. `verify.py` independently enumerates all665 proper comparable mask edges, checks equality-system validity (38 edge pairs have neither endpoint with wt(delta)=1, relying on combined equations), directly verifies all42560 proper sign AP orientations at radix11 via exact actual 12-digit words and norms, and compares explicit ternary label values. Zero failures. All64 rows genuinely use three labels, rank stats checked. All exact, no solver, Lean or peer-review claim.

For larger paired dimension partition into blocks6 and concatenate these auxiliary labels, restricting to fewer coordinates as needed; any global nonempty direction changes a block, whose valid local repair gives at least one global endpoint cut nonzero. This yields 3^ceil(D/6) auxiliary palette on paired subbox only. Its asymptotic bit rate log2(3)/6≈0.26416 is weaker than 2/11≈0.1818 from D11 direct two-bit table, so no new asymptotic improvement. It improves the available finite remainder for D=11m+6: use m blocks of D11, plus this block, q<=3*4^m rather than generic 4^(m+1); for remaining up to5 D5 binary better, for r7..10 D11 restriction uses four. No global interval h(N), C4c, or arbitrary-box transfer established. AI-assisted research and exact computation; no public or canonical changes.
