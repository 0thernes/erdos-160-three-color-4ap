# Reconstruction: exact source-to-theorem map

The complete mathematical exposition is [full-proof.pdf](full-proof.pdf), with source [full-proof.tex](full-proof.tex). It derives the two upper bounds, not the exact function h(N), and does not equate an analytic reconstruction with a fresh Lean proof.

## Registered bound

- Source [archived project](https://github.com/PalomarArchive/555tery--palomar-formalization--eba4f302fba2/tree/3bba89d23510420d35233921c1bc1a0ac5fd8077/erdos160-upper), theorem E160Upper.erdos160_upper.
- Registry ID PALOMAR-2026-12-18-000083-v1. The exact Solution imports E160Upper.FullProof and applies E160Upper.upper; Challenge is the specification and deliberately contains sorry. Do not import both in the same fresh proof test, and do not describe the Challenge placeholder as a flaw in the Solution.
- The pinned project audit distinguishes a more general fixed-span H>=3 mathematical claim from the **actual Lean challenge, H=3 only**. Our reconstruction covers H=3 only. The original Erdős threshold of the largest partition count forcing a 4AP in the union of two classes is h(N)-1 for N>=4, not modern h(N).
- The public index [source-index.json](source-index.json) gives Git blob and SHA-256 for 35 matched files (29 Lean files including 26 internal modules, the umbrella file, Challenge and Solution; six configuration/audit files). The 172 external and 90 own declaration locators and imports are lexical, not a verified elaboration dependency graph. No third-party source bodies are stored here.

| Layer | Named source interface(s) | Mathematical output used |
|---|---|---|
| Digits | Digits.stamp, triple/disjoint, lift_pairs/lift_triple, no_triple/no_pairs, digitColoring | 288 stamps per digit; no overflow under pair/triple hypotheses; exact quadratic norm rules out all but ABBA |
| Sign moments | Mixing.row_moment, weighted_block_moment, score_bound, good_stack | unit-vector Rademacher exponential moments with denominators 12, -4 and exponents +/-1/8; net energies 2048D and 128D |
| Uniform stack | sphere_net, Mixing.net_extension, uniform_stack, count_moderate, scale_select, mixing_exists | net size <=201^D; all-vector energies 5000D upper, 60D lower; >=m/32 blocks in one system with scaled energy between delta*n and 512n/k^2 |
| Centers | CentreMeasure.ball_model, CentreSelection.exists_patterns, Centres.exists_centres | finite probability model; one good family per vertex; fewer than kD dangerous families, bounded multiplicity per query |
| Local labels | HashCover.exists_hashes/exists_hitting_list, nonempty_local_labels | hash indices distinguish actual center identity; one list across all scales hits each dangerous family |
| Geometry | outer_gap, chord_identity, inner_distance, fine_proximity, near_shell_impossible, nested_palette | nested pair collision yields an outer point inside forbidden inner shell; final hit need not be moderate |
| Budget | dyadic_parameter_bounds, centre_radius_parameters, centre_global_error, hash_cost, hitting_cost, fineBin_identifies, palette_budget, block_palette_budget | q=1+6*4^k, D=10^8*k^3*j; exact palette card; log <=5*(10^12)^3 D |
| Scale | blocks_at_scale, digit_palette, scales_of_digit_palette, upper_of_blocks, upper_of_scales, FullProof.upper | all sufficiently large N, log palette <=16*10^8*(5*10^36+400)*(ln N)^(3/4)*(ln ln N)^(1/4), conservative constant independently derived |

The manuscript's simpler sign-moment proof (fourth moment plus Gaussian coefficient comparison) is an independent derivation of the same inequalities, not the exact Lean source's induction. The remaining steps follow the stated proof graph with original mathematical exposition and explicit finite choices. A small exact diagnostic script does not simulate the astronomical construction or prove the probability lemma for all parameters.

## Earlier own quarter-power theorem

The current source pin is c9108b495baa4848452c7e10135c2bf1ce915886 and the literal target is UncondCrowns.Erdos160.erdos160_all_N_quarter_plus_little_o (line 3428). Archived source title and docstrings use historical “WORLD-FIRST” wording. This reconstruction does not assert priority, and the external registered subpower comparator is stronger. A historical header says N<=p^4/4; the actual product theorem at line 2116 allows N<=p^4 with N<=B^d, which is what our proof uses.

| Source node | Exact scope |
|---|---|
| exists_irreducible_cubic_fp (300) | existence of a cubic with no root; source elementary counting, independently reconstructed by inclusion-exclusion |
| cubic_norm_anisotropic (693), cubic_norm_third_diff (818) | cubic-field determinant anisotropy and exact third difference |
| thirds_abba_uniform_carry (832), shidong_27p_coloring_no_abba (996) | carry uniformity on digit thirds and ABBA exclusion over prime fourth-power cyclic modulus |
| dyadicBucketIdx (1382), dyadicBucketIdx_zero_carry (1452), dyadic_bucket_behrend_only_abba (1859) | parity, small boundary-distance buckets and norm leave only strict ABBA |
| erdos160_prime_product_coloring (2116) | exact product of two palettes; valid for N<=min(p^4,B^d) |
| bertrand_postulate (3083), nat_poly_le_pow2 (3384) | elementary prime interval and exponential dominance |
| erdos160_all_N_quarter_plus_little_o (3428) | for every integer q>=1, eventually all N have a good K-coloring with K^(4q)<=N^(q+4); no subpower upper |

## Independent replay plan, not executed here

1. In an isolated fresh workspace, fetch the exact archived commit above, not default HEAD. Verify the Git blobs and SHA-256 in source-index.json (all source and configuration files). Keep all upstream bytes unchanged.
2. The archived external project uses leanprover/lean4:v4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; lock other dependency revisions from its lake-manifest.json. Check lakefile.toml, comparator.json, Challenge/Solution hashes and registry metadata first. Obtain matching Mathlib caches if available and verify pins. Build E160Upper and Solution in the isolated project, then import Solution in a fresh audit module and print axioms E160Upper.erdos160_upper. The permitted axiom set is propext, Quot.sound, Classical.choice. Run its registry comparator against the separate Challenge and Solution. A fresh independent checker/con-ron or nanoda replay must succeed on the exact artifacts before declaring an independent kernel pass. Store exact toolchain/version, commit, commands, exit codes and hashes; do not treat Challenge's intentional placeholder as a proof.
3. For the own source, checkout the cited commit (Lean 4.36.0, zero Mathlib), verify exact file SHA 2ba12f8620f68421d3c56b9bb41f47bacd8c63c168faa05d95fed978a0a95a0e. Build on pristine source with the source project's exact options, then import the compiled module and print axioms for the target and main interfaces; fresh leanchecker against the exact compiled module must succeed separately.
4. Resource guard: heavy formal replay is serial with other research builds; do not launch while the shared Lean slot is occupied. Logs distinguish time/resource failures from proof errors. No dependency changes or fresh axiom assertions without direct evidence.
5. Local portable checks: run python replay.py. The script validates every manifest member, compares exact finite results, verifies both PDF signatures, checks source inventory uniqueness/internal imports, and replays the finite control suite. This is not Lean or Palomar verification.
