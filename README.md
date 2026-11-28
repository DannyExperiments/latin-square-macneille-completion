# The MacNeille completion of the Latin-square Bruhat order at order four

[![Repository verification](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/verify.yml)
[![Partial Lean check · cut witness](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/lean.yml)
[![Finite lattice replay](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/replay.yml)
[![PDF build](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/latin-square-macneille-completion/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24638413-blue)](https://doi.org/10.5281/zenodo.24638413)

What lattice do the 576 labelled Latin squares of order four generate under MacNeille completion? It has **45,348 elements**. The accompanying theorem determines exactly when this completion is distributive, across every order.

[Paper (PDF)](paper/main.pdf) · [Read the proof](proof/PROOF.md) · [Download the order-four lattice](object/order4.hex.gz) · [Original question](https://arxiv.org/html/2605.25727v1#S7)

### See where distributivity fails

![Rotating corner-rank grid showing the two distinct coordinates where X fails to lie below Y and Z](figures/guide.gif)

In the order-four witness, X misses Y at (2,2,1) and Z at (2,2,3). Every common upper bound of Y and Z still lies above X. Consequently the left side of the distributive identity contains squares 0 and 6, while the right side contains only square 0. The [worked proof](proof/PROOF.md) explains why these local failures persist at larger orders.

[Replay instructions](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY.md) · [AI disclosure](AI_DISCLOSURE.md)

Internally reviewed, not peer reviewed. The general structural description of every larger completion remains open.
