# Exact gluing-core hedging and answer-complete pruning

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05C15, 05D10, 68R10, 11B25.

## Scope

The explicit five-coordinate sign-linear mask table from [1] has an exact eight-clause contradiction for copying the same coefficient table into both new-mask-bit slices, as [2] proves. A direct D10→D11 two-bit extension of the two-table product is a different constraint problem: both new coefficients may depend on the entire old mask. We give an exact two-copy hedging strategy for the tensor square of the eight-clause **core only**, showing that single-copy UNSAT does not automatically prove tensor-product UNSAT. A label-complete pruning reduction for the full problem tensorizes exactly and gives checked smaller constraints. Full two-copy gluing remains unresolved (bounded solver UNKNOWN), no improved D11 witness, no global #160/4c claim.

## 1. Gluing and parallel avoidance

For old sign-linear k-bit maps A^0,A^1 (one for each new-mask slice), a linear coefficient c^e_b on added sign bit e preserves old-transition validity, while any new-active transition b≤b' (old masks may equal) requires the two vectors
 A^0_b(b XOR b')+c^0_b, A^1_b'(b XOR b')+c^1_b'
not simultaneously zero. Thus each comparable input pair (b,b') has one forbidden pair of outputs (old derivative vectors). For binary k=1 this is 2-SAT. For a product of m identical old one-bit tables, the new coefficient is an m-bit vector at each complete product mask, not required to factor. Every compatible product input has local forbidden bit pairs per coordinate; exactly one forbidden pair of **output vectors**, namely simultaneous loss in every local game. Even if the one-copy game admits no successful two output functions, two copies allow cross-coordinate dependence, and impossibility is not automatically preserved.

## 2. Eight-clause core and explicit two-copy hedge

Use exact source A from [1] in both slices. Each listed comparable pair has the following forbidden bit pair (left,right):
 (0,2):(1,1), (2,2):(0,0), (2,6):(1,1), (0,6):(1,0),
 (0,3):(0,1), (3,3):(0,0), (3,7):(1,0), (0,7):(0,1).
These are the eight-implication-cycle clauses of [2]. If left output at mask0 is1, the first rectangle forces right outputs at2,6 to be0,1, then left at2 cannot be either0 or1. If left output at0 is0, second rectangle forces right outputs at3,7 both0, then left at3 cannot be either bit. Thus this core alone is UNSAT for one copy.

Normalize labels as follows. Left input is anchor x=0, alternate x_1=2 or alternate x_0=3. Right input is type t∈{0,1}, choice r∈{0,1}, corresponding (1,0)→2, (1,1)→6, (0,0)→3, (0,1)→7. Compatible left inputs for any right (t,r) are exactly anchor x=0 and alternate x_t. In the anchor row forbidden left output is t; denote the prohibited right output there by β(t,r) (values 1,0,1,1 respectively). Use normalized right shift bit z=1 iff actual right output equals β(t,r), otherwise z=0. In alternate row the prohibited left output is r and prohibited right output is complement of β. Thus core loss occurs exactly if
 x=0, left a=t and z=1; OR x=x_t, left a=r and z=0.
This normalization is a bijective recoding of each right input's two labels; it changes no constraint.

For two copies choose a left output strategy on input pairs (x,x'):
- at (0,0), output (0,0);
- at (x_0,0)=(3,0), output (0,1);
- elsewhere output (0,0) (any values would do).
For right pair with types (t,t'), choose normalized z-vector:
- if (t,t')≠(0,0), choose (1,1);
- if (t,t')=(0,0), choose (0,1).
Decode each component back to actual right bit according to β of its own right input. Verify: in first case simultaneous loss would force both left inputs anchor, because z=(1,1), and their output (0,0) cannot equal types (t,t') when nonzero. In second case simultaneous loss would force left inputs (x_0,0) because z=(0,1); but its second left bit1 differs from type0, contradiction. This is an exact deterministic hedge: all 64 compatible product pairs (8 local pairs per coordinate) avoid simultaneous loss.

It proves that this particular UNSAT subgame (the eight-clause core) has a successful tensor-square OR-avoidance strategy. It does NOT prove that its larger 243-edge local table, or the full 59,049-edge product, has such an extension. The proof depends on the core's two-type compatibility graph. It refutes only naive tensorization of the fixed 8-clause certificate.

## 3. Answer-complete core and exact tensorization

Consider any finite bipartite constraint game with left/right vertices, common answer alphabet size q, and each edge forbidding a single pair of answers (multiple edges allowed). If some answer at a vertex occurs in no remaining incident forbidden pair, remove that vertex and its incident edges, recording one missing answer. Any solution of the remaining problem extends in reverse deletion order by those recorded answers: when vertex is restored, each restored edge has its other endpoint in the formerly remaining subgraph, and missing answer avoids every such edge regardless of neighbor label. Also any full solution restricts to the subgraph. Thus exact feasibility reduction. Iterate until every remaining vertex has every answer appearing among incident forbidden labels, or all vertices removed. This maximal answer-complete subgraph is independent of deletion order (a genuinely answer-complete subgraph's vertices can never be removed by missing-label pruning, and terminal graph is itself complete).

For m-copy OR-avoidance game use vertex tuples, answer tuples, and product edges forbidding componentwise forbidden answers. Its answer-complete core is exactly the product of the left/right base core vertex sets and edges. One direction: the product of terminal complete subgraphs is complete, since for any vertex tuple and prescribed answer vector, independently choose a core incident edge carrying each component answer to obtain a product edge. Conversely follow the base deletion sequence: at each step, remove every product vertex containing the just-deleted vertex in any coordinate that is still present. At that coordinate some component answer was missing among remaining base incident edges; consequently a product answer with that component cannot occur among still remaining product incident edges. This is a valid deletion sequence in the product, leaving only tuples from base core. Combining inclusions proves exact tensorization of this pruning rule, not of infeasibility.

For the 32×32 full same-table gluing game, there are 243=3^5 compatible edges including equal masks. Exact independent pruning yields 57 remaining vertices (27 left and 30 right) and 231 remaining edges. For two copies there are 59,049 total edges and 2,048 vertices; terminal core 1,629=27²+30² vertices (729 left and 900 right) and 53,361=231² edges. This is a substantial exact reduction but core remains nonempty and label-complete. Such a core can be satisfiable or unsatisfiable; completeness itself proves neither.

## 4. Evidence and next mathematical gate

verify.py regenerates the core clauses from source A, exhaustively verifies normalized local compatibility/forbidden labels and all 64 compatible two-copy hedging pairs with actual answer recoding, and independently prunes full base and product graph, checking product equality componentwise. No solver necessary. No unrestricted or full D11 construction, no formal Lean/Palomar/peer-review or global record claim. AI-assisted formulation and verification; not published here.

[1] Five-coordinate mask-dependent linear auxiliary, SHA ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a; independent 3500530ed6868d7180eeb5d63cb4ae27c34e784b8b0e4ea3aff1ed18545c232f.
[2] Direct algebraic-degree obstruction and sharp low-degree mask-linear constructions, SHA fd9ff0126d28a3c0be322b3d7be4fa960d4dcd7aa9c3a22313604a6c70508fb4; independent 2576927ff6ffde148f01b15ed3a9c9b69f7f3e3e8376d9e3c1f8757582bfaac9.
