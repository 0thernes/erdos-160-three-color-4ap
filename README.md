# ErdÅ‘s Problem 160: three colors on every 4-term arithmetic progression

Independent research dossier, local candidate. This is not a solution, record claim, or independent replay of the entire external Palomar proof.

For positive N let h(N) be the minimum palette size for a coloring of {1,...,N} in which every proper 4AP uses at least three distinct colors. This is ErdÅ‘s #160, not OpenAI's release item 160 (van der Waerden). The exact asymptotic rate is open in the checked sources.

## Current primary-source comparison

- [Palomar record PALOMAR-2026-12-18-000083-v1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-18-000083-v1.json), Danil Pokulevskii: eventually h(N) <= exp(C (ln N)^(3/4)(ln ln N)^(1/4)) for one absolute positive C. The registry records verification; neutral review. Source commit 3bba89d23510420d35233921c1bc1a0ac5fd8077, Lean 4.35.0. This is subpower, NOT polylogarithmic. The live problem page abbreviates the upper bound with its exponential missing. The initial twenty exact source Git blobs were subsequently expanded to the full 35-file source and configuration inventory, including Challenge and Solution; no new kernel replay performed here.
- [Shiâ€“Dong v2](https://arxiv.org/abs/2607.20752v2): h(N) <= N^(1/4+o(1)); weaker asymptotically than the registered upper.
- [Raghavan v3](https://arxiv.org/abs/2603.27045v3), Theorem 1.4: r3(N) <= N exp(-Omega((ln N/ln ln N)^(1/6))). The prefix reduction below gives h(N) >= exp(c(ln N/ln ln N)^(1/6)) for some c>0 and all sufficiently large N.
- [Orton Thorpe, Hexagon 2612.02381v1](https://hexagonmath.org/2612.02381v1): an explicitly AI-generated, unreviewed claim of a stronger Roth rate. If that claimed theorem is correct, the same prefix reduction gives h(N) >= exp(c(ln N/(ln ln N)^2)^(1/4)). This is conditional attribution, not a verified theorem of this dossier.

## Own exact public dependency pins
- [Direct 4AP/upper](https://github.com/0thernes/erdos142-erdos160-upper-direct4ap/tree/1f04550f03996f35bb7157eeead2a8c8041ce66f) CI 50676267380 success: h(N) <= 9 N^(29/49) from cyclic lift; distinct direct r4 shell result. Not the strongest known upper.
- [Conditional lower bridge](https://github.com/0thernes/erdos142-subquarter-ghost-erdos160/tree/aabe4155f4710ca28cd5be540f25a90fadef84fc) CI 50677849152 success: exact prefix reduction; a stronger lower rate requires an explicit GeneralRothUpper premise.
- [All-N power theorem](https://github.com/0thernes/erdos-142-unconditional-analytic-crowns/blob/c9108b495baa4848452c7e10135c2bf1ce915886/UncondCrowns/Erdos160SubSqrtColoring.lean#L3428) CI 51302814165 success: for each natural q>=1 eventually exists K with K^(4q)<=N^(q+4) coloring every 4AP with >=3 colors. Equivalent exponent 1/4+1/q; strictly weaker than registered subpower external result.
- CI status is historical at these pins, not a new independent proof replay.

## Exact elementary bridge to Tao 4c
Let r3(N) be the largest 3AP-free subset of [N], Ï‡3(N) the minimum number of colors with all classes 3AP-free, and r4(N) the largest 4AP-free subset. Write M=floor((2N+1)/3).

1. **Sharper prefix.** Ï‡3(M)<=h(N). Any 3AP a,a+d,a+2d in [M] extends right to a+3d<=M+(M-1)/2<=N, so a monochromatic triple would violate the 3-color condition. Hence M<=h(N) r3(M).
2. **Same-scale bridge.** Ï‡3(N)<=2h(N). Partition [N] into two contiguous intervals of lengths ceil(N/2),floor(N/2). For the first, every 3AP extends right (apply the preceding calculation); for the second reflect n->N+1-n. Refine a good h-color with an interval bit. This proves r3(N)>=N/(2h(N)) for every positive N by pigeonholing.
3. **Two-color union.** For N>=4, h(N)>=3. Any two color classes together form a 4AP-free set. Sum their sizes over the pairs: (h-1)N<=binom(h,2)r4(N), i.e. 2N<=h r4(N). This is the distinct r4 bridge, not a construction for 4c.
4. **Fractional/ordinary 3AP coloring rate.** N/r3(N)<=Ï‡3(N)<=ceil(((2N+1)/r3(N))*ln(2N+1))+1. Embed a maximum interval 3AP-free set in Z/(2N+1)Z; integer second differences are smaller in absolute value than the modulus, so cyclic AP-freedom holds. Translates cover each point uniformly; greedily select translates covering at least the r3(N)/(2N+1) fraction of uncovered points. The displayed number suffices since (1-u)^t<=exp(-ut). Assign each point to its first cover. Thus the difference log2 Ï‡3(N)-log2(N/r3(N)) is O(log log N).

Consequently C4c = limsup log2(N/r3(N))/sqrt(log2 N) = limsup log2 Ï‡3(N)/sqrt(log2 N) <= limsup log2 h(N)/sqrt(log2 N). A genuine all-N h bound of the form exp(o(sqrt(ln N))) would imply C4c=0, while the current registered exponent 3/4 gives no finite coefficient by this inequality. The reverse implication is not established. A 3AP-free coloring need not be rainbow-good: 0011 on [4] has no monochromatic 3AP yet fails the 4AP requirement.

This elementary proof is stated in full above, not asserted as literature priority or end-to-end Lean. Arhan Canli (Quantavane), November 2026, supplied the 77-position witness (all 950 4APs independently rechecked; the external lower proof M(6)=53 by Scott Schluer was not rechecked). Exact finite controls enumerate all set partitions and binary subsets through N=10. One million deterministic tabu steps for N=78 found no valid witness; the best seed has exactly one bad 4AP (3,28,53,78), not a lower bound. Exact finite controls and a reproducible bounded local search are included; neither changes the asymptotic frontier. The main research gate is control of the three two-pair patterns (AABB, ABAB, ABBA) simultaneously without large palette overhead.

## External proof architecture, source-bound reconstruction
At dyadic j, k=2^j, q=1+6*4^k, m=k*j, n=10^8*k^2, D=m*n. The registered proof's FullProof.blocks_at_scale uses Mixing.mixing_exists and Nested.nested_palette, built from center selection, digit palette, signed-moment mixing, hash covers, and local labels. Interpolation.upper_of_blocks uses block_palette_budget (palette â‰¤ exp(A D), A=5*(10^12)^3) and digitColoring. At scale q^D, ln N is Î˜(k^4 j), ln palette is O(k^3 j), hence O((ln N)^(3/4)(ln ln N)^(1/4)); neighboring scale logarithms have bounded ratio, yielding all sufficiently large N. The original snapshot reconstructed rate conversion; the companion full-proof now also reconstructs the finite geometry, center selection and mixing argument, with independent sign-moment estimates and no claim of fresh kernel replay. GeometryGlue.chord_identity is a reusable exact Euclidean identity, but its thin-shell and mixing construction does not give an improved 4c density automatically.

The complete source-bound proof reconstruction is now available as [full-proof.pdf](full-proof.pdf) and [full-proof.tex](full-proof.tex). It includes the actual finite coloring, independent sign-moment argument, center/hash/list geometry and explicit all-N parameter conversion, plus the earlier own cubic-norm/dyadic-bucket proof. The [reconstruction map](reconstruction.md) links 35 exact source/configuration blobs and explains the independent Lean replay gate.

See alphabet-crosswalk.md for direct/adjacent Atlas connections, sources.json for immutable links, bridge.tex for a self-contained mathematical note, and verify.py for finite checks.

## Research contributions and scope

Alexander Stephen Donahue (Independent Researcher, Spokane, Washington; ORCID 0009-0006-8168-9648) is responsible for the research direction and intended publication. OpenAI ChatGPT/Dot assisted with source audit, mathematical reconstruction, exact finite scripts, LaTeX drafting, and red-team checks. The candidate is not peer reviewed and the external proof was not independently kernel-replayed here. Source results remain credited to their original authors. No DOI, software heritage identifier, new registered verification or external endorsement is asserted. Original materials are licensed under Apache-2.0; third-party sources retain their own terms and attribution (see LICENSE and NOTICE). A pre-publication local candidate was created on 2026-12-26.

Run python verify.py for the finite checks or python replay.py to verify the complete manifest and compare the regenerated JSON semantically.

## Parameter frontier (v2 candidate)

The [parameter-frontier proof](parameter-frontier.pdf) ([LaTeX](parameter-frontier.tex)) derives a sharp within-framework cost barrier: the complete declared Cartesian palette in the registered proof, under its sufficient radius, center, shared-list and scale requirements, has log-size at least a constant times (ln N)^(3/4)(ln ln N)^(1/4). This does **not** bound the true h(N) from below or the number of distinct realized labels. The result identifies a variable-scale coarse cost, a sharp local triangle-radius counterexample, and a rank barrier to universal absolute fine-code compression. The two hypothetical ideal compressions only reach power 1/2 in this model, not sub-sqrt-log; the one-sided directional condition is an open research gate, not a construction.

Run python verify-parameter-frontier.py for exact finite diagnostics. The manual-only pinned Lean workflow may replay the external or own exact theorem on separate hosted runners; it has not yet run and does not create an official Palomar receipt. It verifies exact source/dependency pins, target axioms, and fresh-checker exit status independently. No publication or priority assertion is implied by its presence. The new standalone [ParameterArithmetic.lean](ParameterArithmetic.lean) has already passed a local Lean 4.36.0 build and fresh checker for three exact natural-number lemmas only; see [ARITHMETIC-RECEIPT.md](ARITHMETIC-RECEIPT.md). The full analytic frontier theorem is not formalized. The manual workflow also offers an isolated arithmetic lane.

See [CLAIMS.md](CLAIMS.md) for the theorem-by-theorem evidence register and [ERRATA.md](ERRATA.md) for explicit historical scope corrections. MSC2020: 05D10, 11B25.
