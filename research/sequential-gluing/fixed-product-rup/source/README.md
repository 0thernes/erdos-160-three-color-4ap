# Certified nonextension of the D5-product table by one sign-linear coordinate

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 68T20, 11B25.

## Exact scope and conclusion

For the five-coordinate mask-dependent sign-linear one-bit table A of [1], take **two independent copies** on the old ten coordinates, producing the explicit old two-bit table L_b. Consider adding one mask/sign coordinate while requiring both new-mask slices e=0 and e=1 to retain exactly this same old coefficient table L_b on the other ten sign bits. The only allowed change is an arbitrary two-bit coefficient c^e_b multiplying the new sign bit, with full dependence on all ten old mask bits, no block factorization requirement on c. Affine mask-only offsets would cancel and are irrelevant. We prove there is no such one-coordinate sign-linear extension satisfying every paired-word comparable-mask 4AP constraint. This is a **fixed-table-copy extension impossibility**, NOT a lower bound on arbitrary D=11 two-bit auxiliary functions, different old slice tables, nonlinear dependence on signs, or a global Erdős #160/4c statement.

## Exact encoding of actual arithmetic constraints

Source A (decimal row masks for local b=0..31):
 19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,
 24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15.

The paired words are the exact source construction of [1]: elementary digits (t_i,3−t_i), t_i=1+s_i if inner b_i=0 and 3s_i if outer b_i=1, base B≥8. Given any proper comparable masks b≤b', W=b XOR b'≠0, the four word points ordered (b',s),(b,s),(b,s XOR W),(b',s XOR W) form a proper integer AP up to orientation; original squared norm pattern ABBA. Two pair auxiliary differences cannot both be zero.

Here each old mask b is a ten-bit integer with two 5-bit blocks b_0,b_1. L_b acting on old difference W yields the two-bit vector d(b,W) with bit j=popcount(A[b_j] AND W_j) mod2, encoded as 0..3. A new-active comparable transition on eleven coordinates consists exactly of old comparable b≤b' (equality allowed) and new mask bit flip e=0→1. The new sign bit flips, so both auxiliary differences are
 d(b,W) XOR c^0_b, d(b',W) XOR c^1_b'.
Thus a bad 4AP occurs iff c^0_b=d(b,W) AND c^1_b'=d(b',W). For old-only transitions the source table already repairs them, and new-bit contribution cancels. Therefore success is equivalent to assigning one answer in {0,1,2,3} at each left shift variable c^0_b and each right c^1_b, with precisely one forbidden pair of answers per comparable old-mask pair. This gives 3^10=59049 edge constraints including W=0. The formula does not restrict arbitrary mask dependence of those coefficients.

Apply exact answer-complete pruning of [2] (a vertex whose available answer occurs in no remaining forbidden edge may be deleted, and reverse-extended with that answer). The verified 5-coordinate base core has 27 left masks,30 right masks,231 edges; its two-copy product core is exactly 729 left,900 right,53361 edges. Even just restricting to this subgraph preserves the needed UNSAT implication (satisfiable full assignment would restrict). Our separate encoding checker regenerates the base synchronously, forms the product core as Cartesian edge tuples, and compares the full multiset of CNF clauses, rather than trusting solver generator.

For side e and mask b, one-hot variable V(e,b,a)=4(1024e+b)+a+1 encodes c^e_b=a. For each retained vertex include one 4-literal at-least-one clause and six pairwise at-most-one clauses. For each retained edge b,b' include binary clause
 (not V(0,b,d(b,W)) OR not V(1,b',d(b',W))).
The full product has block-swap symmetry: simultaneously swap the two 5-bit blocks in every mask and two bits in every answer. Source table identical across blocks, comparability and derivative relation preserved, and core exact. Mask0 fixed, answer2 swaps to1. Hence if a solution gives left shift c^0_0=2, its swapped solution gives c^0_0=1. Adding unit clause not V(0,0,2) cannot eliminate all solutions. This is the single symmetry-breaking unit, not an unapproved restriction. The independently matched CNF has 8192 variable IDs, 64765 clauses =1629*7+53361+1.

## Independent proof certificate

Glucose3 generated a proof trace from that exact CNF, without relying on solver status alone. The raw trace is 33,342,541 bytes, 262,138 lines. Its exact compressed archive and uncompressed SHA-256 are in receipt.json; the CNF hash is also pinned.

The proof is a DRUP trace: every added clause was independently verified by reverse unit propagation (RUP) from the **original CNF plus all prior accepted additions**. Trace deletions were ignored. This is sound and conservative: ignoring deletions keeps a stronger formula; if unit propagation derives contradiction with negated candidate literals under the stronger formula, the clause is a consequence of that stronger formula. By induction every retained original clause and previously accepted addition is itself a consequence of the original CNF, so the stronger retained formula is logically equivalent to the original. Thus each new RUP consequence holds in the original CNF. Deriving empty clause certifies UNSAT. No RAT-only step is accepted, and no external SAT solving is needed for replay.

Independent standalone Rust checker implements exact Boolean unit propagation using watched literals, resets assignments per candidate, ignores deletions, and asserts each addition RUP. It checked all 140,562 additions, skipped 121,576 deletions, and verified the final empty clause at line 262,138. Separately an independent Minisat22 propagator (unit propagation only, no SAT search) verified the exact same sequence and empty clause. The independent encoding checker matches every clause and exact block-swap edge symmetry. The result is therefore a computationally certified fixed-table-copy nonextension, not mere UNSAT status.

## Reproduction (no discovery solver required)

Run python replay.py using Python3 and rustc installed. It verifies byte hashes against receipt.json, runs the independent encoding check, decompresses the exact proof into a temporary directory, compiles the standalone Rust RUP checker, and checks to the empty clause. Temporary compiled objects and decompressed trace are not part of this sealed packet. check-minisat.py is a second optional checker needing PySAT and an uncompressed trace placed adjacent; the required default replay has no SAT solver dependency. The archive preserves the exact proof bytes that were verified. Each independent checker uses the same pinned original source table, not a claim copied from another result.

No formal Lean/Palomar or peer-review claim. AI assistance supported proof search, encoding, independent checker implementation and documentation.

[1] Five-coordinate mask-dependent linear auxiliary, SHA ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a; independent 3500530ed6868d7180eeb5d63cb4ae27c34e784b8b0e4ea3aff1ed18545c232f.
[2] Exact gluing-core hedging and answer-complete pruning, SHA e5639ed5fde15d844b954101ed5126b7286454ed846a7c24256acb4ff3293479; independent review 527d01d61312abe1d2bc1a4f309004736057ac39c9a8cb0c6dc6e1beea107837. That eight-clause tensor core is hedgeable, whereas the full verified copy language is not.
