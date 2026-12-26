# Second independent review: fixed D11 layer arbitrary-readout obstruction

PASS restricted necessity theorem and six exact finite certificates.
No unrestricted D12 impossibility, no conclusion for other layer tables,
permutations, different summaries, arbitrary direct nonlinear auxiliary,
or global h(N)/4c. No Lean, solver launch, publication or canonical edit.

Primary sealed manifest
7d305a7af5e814a2a8dba23e6da77b74faf8cd70cfcc5dc680fbc18760ae54e5
all 25 members; prior exact D11 construction and irreducibility seals
all 11 members. Source rows and witness CSVs byte identical.
Independent second review uses its own physical radix13 encoding,
submask enumeration and independently written single-thread
in-place watched-literal RUP checker, not the primary verifier.
Existing independent-review folder untouched.

## Mathematical inference and exact scope

Source D11 two-bit row coefficients are nonzero and distinct, giving
rank two, so all four labels occur at each old mask. Every unordered
label pair l<h has an explicit witness at its mask b: strict comparable
other mask t, W=b xor t, old sign s such that F_b(s)=l,
F_b(s xor W)=h and F_t(s)=F_t(s xor W). These are actual paired
radix digit APs with two outer equal norms higher than inner equal norms.
There are 2048*6=12,288 such witnesses, independently reconstructed,
not merely a claim of irreducibility by label occurrence.

For fixed new mask e and new sign z, keep the new coordinate unchanged
in each witness. Any H_(e,b,z) identifying l,h collapses that norm
pair; the opposite already-equal label pair remains equal because its
mask and new sign are also fixed. Both norms distinct, giving exactly
two refined labels, a forbidden paired AP. Thus both H_z must inject
all four old labels. If palette across both z at this fixed full mask
has total at most four labels, both injective H_z are bijections onto
the SAME four labels. This argument works for arbitrary nonlinear
readout and arbitrary mask-dependent output naming. It does not rule
out direct dependence on other old sign information, or more than four
labels at a full mask.

For e=1, G_b(s)=F_(pi(b) xor c)(pi(s)); pi is a coordinate permutation
and c all zero or all one. Complement reverses comparability, not
the direction W's XOR image. Pull back each source witness via pi inverse
and complement. Both transformed masks comparable and distinct;
the actual ordered integer AP is built with the higher/full norm mask
as outer pair. The transported sign pair differs by inverse W and
has exactly same label distinction at target mask, equal opposite norm
pair. This holds in all six fixed choices, including complement modes;
no preservation of original mask Hamming weight needed for witness
repair because strict comparability preserves two distinct norms.
Independent reconstruction tested 24,576 lower-layer witnesses
(12,288 x two fixed new signs) and same count in each upper mode.

Since ranges at each fixed full mask coincide, define uniquely
c_(e,b)=H_(e,b,1)^(-1)(H_(e,b,0)(0)). This uses only the preimage
of one label, not a sign-linear assumption on H. For every old
b subseteq t including equality, full lower (e=0,b) and upper
(e=1,t) differ in W'=(1,b xor t). Start physical sign s=0,
new sign zero. Same-mask sign partners are old 0,z0 and old W,z1.
Old source labels at sign0 are zero in both F and G because both
are sign-linear in old signs; the pair at lower is equal iff
c_0,b=F_b(W), upper iff c_1,t=G_t(W). Both equality forbidden
by distinct norms and the >=3-colors rule. This yields exactly
one forbidden simultaneous assignment per comparable old pair.
W=0 MUST NOT be omitted: new mask bit still changes, giving actual
proper AP. Independent enumeration by submasks of b's complement
checks all 177,147 actual integer APs in radix13 with equal successive
nonzero signed differences and ABBA norm pattern. Separately
all 175,099 strict old comparable pairs have original valid repair.
For sign-linear shift H label +c z, this CSP also suffices; our
arbitrary-readout impossibility uses necessity only.

## Independent certificate replay

At every one of 4096 (e,b), four truth variables, one at-least-one
plus six distinct pairwise-exclusion clauses: 28,672 clauses.
177,147 forbidden binary clauses, including depth-change-only W=0,
total 205,819 clauses/16,384 variables. No symmetry breaking,
hidden output name constraint, other linearity or readout requirement.
Reconstructed exact clause SET per mode, every parsed clause unique;
sets identical to sealed input (hence also multiplicity). Permutations
and complement explicitly checked against all six receipts.
All gzip raw and compressed bytes/lengths independently checked.
The independent Rust checker retains prior clauses (ignores
verified-format deletions), deduplicates literals, watches two
literals with in-place relocation; assumes only negation of proposed
clause plus prior valid units; conflict establishes RUP. Keeping
deleted clauses is sound because all retained additions are entailed
by original CNF. It checks exact final empty, no solver needed.

Exact per-mode additions: identity 18733; reverse 7455; rotate 3375;
random specified permutation 3994; complement 4824; revcomp 4163.
All six final empty clauses present at last proof line, no trailing
unverified proof step. Total 42,544 RUP additions and 1,234,914
original clauses across six inputs. Two independent invalid-proof
controls on SAT reject unjustified unit and unjustified empty.
All verification sequential; temporary executable/proof deleted
by temporary directory lifecycle. This is a restricted fixed-layer
readout extension obstruction, not a claim D11 is optimal or D12
arbitrary direct repair impossible.
