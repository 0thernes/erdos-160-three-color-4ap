# Certified barrier to arbitrary nonlinear mask-aware readout of fixed D5 block bits plus one added sign

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 68T20, 11B25.

## Conclusion and precise interface

The preceding fixed-product sign-linear shift nonextension [2] is strengthened to arbitrary nonlinear readout of the two fixed local D5 bit summaries, the entire eleven-coordinate mask, and the added sign bit. It requires **no linearity, affine offset, factorization or Boolean degree bound** on that readout. We prove that any such readout needs more than 4 labels at some fixed full eleven-coordinate mask to repair all paired-word progressions. The readout does NOT receive remaining old sign data beyond the two fixed D5 bits. This is not a lower bound for general direct D11 maps, different local summaries, arbitrary changing-degree constructions, actual full-box #160 or asymptotic C4c.

## 1. Arithmetic interface and source

The source one-bit D5 table [1] has coefficient A_b (decimal b=0..31):
 19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,
 24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15.
Its bit is f(b,s)=popcount(A_b AND s) modulo2. Every A_b nonzero, so both bit values realized at every fixed local mask. Take two such groups (old 10 mask/sign coordinates) with full two-bit summary U(b,s)=(f(b_1,s_1),f(b_2,s_2)). Thus all 4 old summary values are realized at every fixed old mask. Add one elementary coordinate with mask e∈{0,1}, sign a∈{0,1}. The complete proposed auxiliary is
 F(b,e,s,a)=H_{b,e,a}(U(b,s))
where each H_{b,e,a} is an arbitrary function of the old two bits (and may depend on the entire fixed full mask and added sign as indicated). We assume for each fixed full mask (b,e), the union of label images for a=0 and a=1 has cardinality≤4. Label names can be completely different at different full masks: equality constraints are only within a pair sharing a mask.

As in [1], paired-digit words (t_i,3−t_i) in base B≥8 have t_i=1+s_i when mask0, 3s_i when mask1; norm 5D+4|b_full|. For comparable full masks b≤b' with W=b XOR b' nonempty, orient each changed elementary position forward or reverse; actual ordered vector progression has endpoints by pairs (outer first/last at upper mask, inner middle at lower mask), signs s and s XOR W in both masks. Radix injectivity gives proper integer AP up to reversal. Norm ABBA, so one of the two same-mask pairs must have distinct auxiliary labels.

## 2. Forced injection of each readout on selected masks

For local five-coordinate table a **lower gadget** at mask x means some y>x comparable with parity cuts (f(x,s)+f(x,s XOR W),f(y,s)+f(y,s XOR W))=(1,0). An **upper gadget** at x means comparable y<x with cuts (0,1). Since f is linear in sign, local cut bits independent of s. In either gadget at fixed chosen side x, its pair bits can be 0→1 or 1→0 by choosing s=0 or s=W; at opposite side the bit pair is equal. Reversing orientation swaps both endpoints. When inactive, either desired constant bit at x can be realized because A_x≠0.

Exact table scan gives lower gadget set O=[0,31] excluding {7,23,27,29,30,31}; upper gadget set I excludes {0,1,2,16}. Define old-mask set J={(x,y): both x,y∈O or both x,y∈I}. There are 976 such 10-bit masks. At every b∈J, the two local groups have one-sided gadgets on a **common chosen side**, lower or upper. Fix any added mask e and added sign a, keep the added coordinate inactive throughout an AP. For every distinct old summary pair u,v∈{0,1}²: activate exactly the differing groups, using each selected one-sided gadget with orientation making its chosen-side local bits u_j→v_j; keep other groups inactive at their chosen constant bits. This is a proper comparable-mask AP, with full chosen mask (b,e) fixed, old-summary tuple u,v on that pair and extra sign a unchanged. On opposite pair every old-summary bit is identical along the pair, same opposite full mask and same extra sign, so H cannot distinguish those endpoints. Thus the chosen pair must be split, forcing H_{b,e,a}(u)≠H_{b,e,a}(v). This applies to every pair u,v, proving injection at each b∈J, either e,a.

All four input tuples occur. With ≤4 realized labels across both extra signs at fixed (b,e), each of the two injective maps H_{b,e,0} and H_{b,e,1} has exactly four image labels and these images are the same. They are therefore bijections onto a common local palette (not necessarily same palette at other masks). For each b∈J define the unique two-bit c^e_b such that H_{b,e,1}(c^e_b)=H_{b,e,0}(0). This step uses only per-full-mask palette cardinality, no global group labeling.

## 3. Necessary gluing constraints and certified contradiction

For a new-active progression choose old masks b≤b' both in J (possibly equal), old orientation sign vector0, added orientation forward (sign0→1 in both inner and outer pairs). Full inner mask (b,0), outer (b',1). At the first endpoint of each pair, the old summary is U(b,0)=0 or U(b',0)=0; at the other endpoint U(b,W)=d(b,W), U(b',W)=d(b',W) where W=b XOR b' and d is the two-bit derivative vector of source A in both blocks. Therefore if c^0_b=d(b,W) and c^1_b'=d(b',W), both outputs coincide by the very definitions of c. The refinement would fail. This proves the same single-forbidden-answer pair gluing clauses as [2] restricted to masks b,b'∈J, **necessary for arbitrary nonlinear H of the stated form**. No assumption that H is a translation or affine permutation.

Encode one-hot answer variables V(side,b,v)=4(1024*side+b)+v+1 with v=0..3. Exact answer-complete pruning on the restricted compatible graph leaves 1597 vertices (721 left,876 right) and 52,009 edges. Restricting to this subgraph preserves the UNSAT implication; exact pruning is independently reconstructed. At each retained vertex use one four-literal at-least-one and six pairwise at-most-one clauses, at each retained edge forbid simultaneous V(0,b,d) and V(1,b',d'), yielding 63188 clauses. The identical two old block tables and J condition are invariant under swapping the old five-coordinate blocks and answer bits. At anchor old mask0 the swap fixes mask0, sends answer2 to1. Hence unit not V(0,0,2) is a sound satisfiability-preserving symmetry restriction (any solution with that answer swaps to another allowed solution). CNF 8192 variable IDs and 63189 clauses.

An independent source/encoding checker first verifies 23,424 concrete proper integer paired APs proving the readout injection (976 fixed old masks × six unordered pairs of old summaries × four choices of inactive added mask/sign; all actual masks/signs, equal opposite labels, norm geometry). It independently regenerates the restricted graph, synchronous core, exact complete clause multiset and block-swap symmetry. It asserts all local coefficient rows nonzero.

The exact CNF is UNSAT by an archived DRUP proof. Each added clause is independently checked by standalone Rust reverse unit propagation from original CNF plus all preceding verified additions; trace deletions are ignored. This is sound by induction (retained additions are consequences of original CNF) and validates the final empty clause. No SAT solver is needed for reproduction. See receipt.json for raw/compressed archive and CNF hashes, and REPLAY.txt for verified proof counts/negative control. The mathematical implication is: any proposed four-label mask-aware H would supply shifts satisfying this UNSAT necessary subsystem, contradiction.

## 4. Scope and next gate

The full fixed two-bit product has exactly four old summary values at every old mask, but the new-sign-dependent readout cannot repair the additional coordinate while retaining ≤4 labels per full mask. This goes beyond [2] by allowing arbitrary nonlinear final readout rather than sign-linear shift. It is an information restriction caused by reusing the two fixed local summaries, not a claim every possible D11 auxiliary must use more than four labels. A genuinely direct nonlinear function receiving all old signs, or a different collection of richer local summaries or different slice tables, is not excluded. No global #160/C4c record, formal Lean or Palomar/peer-review claim. AI assisted formulation, certificate search, checker and documentation.

Reproduce with python replay.py (Python3 and rustc; no SAT solver). It verifies exact compressed proof bytes, decompresses in temporary directory, checks actual injection gadgets + independent CNF encoding, compiles standalone Rust checker, validates proof empty clause and rejects a deliberately invalid proof. No executable/decompressed proof in sealed packet.

[1] Five-coordinate mask-dependent linear auxiliary, source SHA ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a; independent 3500530ed6868d7180eeb5d63cb4ae27c34e784b8b0e4ea3aff1ed18545c232f.
[2] Certified fixed-product table gluing nonextension, SHA 1d5de0c337f86158b69234be840e26fb8d94451b3e5e2beaa822f4ddb62ef8b5.
