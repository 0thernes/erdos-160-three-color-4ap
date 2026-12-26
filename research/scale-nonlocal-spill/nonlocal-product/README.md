# Exact nonlocal product quotients
Private additive research packet. Analytic abstract guarantee obstruction, exact positive-step 24-state and independent signed residual 9-state arithmetic automata. All 52,326 D2 and 17,003,196 D3 pairs, ordinary and cyclic; both complete missing-pair and conflict tables agree. Ordinary exact source-atom quotient optima322 and5713. Cyclic optima324 and5830; only latter is a new valid cyclic nonlocal block, h((127^3)^L)?5830^L and all-N fixed-power upper. Not a global record or 4c improvement.

Replay (Rust compiled with -O; no solver discovery required):
- quotient.rs source-product.txt quotient-witness.txt (direct D2 original+output); verify-full.rs quotient-witness.txt (independent full and role path).
- carry-automaton.rs digit-map.txt missing-D2.csv missing-D3.csv (ordinary pair census).
- conflicts.rs digit-map.txt missing-D3.csv 3 conflicts-D3.csv (ordinary 4-label conflicts).
- residual-automaton.rs digit-map.txt missing-D2.csv missing-D3.csv conflicts-D3.csv (independent exact ordinary replay).
- cyclic-carry-automaton.rs digit-map.txt cyclic-missing-D2-positive.csv cyclic-missing-D3-positive.csv (compare cyclic lists).
- cyclic-conflicts.rs digit-map.txt cyclic-missing-D3.csv 3 cyclic-conflicts-D3.csv.
- cyclic-residual-verify.rs digit-map.txt cyclic-missing-D2.csv cyclic-missing-D3.csv cyclic-conflicts-D3.csv (independent exact cyclic replay).
- Python 3.12 verify-certificate.py independently checks triangle-free graphs, full compatible119 selection, seven-node exact upper tree of four component-bound leaves, cyclic matching2, D2 direct agreement and explicit wrap blockers, and generates exact quotient label maps.

Source digit-map.json byte copy of scale-link packet new-gadget.json SHA858c5964b90543b1bc60e7ba8bd50835aa2d6c47777bedad1198afc1985db473; source-product.txt SHA ccfc0cdb62dc950173ec05269937a05467e78991e25f4ea02305567e30a34840. Source manifest c38c17ba6c2fb52bf0692983672e776e5e85845bbdaa71a6e250f8c9b99c52ba. Exact all APs D3 by proven arithmetic automata, not direct full integer enumeration. No Lean; no new official review. All files in SHA256SUMS are own proof/witness/check sources, no binaries or optimization discovery scripts.
