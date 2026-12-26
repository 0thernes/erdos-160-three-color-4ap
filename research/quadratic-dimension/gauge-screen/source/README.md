# Gauge-inconsistent polar family passing all D5 rectangle screens, but failing a mandatory-cut triangle

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 15A63, 11B25.

## Scope

Strengthening the nonvacuity example in [1], we give an explicit mask-varying polar family in D5 that satisfies polar compatibility for every comparable mask pair, passes every embedded four-group 15-rectangle null-hit screen (including groups of more than one coordinate), yet has an inconsistent linear gauge. It is still NOT a valid quadratic auxiliary: a three-equation local mandatory-cut contradiction rules it out. This sharply separates necessary screening conditions from actual feasibility. We give the exact linear/SAT interface for any fixed polar family and a short failed-feasibility certificate, not quadratic advantage or arbitrary #160/4c bound.

## 1. Exact direct quadratic criterion and mandatory-cut equations

Use the paired-digit source [1,2]: each elementary digit pair (t,3−t), inner t=1+s at mask0, outer t=3s at mask1, base≥8. Norm 5D+4|b|. Any proper comparable mask pair b≤b' with W=b XOR b' and any signs s gives proper integer AP up to orientation, with inner mask b, outer b', signs s,s+W in each pair. Actual ABBA. F_b(s)=c_b+A_b·s+Q_b(s) over F₂ with homogeneous squarefree quadratic Q_b and alternating polar B_b. Derivative cut d_b=A_bW+Q_b(W)+(B_bW)·s. Thus as in [2], given fixed B family:
- if both polar vectors nonzero and unequal, impossible (independent forms have simultaneous zero);
- if both equal nonzero, exact mandatory **linear equation** on A:
  (A_b+A_b')W = 1+Q_b(W)+Q_b'(W);
- if exactly one polar vector zero, constant cut at zero side must be1, exact mandatory linear equation A_zero W=1+Q_zero(W);
- if both zero, require OR of their two constant cuts, a disjunction of affine linear forms.
These exhaustive conditions are equivalent to validity for every sign orientation. One can first independently solve mandatory GF2 linear equations and eliminate, then remaining OR constraints; any inconsistent mandatory subsystem already certifies no valid F, no solver optimality required.

In particular at a given mask b, for every W in radical K_b such that some comparable neighbor's polar vector on W nonzero, must have A_bW+Q_b(W)=1. This is a single linear functional of W on K_b (Q_b restricted radical linear). All such one-sided forced directions must belong to an affine hyperplane avoiding zero; an odd dependency among them immediately disproves feasibility. This local condition is independent of 15-rectangle and gauge consistency screens.

## 2. Exact compatible screen-passing family with inconsistent gauge

D=5, encode an alternating matrix by bits on lexicographic pair order 01,02,03,04,12,13,14,23,24,34, Q_b(s) the corresponding squarefree quadratic. Explicit row codes b=0..31:
 205,253,0,0,0,732,0,90,0,428,794,0,0,0,0,3,
 109,93,747,731,588,636,202,0,0,0,954,906,797,813,411,427.
Every proper comparable pair has either a zero polar side or equal nonzero polar vectors (211 proper pairs in D5).

For every embedding of the 15-rectangle certificate [2], assign each coordinate one of six categories C (fixed0 outside), A (fixed1 base), and U1,U2,U3,U4 with all four groups nonempty and disjoint. There are exactly 480 such assignments in D5: four singleton groups and one leftover fixed outside0/1 (5*24*2=240), OR four groups with one doubled and others singleton (choose pair10, assign doubled group4, assign other3!=6, total240). Each embedding has a zero polar derivative at at least one endpoint among its 15 comparable edges. Exact verifier checks all480, no screen failure. This includes all possible fixed outside masks and disjoint-group embeddings in D5; sign shifts do not affect polar vectors. Screen passage is necessary, not sufficient, for valid F.

Nevertheless the gauge system of [1] inconsistent. Same 19 equation pattern as first example (RHS values may differ); radical row equation ell_b·w=Q_b(w), edge equation (ell_b+ell_b')·W=Q_b(W)+Q_b'(W) with W=b XOR b' and equal nonzero polar:
 edge21,29; edge1,17; edge16,21; rad21,25; edge29,31; rad0,23; edge1,5; rad5,30; rad16,24; rad29,11; edge5,31; edge16,29; rad7,31; edge0,7; edge7,31; edge17,29; edge1,21; edge0,16; rad17,28.
The included verifier checks all radical and edge premises, computes exact RHS from displayed row codes, and verifies XOR coefficients zero, XOR RHS one. Thus any gauge normalizing radicals and aligning quadratic values on shared nonzero polar directions impossible. Unlike first example this cannot be dismissed by the entire 15-rectangle screen alone.

## 3. Mandatory-cut contradiction

At lower mask b=2, polar B_2=0 and Q_2=0 (row code0). Compare upper masks b'=7,10,15, all containing b. Their difference W respectively 5,8,13, nonzero at upper polar sides (exact verified). Thus each of these requires lower cut constant1:
 A_2·5=1, A_2·8=1, A_2·13=1.
Here masks encode vectors, and 5 XOR 8=13. Summing three GF2 equations yields 0=1. This is the full explicit certificate of no valid F with this polar family, no SAT solver needed. It also demonstrates the mandatory local hyperplane screen detects failures invisible to polar compatibility, rectangle null tests and gauge inconsistency.

A bounded joint feasibility search for the **same 19-equation gauge pattern** plus all actual quadratic cuts returned solver UNSAT; this is not part of the theorem and no general gauge-collapse claim follows. Other gauge dependencies and higher sign-degree remain open. The productive search target is a polar family passing compatibility and exact mandatory cuts and remaining OR constraints with consistent A, **and** certified gauge inconsistency (necessary for improvement over sign-linear, not implying larger dimension is achieved).

## Evidence

verify.py checks exact row codes, all211 comparable pairs, all480 full group embeddings, all19 gauge dependency equations and mandatory triangle. AI-assisted finite construction discovery and proof verification. No Lean, Palomar, global numerical improvement, public or canonical changes.

[1] Linear gauge collapse for binary sign-quadratic mask-dependent auxiliary maps, SHA 0ba777797c000a1b95eeafc660d905cb0ced84acfdb5dc0d580587c6fdb0c138; independent 62bfc356a8eb4f7c73115b1e9be94398805e6b6cf4668f27a76bf356925eec49.
[2] Direct binary sign-quadratic auxiliaries: polar compatibility and rank obstruction, SHA f0f2bd3da5ab0c18fa529946e86018f5c15edd741a66ee411bcdf49b180e05b9.
