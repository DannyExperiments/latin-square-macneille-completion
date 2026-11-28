# Independent Latin-square MacNeille review

```text
labelled squares A ≤ B  ⇔  r_A ≥ r_B coordinatewise
         │
         ├── n = 4  →  principal lower cones  →  all their intersections
         │                                        │
         │                                        └── 45,348 distinct lower cuts
         │
         └── n ≥ 8  →  same four 4×4 interiors, shared Latin exterior
                                                  │
                           x ∧ (y ∨ z) = x  while  (x ∧ y) ∨ (x ∧ z) ≤ w < x
```

**High confidence.** The order-four count and explicit completion pass. The all-order distributivity threshold also passes, with orders 1–3 distributive and all later orders nondistributive. The count determines the full order-four instance of the paper's second §7 question. The higher-order result classifies distributivity. A description of all elements or ranks of the completions for general order remains outside the result.

## Source and independent count

Theorem 3.5 and its immediate Latin-square specialization use reverse entrywise rank order, with $r_A(i,j,k)$ counting symbols at most $k$ in the northwest $i×j$ block. Section 5 states that the corner-sum lattice is the actual completion at order three and gives 35 elements. Theorem 5.2 separates it from the completion for all $n≥4$. That theorem does not decide distributivity of the true completion. The 62,858 count in §7 is for ambient order-four corner-sum hypermatrices. [Carnevale–O’Brien, Theorem 3.5, §§5 and 7](https://arxiv.org/html/2605.25727v1).

Every MacNeille lower cut is the set of common lower bounds of some selected squares, hence an intersection of their principal lower cones. The empty selection gives the full set. I independently generated labelled squares by placing cells in row-major order with forbidden symbol masks on both axes. From direct prefix counts I built both order incidence directions. I derived the necessary generating columns by computing the meet of all strict upper squares and used a Close-by-One traversal of column intersections with the lectic canonicity test. The traversal checked each output for repetition. Order three gave 12 squares, 52 comparable ordered pairs including equality, and 35 cuts. Order four gave 576 squares, 42,729 comparable ordered pairs including equality, 129 necessary principal lower cones and **45,348 cuts**. The order-four canonical hex list equals the decompressed supplied file byte for byte. Its SHA-256 is `27daedf792092eb4f0a612cb12fd22dcfd134c2556b9bca8b8abca7439ef4908`. [Independent replay source](latin-independent-cbo.py).

The auxiliary ambient-threshold method is also sound. The pointwise maximum of a nonempty family of feasible thresholds is feasible by Theorem 3.11, and imposing its rank lower bound is equivalent to imposing the family's rank bounds simultaneously. The smallest threshold numerically gives the full cut. [Source, Theorem 3.11](https://arxiv.org/html/2605.25727v1).

## Distributivity reduction

For the order-four witnesses, $r_X≥\min(r_Y,r_Z)$ places $X$ below every common upper bound of $Y,Z$. The principal lower cut of $X$ comprises precisely $W,X$, with $W≤Y,Z$ and $X\nleq Y,Z$; this can also be read directly from the order incidence. For $n≥8$, the outside symbols number at least four, so four distinct cyclic shifts fill the rest of the first four rows without column repetition. All four rectangles have the same occupied symbol sets per column. Their common regular availability graph has perfect matchings by Hall, giving a single common exterior for all four. The ranks agree whenever $i$, $j$, or $k≥4$, since every such block contribution includes full rows, full columns, or all four inside symbols. If $S≤X$, the $(4,4,4)$ count forces a Latin order-four northwest block. If $S$ also lies below $Y$ or $Z$, that block must be $W$. Outside the small rank box, $S≤X$ already forces domination of $r_W$. This proves the strict inequality in the diagram.

The orders 5–7 use local prefix certificates. I replayed the supplied prefix test and checked the sufficiency argument: first-row ranks force identity, and only the displayed deficiencies in row cutoffs two or three need checking for $S≤W$. Every full Latin square in either intersection contributes one of the tested prefixes. The two admissible prefix counts at orders 5, 6 and 7 are respectively ((0,3),(9,2),(1,0)), with every retained prefix clearing all deficiencies. Orders 1 and 2 give chains directly, and the established order-three completion is distributive by Theorems 3.11–3.12. [Source paper](https://arxiv.org/html/2605.25727v1).

An exact count and subject search found no prior general result or order-four calculation. This limited search does not establish priority.
