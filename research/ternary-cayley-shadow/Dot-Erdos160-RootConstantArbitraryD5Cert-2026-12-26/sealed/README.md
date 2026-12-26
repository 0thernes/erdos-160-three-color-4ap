# Exact root-constant binary paired auxiliary capacity, without any degree assumption

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 11B25, 68T20.

Theorem. A family of arbitrary Boolean functions F_b(s), one per b in {0,1}^D, with F_0 constant, cannot repair every paired ABBA 4AP at D>=5. At D=4 an explicit sign-linear family does. Thus maximum dimension is exactly four for root-constant binary auxiliaries on this paired subfamily, with no restriction on either mask or sign degree. This is not a statement about general nonconstant root at D5, any multibit label, full norm boxes, or global Erdos #160 or C4c. Computational finite theorem with independently replayable certificate, not Lean or peer-reviewed.

## Arithmetic and semantic equivalence

For D paired digit positions, put t_i=1+s_i at inner b_i=0 and t_i=3s_i at outer b_i=1, each encoded by two actual digits (t_i,3-t_i) in any integer radix B>=8. Norm is 5D+4|b|. For comparable masks b proper subset t, W=b XOR t nonzero, and every s, word sequence (t,s),(b,s),(b,s XOR W),(t,s XOR W) is a proper integer 4AP: on changed coordinates digits traverse 0,1,2,3 or reverse and complementary digit oppositely, unchanged coordinates fixed; mixed radix injective. Outer norm and inner norm differ. To obtain >=3 refined (norm,bit) labels precisely requires at least one same-norm pair bit inequality. There are no assumptions on how F is computed.

Complement all bits at each mask independently so F_b(0)=0; pair equalities are invariant. Root constant then F_0(s)=0 always. At D5 use exactly 1024 Boolean variables x_(b,s)=1+32b+s, 32 gauge units + 31 further root units. For every 211 proper comparable pair and one s representative of each of 16 unordered orientation orbits {s,s XOR W}, forbid exactly the four assignments in which both inner pair and outer pair equal. Each represented by one four-literal exclusion clause, with literals positive for forbidden zero and negative for forbidden one. There are exactly 3376 orbit constraints x4 clauses +63 units =13567 clauses. This is a direct truth-table encoding, no auxiliary variables, degree restrictions, or hidden symmetry beyond legitimate mask-wise complements. A solution exists iff the CNF is satisfiable.

The independent encoding verifier reconstructs all actual integer 4APs (base11, 6752 orientations) and exact norms, every forbidden assignment, complete clause multiset and all units. This verifies no source mistakes or solver-dependent model interpretation.

## Certificate and attainment

Glucose4 generated DRUP, but solver status alone is not relied on. Standalone Rust watched-literal checker independently verifies 27209 RUP additions including empty at line50572, ignores 23363 deletions, retaining all original and verified-derived clauses. Soundness: each accepted addition is a unit-propagation consequence of retained clauses; inductively the retained conjunction is equivalent to original CNF. Ignoring deleted clauses does not change that implication. Empty therefore implies original CNF unsatisfiable. Hashes and lengths in receipt.json. Negative unjustified unit 2 is rejected. No solver needed for replay (Python and rustc only).

At D4 use F_b(s)=parity(A_b AND s), row coefficient masks in b order 0..15: 0,15,6,13,12,9,3,10,10,3,9,12,5,6,15,8. The verifier checks all 1040 actual AP orientations and refined labels. Root constant. Restriction to any five chosen coordinates with others both mask and sign fixed zero preserves the full proper comparable paired condition and constant root, so arbitrary D>=5 impossible. No assertion of best possible dimensions for nonconstant root. Prior sign-quadratic root-constant theorem is a valid weaker specialized result.

AI-assisted research, formulation and certificate discovery. Reproduce using python replay.py. No canonical changes or publication in this packet.
