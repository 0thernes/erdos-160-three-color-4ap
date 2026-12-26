# Family-only common-center selection: a scoped random-model obstruction

This is an independent analytical obstruction to a proposed shortcut in the registered Pokulevskii Erdős #160 coloring. It does not disprove the registered theorem, prove a universal coloring lower bound, or rule out deterministic center selection / new correlated labels. It is separate from the previously published v0.2 parameter-frontier proof.

## Exact geometry

For two vectors x,w at distance a, a common center v in the two radius-r balls obeys
||v-(x+w)/2||² + a²/4 = (||v-x||²+||v-w||²)/2 <= r².
Thus the intersection is contained in a ball of radius sqrt(r²-a²/4) (or empty if a>2r). For a moderate block in an actual box 4AP, a=3||h||>=3sqrt(delta*n), r=sqrt(n), so its intersection volume fraction relative to radius-r ball is at most
theta <= (1-9delta/4)^(n/2) <= exp(-9delta*n/8).
The inner forbidden ball radius is r_i=sqrt((1-delta/2)n), with volume fraction theta_i=(1-delta/2)^(n/2). Consequently
theta/theta_i <= exp(-7delta*n/8).
This uses only the exact Euclidean parallelogram identity and log(1-z)<=-z.

## Fixed source draw count

Fix a particular nonconstant box 4AP and choose one mixing system/scale with at least m/32 moderate blocks, before randomly drawing centers. In the source random model, each family/block draws Q independent centers with probability a_mid of lying in an outer radius-r ball. The source chooses Q so 1000<=Q*a_mid<=1001. Independence of blocks gives the following bound for any one family having common centers in at least m/32 moderate blocks:
2^m * (1001 exp(-9delta*n/8))^(m/32).
There are L<=exp(2m) families. At delta*n=10000, the union bound is less than exp(-348m), since ln(1001)<8, ln(2)<1, and 3-(11250-8)/32<-348.

The source family-only replacement would need at least m/32 moderate block common centers to infer the dangerous set for the inner vertex. This exact property fails with probability at least 1-exp(-348m) for the fixed pair under the current center draw model. The original proof avoids this requirement by using center-identifying hashes on equal labels; the original proof remains intact.

## Robust draw-count tradeoff

Even changing Q alone cannot produce a high-probability simple replacement. Let t=Q*a_mid, allow arbitrary positive integer Q, and keep L<=exp(2m). The probability that one family has no inner-radius center for fixed x in all m blocks is at most exp(-m t theta_i). If the probability that some family is good for x is at least 1/2, union bounding over families forces
t theta_i <= 2+ln(2)/m <3.
For a moderate pair block, the chance that at least one center lies in both outer balls is therefore <=t theta<=3 exp(-7delta*n/8).
The probability that any family has a common center in at least m/32 moderate blocks is at most
exp(3m) (3 exp(-7delta*n/8))^(m/32) < exp(-270m)
at delta*n=10000, since ln(3)<2 and 3-(8750-2)/32<-270.

Thus high-probability good-family existence for even one fixed outer point and high-probability universal family-only pair alignment cannot both be obtained in this independent-center model with the source's family-count budget, merely by increasing Q. This is a probability upper bound, not impossibility of some rare realization, non-independent sampling, a new assignment strategy, or conditional hash replacement. No claim is made about selected realized color classes or actual h(N).

## Relevance and exact inputs

Pinned primary source:
- https://github.com/PalomarArchive/555tery--palomar-formalization--eba4f302fba2/blob/3bba89d23510420d35233921c1bc1a0ac5fd8077/erdos160-upper/E160Upper/Centres.lean
- same commit: E160Upper/CentreSelection.lean, E160Upper/CentreMeasure.lean, E160Upper/Mixing.lean, E160Upper/Nested.lean, E160Upper/CentreBounds.lean
- https://data.palomar-registry.org/entries/PALOMAR-2026-12-18-000083-v1.json

The source is an external verified registry entry; the underlying external Solution subsequently passed the pinned hosted fresh replay; no formalization of this lens argument in this packet. This is an independent elementary lens estimate and union-bound derivation for its explicit random center method. The exact arithmetic constants are checked by verify.py. The source's 3/4 exponent and C4c bounds are unchanged. A viable improvement must exploit more than family matching, e.g. correlated center-index/label selection or a new directional energy certificate, not optimization of this Q alone.
