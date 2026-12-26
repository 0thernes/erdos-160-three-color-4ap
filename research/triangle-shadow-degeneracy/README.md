# Selected triangle-shadow degeneracy obstruction

New scoped analytic theorem, author Alexander Stephen Donahue, Independent Researcher, Spokane, Washington, ORCID 0009-0006-8168-9648, MSC2020 05D10/11B25. AI-assisted mathematical discovery and independent review.

For every good coloring of [N], maximum original label class M, select one distinct-label triple for each proper 4AP and form their edge-shadow graph. For every such selection, degeneracy k obeys A_N <= 6 N M binom(k,2) <= 3 N M k², hence k>=sqrt(N/(72M)) for N>=12. Exact proof counts APs covered by a fixed triangle via two distinct color classes and the six choices of ordered positions for numerically ordered vertices; assigns each graph triangle to earliest vertex in degeneracy deletion order and bounds its min-pair class weight by w_v M. Overcounting is safe. Separate AI review passed this sharper constant.

This extends the previous deductive four-label incidence obstruction to *all sparse-shadow degeneracy certificates*, not merely maximum incidence. Applying the prior exact norm + stamp maximum-class bounds gives the same source normalized degree coefficients: sqrt(10) with Gaussian divisor bound, sqrt(20/3) elementary circle, positive sqrt(2 log2(4/3)) generalized universal stamp. It rules out sub-sqrt-log degeneracy in that source full-box refinement, not low chromatic number. A dense tripartite shadow can have arbitrarily large degeneracy and still be 3-colorable; actual quotient minimization targets chromatic number. No true h(N) lower, no 4c numerical improvement, no new Lean theorem or registry claim.

Exact finite controls: all 1024 graphs on 5 vertices times 3^5 positive weight assignments (248,832 checks) satisfy weighted triangle sum <=NM binom(k,2); earlier six actual witness rows give integer degeneracy lower diagnostics 23,36,23,36,8,13 for every chosen shadow, not exact shadow degeneracies or global chromatic minima.

Input prior degree barrier manifest b37c9cd6cb9c91454b27e070c719d482f53cb73b2429918a5593e7f0e4996d4b, degree-result.csv. Run python verify.py path/to/degree-result.csv. Full analytical proof in triangle-shadow.tex/pdf.

Separate independent mathematical review PASS, no new kernel replay. Original registered Pokulevskii result and pinned 4c status unchanged.
