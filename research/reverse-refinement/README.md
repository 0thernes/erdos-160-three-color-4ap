# Reverse refinement development

The reviewed [source proof](source/README.md) gives exact finite optimization of 3AP-free color refinement to good 4AP colorings by classwise chromatic costs of selected pair-transversal graphs. It has conditional LLL and sparse odd-residue direction bounds, a growing-incidence/two-label counterexample, and exact universal-filter obstruction. No sub-square-root-log coloring or overhead has been established.

Two previously published absorbed palettes (139 and 265 colors) exhibit exactly 1,160 and 5,925 reverse defects. The changed-support marker reduces them to 17 and 103. The selected graph and positive labels plus marker zero produce exact finite good4 refinements 255 and 585, worse than prior original good4 139/265. No finite optimum for these large maps is asserted. [Independent review](independent-review/README.md) verifies the exact source scope and complete 46,145,493 and 727,045,376 ordinary 4AP scans. The paired hypergraph criterion is exact for a fixed initial coloring only. No global h(N) or 4c improvement, Lean, release, DOI or priority.

Original source and review manifests/bytes preserved exactly; four input arrays match the previously public absorption packet byte-for-byte. Run python replay.py with rustc for independent finite reproduction; compile only temporary verifiers, no solver/network/Lean.
