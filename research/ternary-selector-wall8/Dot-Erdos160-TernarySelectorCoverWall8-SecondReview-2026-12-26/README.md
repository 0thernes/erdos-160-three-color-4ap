# Independent ternary selector-cover wall review

PASS: exact selector capacity five and D<=7 obstruction for arbitrary
mask-dependent ternary sign-additive auxiliaries on the complete
paired comparable-mask family only. No D7 attainment, no arbitrary
nonlinear ternary, general multibit, unrestricted #160 or 4c conclusion.
No Lean or solver launch, no canonical edit.

Primary sealed manifest
a169fdb2d28299b14b15365788030c378117f01ba1743aad62fee035b39858c1,
9 members. Three predecessor/review manifests, 14 members, rehashed
including actual root-constant D5 binary obstruction and earlier
ternary grouping/classification proof. Independent arithmetic
replay uses packed F3 pair states, subset-complement submask enumeration
and independently written RUP checker reused from our sealed D12
second review; not the primary verifier.

## Selector CNF and restriction
For r6, every nonempty P outside-domain and Q inside-domain has
one at-least-one and pairwise at-most-one clauses; 606 total local
clauses, unused IDs unconstrained. Every pair b subset t with W=t\b
and |W|>=2 contributes OR(P_b,i,Q_t,i for i in W).
Enumerating submasks of complement of b gives 473 distinct clauses;
all 1,079 clauses distinct and exact set-identical to sealed input,
768 IDs. No other assumptions. Separate independent RUP checks all
474 additions incl final empty at line484, 10 parsed deletions
ignored soundly (keeps previously entailed clauses); two invalid
unit/empty mutations on SAT rejected. Actual r5 witness domains and
all131 coverage clauses exact. For r>=6 restrict masks to subsets
of a fixed six-element set: Q_t stays inside t, P_b stays if in
selected six, otherwise replace by any available outside coordinate
(or leave undefined if outside empty). Any original covering P in
W was in selected set and retained; otherwise covering Q unchanged.
Empty domain only arises when no relevant edge in that direction.
Thus capacity exactly5 in this combinatorial selector problem.

## Actual ternary reduction

Actual paired AP criterion: both same-norm cuts cannot vanish,
independent Boolean sign choices yield pair signed sums of columns
(a_b,i,a_t,i) in F3^2 over changed W. Constants cancel.
Projective scalar signs absorb nonzero scalar multiples. With no
repeated nonzero line, valid N=1,2,4 (N=3 distinct lines in F3^2
has an all-nonzero linear relation; four lines cannot all cancel).
Repeated line of at least two columns spans all three coefficients
under signed sums. Quotient by that line: exactly one nonzero
outside column prevents cancellation, zero or ≥2 permit cancellation.
Hence validity iff one outlier when any line repeats; includes
ties/two repeated lines. Independent packed DP checks all 495
projective multiplicity patterns through eight nonzero columns.

Root constant => each nonempty upper mask t has exactly one active
coefficient inside t, since lower cut always zero and >=2 nonzero
F3 coefficients allow zero signed sum. Binary support indicator
auxiliary gives valid paired repair: upper active coordinate in W
gives binary cut1, otherwise upper ternary cut0 forces exactly one
nonzero lower coefficient on W, giving lower binary cut1. Root
binary constant. Prior exact arbitrary binary D5 obstruction
therefore proves root-constant ternary D<=4. For arbitrary D8
root with >=2 zero coefficients, singleton zeros plus disjoint
pairs of nonzeros gives ≥5 groups; each nonzero pair choose fixed
sign offsets making signed root contribution zero. Restrict masks
to unions of selected disjoint groups, signs to fixed offsets xor
group directions. Strict comparable pairs and physical paired AP
directions preserved, pulled-back map remains sign-additive,
constant root D5 contradiction. 5,281 actual D8 root coefficient
patterns with >=2 zeros independently checked grouping and signs.
Complement masks reverses comparable order and preserves OR
repair condition, so both extreme rows <=1 zero.

Exhaust actual normalized extreme root/top pairs by packed signed
sum DP: 176 valid: 16 no zeros, 48 exactly one zero among extremes,
112 common zero, none distinct zero positions. For all, majority
projective line contains both nonzero components because each
row has >=7 nonzero coordinates. Nonzero column count >=7,
so >4 distinct projective lines impossible. Only one outlier
off majority. Distinct extreme zeros would give two axis outliers,
impossible. With top no zero (swap extremes by mask complement if
needed), majority R has size7; with common zero c, nonzero outlier
e plus six majority R, top nonzero at e. A fixed coordinatewise
sign-origin flip makes root coefficients 1 on R and row-specific
top scaling by inverse common ratio makes top coefficients 1 there.
These preserve equality conditions; no polynomial mask restrictions.

For t subset R, |t|>=3: changed columns from root over t have
nonzero root coefficient1, hence ≤3 projective lines. At size3
all distinct invalid, at larger size repeated, validity exactly
one outlier. Thus Q_t can remove one outlier, leaving constant
a_t on t\{Q_t}. Size2 arbitrary selected inside leaves singleton,
size1 same, empty undefined.
For b subset R put J=R\b. If |J|>=3 and top nonzero everywhere,
all changed columns on complement have nonzero top, ≤3 lines,
so repeat + one outlier forced. In common-zero case complement
includes outlier e and zero c outside R. |J|>=3 plus e gives at
least4 nonzero top-bearing columns. If b's coefficient at c zero,
these occupy ≤3 lines, repeat. If nonzero, at least5 nonzero
columns total, repeat even allowing the horizontal line. Majority
cannot be horizontal (only c has top zero). Thus one outlier in
J at most after top=1 normalization. P_b can remove it, or any
J index if all constant. Size2 remove either, size1 remove sole,
empty undefined. Independent canonical normalizations yield
(R, excluded top)=(6,(0,2)),(7,(1)),(7,(2)); checked all coefficient
patterns for each changed-set size (426 valid internal,588 valid
external; independent symmetry reduction over J cardinalities).
Includes R6 common zero/outlier and R7 one-zero/no-zero cases.

For edge b subset t within R, |W|>=2, if neither selected coordinate
in W, both lower coefficients across W and upper coefficients
across W constant. All columns identical, possibly zero. For >=2
identical nonzero projective vectors signed sum can be zero;
for zero trivial. 63 independent exact DP controls cover each
common (a,b) and lengths2..8, including |W|2. If selecting
removes entire size2 domain, W avoidance cannot occur anyway.
Contradiction to actual paired AP. Hence selector cover solution
on R>=6, impossible. D8 blocked; D>8 coordinate restriction
fix unused masks/signs constant retains additivity and paired norm
differences. This is precisely architecture-specific D<=7.
Rate comparison log2(3)/7>1/5>2/11 follows from exact 3^5>2^7
and 11>10; comparison of this single-block architecture to the
proved D5 and D11 examples only, not universal information-rate
or global coloring lower bound.

No hidden numerical assumption, same-mask label-map issue or
extreme-zero loophole found. Prior independent folder, if any,
left untouched.
