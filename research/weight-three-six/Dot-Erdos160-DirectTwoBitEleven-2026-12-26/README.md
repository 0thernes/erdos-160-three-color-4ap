# Direct two-bit sign-linear repair in eleven paired digit coordinates

Alexander Stephen Donahue, Independent Researcher, Spokane, Washington. ORCID 0009-0006-8168-9648. December 26, 2026. MSC2020 05D10, 05C15, 11B25, 68T20.

## Constructive theorem

There exists a direct family F_b(s) in F2^2, indexed by b,s in F2^11, linear in the sign vector s separately at every mask b, such that for each strict comparable mask pair b subset t and W=b XOR t nonempty,

 F_b(s) != F_b(s XOR W) OR F_t(s) != F_t(s XOR W) for every s.

The family is explicitly given by 2048 pairs of 11-bit coefficients in `rows.csv`: F_b(s)=(parity(a0_b AND s),parity(a1_b AND s)). This is a direct mask-dependent construction, not a fixed two-block product of D5 maps, or a readout of three locally repairing blocks. Every one of the 175099 proper comparable mask pairs passes exactly; independent actual integer digit replay additionally verifies all 358602752 ordered sign AP orientations at radix 11, with no failures. Thus paired-family capacity at least11 for two extra bits; previous D5 one-bit product only provided10 per two bits. No claim that11 is optimal, or arbitrary full-box #160 or C4c improvement.

## Exact arithmetic interface

For each of D paired digit coordinates encode (b_i,s_i) as paired digits (t_i,3−t_i) where t_i=1+s_i if b_i=0 (inner), and t_i=3s_i if b_i=1 (outer). They lie in {0,1,2,3}; use any integer radix B>=8, so the map identifies distinct words injectively. Squared digit norm is 5D+4|b|. For strict comparable b subset t, W=b XOR t, and orientation s, the four words

 (t,s), (b,s), (b,s XOR W), (t,s XOR W)

form proper arithmetic progression in the integers, potentially decreasing. Changed coordinates traverse t_i=0,1,2,3 or reversed (and complementary digit oppositely) while unchanged coordinates constant; componentwise equality of successive differences and mixed-radix injectivity give exact proper AP. The norm pattern is ABBA with outer strictly larger than inner. The refined label (norm,F) then meets the >=3-distinct requirement precisely when at least one inner/outer auxiliary pair differs. Since F_b is sign-linear, its pair cut is F_b(W), independent of s. Therefore it is sufficient and necessary to check F_b(W) or F_t(W) nonzero for every proper comparable pair. This checks all sign orientations without an empirical generalization.

Conversely these are all proper 4APs in the complete paired digit set: For any integer AP of 4 words with digits in [0,3], every second-difference digit lies in [−6,6]. Equality modulo radix B>=8 forces its lowest digit to be zero, and inductively after division all digit second differences vanish. Thus every coordinate itself consists of four consecutive terms of an arithmetic progression within [0,3]; if nonconstant it must be 0,1,2,3 or reverse. The paired complement forces other digit opposite. The first/last (outer) masks agree, middle masks agree, outer mask contains inner, and sign pattern exactly as above. Proper AP implies some changed coordinate. So this construction repairs every proper integer 4AP in this entire **paired-digit subbox** (not the entire radix word box or interval). At D11 it has 12 norm levels ×4 auxiliary values =48 refined labels, all actually attained since every coefficient row has rank two. The subbox has 4^11 points, but occupies only a sparse structured subset of ambient interval. This is not a global h(N) coloring or density theorem.

## All-dimensional composition on paired subfamily

Partition arbitrary D=11m+r, 0<=r<11, into m blocks of size11 and one remainder. Restriction of a valid comparable-mask repair to any subset of coordinates, fixing outside mask/sign zero, preserves validity. For r in1..5 one may use the separately certified D5 one-bit construction [1] restricted; for r in6..10 use the two-bit eleven restriction. For r=0 no extra block. Concatenate each block's auxiliary label (do not compress their local outputs). Every nonempty global W changes at least one block; in that block at least one cut nonzero, so the corresponding concatenated global endpoint cut nonzero. Thus explicit paired-subbox auxiliary palette obeys

 q(D) <= 2^(2 floor(D/11) + ceil((D mod 11)/5)),

also 4^ceil(D/11) if using two bits for any nonempty remainder. Asymptotic upper ratio log2(q(D))/D <= 2/11 ≈0.181818, improving 1/5=0.2 from D5 block construction by factor10/11 (9.09% fewer bits per paired coordinate for the upper-rate construction, **not** a global coefficient or density gain). The norm+auxiliary full paired-subbox color count at most (D+1) q(D). Under larger ambient full-box or no-carry norm geometry, additional 4AP types may appear; current map is not a solution there and no transfer to sub-sqrtlog h(N) or C4c is asserted.

This construction also illustrates escaping earlier bounded mask-degree and fixed-local projection barriers: exact Boolean ANF of its 22 mask-coefficient functions has fifteen degree11 and seven degree10 (22442 nonzero monomials across all functions). Its sign degree remains one. Prior 3-local-width<=5/kernel111 obstruction [2] is unchanged; the current table is not restricted to that architecture.

## Exact evidence and reproduction

The coefficient table was found by heuristic independent-row search seeded from a prior product, exact Gaussian one-row repair, then further perturbed search; discovery process is not the proof. No use of solver-only status. `verify.py` independently enumerates all ternary coordinate states (fixed low,changed,fixed outer) and every proper comparable mask pair, checks parity cuts, full row rank and coefficient ANF degrees, and six coordinate arithmetic cases. `verify-physical.rs` directly constructs all 4194304 actual 22-digit integer words at radix11, individual digit norms and refined labels, then enumerates all 358602752 actual AP orientations, testing proper equal successive differences and at least one same-norm auxiliary pair difference. Exact i128 arithmetic, 71,303,168 bytes word/label buffers (about68 MiB), observed single-thread wall time ~0.8s excluding compile on MSI. `python replay.py` invokes both checks and compiles physical replay into temporary directory; needs standard Python and Rust only. No binary artifacts, protected source or private account paths required. Independent referee review requested; no Lean or peer-review claims. AI-assisted research and finite search/verification. No canonical changes or publication in this private research packet.

[1] D5 explicit one-bit paired repair, Dot-Erdos160-MaskLinearFive-2026-12-26 (manifest ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a, separately independently reviewed). For standalone remainder reproduction, one-bit coefficient rows in mask order 0..31 are 19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15. Restriction argument valid for any remaining r<=5.

[2] Three local independently repairing Boolean blocks of width<=5 with rank-two kernel111 overlap-compression impossibility at D11, Dot-Erdos160-OverlapThreeLocalCert-2026-12-26/sealed SHA9c25c38a18a1770673932b5081555e98fa206525cc89d67acaa03f42987a5241, independent PASS SHA38e65cc5e5589edc87c037357d85d7cbac2d431adf36a4d0c2951d8395bf997c. Direct 2048 rows here are outside that specified composition architecture.
