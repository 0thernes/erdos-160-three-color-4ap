# Reflection-syndrome obstacle
This source-bound private research packet proves exact reflected four-term arithmetic progression (4AP) obstructions for compressed digit-score representations of Erdős 160. It does not claim a new global bound on h(N), a chromatic lower bound, or improvement on Tao 4c.

- Actual registered digit stamp remains constant on even offsets about a center, with R+1 >= q/960 for odd q>=1025.
- Any two-coordinate permutation-invariant coloring fails by the reflected four-point line (0,3),(1,2),(2,1),(3,0).
- Arbitrary joint abelian-group-valued quadratic forms (including linear and cross-coordinate forms): the actual antisymmetric difference map on [0,R]^D must be injective. Exact raw norm plus finite group repair requires at least (R+1)^D/(DR+1) distinct repair difference values. This includes composite torsion. It constrains the intermediate score space, not a later arbitrary merge.
- General position-specific separable lookup scores: both inner and outer difference subset signatures plus count must be jointly injective, giving (D+1)|G|^2>=2^D for finite target G.
- Arbitrary higher-order nonseparable scores and dense low-color quotients remain open. The exact collision gate is at most one equal-color pair among the six pairs of any actual 4AP.

Replay with Python 3.12: python verify.py. Compare parsed output with result.json. The general proofs are analytical, not formal Lean; no independent fresh kernel verification for this packet. PDF generated with Tectonic. Prior degree/degeneracy work is not repeated or extended to arbitrary chromatic lower bounds.
