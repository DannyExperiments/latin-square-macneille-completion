---
title: "The first exceptional MacNeille completion of the Latin-square Bruhat order"
date: "29 November 2026"
---

**Result.** At order four the Dedekind–MacNeille completion in Carnevale and O’Brien’s second question in §7 has 45,348 elements. This note gives the complete finite lattice, including its order, its operations, and data for reconstructing every element. It is nondistributive. The closing section extends the distributivity result to higher orders.

### The finite object

Fix the authors’ labelled order. For a Latin square $A$ on $1,\ldots,n$, let $r_A(i,j,k)$ count entries at most $k$ among the first $i$ rows and $j$ columns. By their Theorem 3.5, $A\le B$ exactly when $r_A\ge r_B$ entrywise. All row, column and symbol labels matter. Coordinates on a boundary face have the same value for all squares.

List the order-four squares lexicographically by their row-major strings and number them starting at zero. A mask has bit $s$ set exactly when the square of index $s$ belongs to that subset. The file `object/order4.hex.gz` lists the 45,348 masks of the completion in increasing numerical order. Decompress it as lower-case hexadecimal integers, one per line. For a subset $T$ of Latin squares let $T^u$ be its common upper bounds and $T^l$ its common lower bounds, in the Latin-square poset. The operations on the supplied masks are
$$D\le E\iff D\subseteq E,\qquad D\wedge E=D\cap E,\qquad D\vee E=(D\cup E)^{ul}.$$
A Latin square $s$ embeds as its principal lower set $I_s=\{t:t\le s\}$. Thus the data specify comparisons, operations, and the embedding of the original poset.

### Why the list is complete

The classical MacNeille completion is the system of fixed sets $D=D^{ul}$. These are exactly the intersections of families of principal lower sets. Indeed $D^{ul}=\bigcap_{s\in D^u} I_s$, and any such intersection is fixed because each of the chosen $s$ is an upper bound. The empty intersection is the full set. This description is classical; the explicit Latin-square lattice computed below is the contribution.

Start with the full mask. Process each $I_s$ once, adjoining each current mask intersected with $I_s$. After $j$ generators, the family consists of all intersections of subsets of those $j$ generators by induction on $j$. The square generator appends every permutation that repeats no entry in a previous row in the same column. This constructs each labelled Latin square exactly once. Comparing the integer corner ranks therefore determines every generator from the definition.

A second calculation uses the paper’s 62,858 feasible order-four corner arrays as rank thresholds. For each array $c$ take $D_c=\{s:r_s\ge c\}$ and close it by $ul$. Every lower cut is reached: for a nonempty family of chosen upper bounds take the pointwise maximum of their ranks. This is a feasible threshold, since maxima preserve all the edge inequalities and fixed boundary values. The numerical minimum feasible array supplies the full mask when the family is empty. The computation found 54,103 distinct raw masks and 45,348 distinct closed masks. The two methods agree on the complete list.

| Order | Labelled squares | Comparable ordered pairs including equality | Completion elements |
|---:|---:|---:|---:|
| 3 | 12 | 52 | 35 |
| 4 | 576 | 42,729 | 45,348 |

The 35-element control agrees with the authors’ independent calculation in §5. The SHA-256 of the order-four uncompressed canonical text is `27daedf792092eb4f0a612cb12fd22dcfd134c2556b9bca8b8abca7439ef4908`. The verification code checks set equality directly.

### A smaller representation

There are 129 join-irreducibles and 129 meet-irreducibles in this completion. The file `object/reduced-context.json` gives their indices in the Latin list and their incidence matrix. A bit in a column records whether a given join-irreducible lies below the corresponding meet-irreducible. The whole lattice can also be recovered from that matrix by taking all intersections of its columns, including the full set.

To justify the reduction, every cut is a join of embedded Latin squares and a meet of embedded Latin squares. In a finite lattice, a join-irreducible must then be an embedded square $s$. Its strict Latin predecessors generate every strict lattice predecessor by joins. Consequently $s$ is join-irreducible exactly when the join of the strict Latin predecessors is strictly below $s$. This is equivalent to their common upper bounds being different from the upper cone of $s$. The test for a meet-irreducible is dual. Every element of a finite lattice is determined by the join-irreducibles below it, and is a meet of meet-irreducibles. This proves the assertion about column intersections. Rebuilding the full masks from this smaller representation gives the same digest.

### A distributive identity that fails

Let $W,X,Y,Z$ be the following order-four squares. Slashes separate rows.

| Square | Entries |
|---|---|
| $W$ | 1234 / 2143 / 3412 / 4321 |
| $X$ | 1234 / 2413 / 3142 / 4321 |
| $Y$ | 1234 / 4123 / 3412 / 2341 |
| $Z$ | 1234 / 2341 / 3412 / 4123 |

Write $x,y,z,w$ for their principal cuts. Direct rank comparison shows that $r_X<r_Y$ only at $(2,2,1)$ and $r_X<r_Z$ only at $(2,2,3)$, where these inequalities mean strict comparison in that coordinate. Thus $r_X\ge\min(r_Y,r_Z)$ entrywise and $X$ lies below every common upper bound of $Y,Z$. Hence $x\subseteq y\vee z$. The squares below $X$ are exactly $W,X$. Indeed dominance forces the first row 1234 and last row 4321. The former maximizes first-row prefix counts. The last row minimizes its own prefix counts, which are subtracted from the fixed full-column totals to obtain the ranks at row three. The $(2,1,2)$ count forces the second row to start in 2; columns one and four both leave only 2 and 3 for the middle rows, so this row ends in 3. The two choices for its middle entries yield exactly the displayed $W$ and $X$, and both pass the rank test. Direct comparison gives $W\le Y,Z$, while $X$ lies below neither. Consequently $x\cap y=x\cap z=w$, whereas $x\cap(y\vee z)=x\ne w$. This is an explicit failure of the distributive law.

### Extension to all orders at least eight

For $n\ge8$ put any of the four displayed squares in the upper-left $4\times4$ block. In the remaining columns of the first four rows place cyclic shifts by $0,1,2,3$ of the $n-4$ outside symbols. Each column has distinct entries. Extend the four-row Latin rectangle row by row: after $t$ rows the availability graph between columns and symbols is $(n-t)$-regular on both sides. Hall’s theorem gives a perfect matching, furnishing the next row. The symbol sets in every column of the first four rows agree among the four witnesses. Hence all extensions can use the same exterior.

The extended ranks coincide outside $1\le i,j,k\le3$, where any varying block contribution contains full rows, full columns or all symbols. Inside that box they reproduce the small ranks. Thus the $X$ square still lies below every common upper bound of $Y,Z$ and fails to lie below $W$. Any Latin square $S\le X$ fills its first $4\times4$ block with symbols at most four because $r_S(4,4,4)=16$. Its block must be an order-four Latin square. If $S$ also lies below $Y$ or $Z$, its block lies below both corresponding small squares, so is $W$. Outside the varying box $S$ already dominates the common exterior ranks. Hence $S\le W$. These relations give the same failure of distributivity as at order four. This argument proves a property of the completions in these orders without enumerating them.

### Orders five through seven and the distributivity threshold

**Corollary.** The Dedekind–MacNeille completion of the labelled Latin-square Bruhat order is distributive exactly for orders one, two, and three.

Here are certificates for the three intervening orders; this corollary developed from the finite counterexample after the order-four target was registered. The two smaller orders give trivial chains, and the authors verified the identification with the distributive corner-sum lattice at order three. The preceding two sections prove failure at four and at all orders at least eight.

Order 5, with $Z$ as the bound $W$.

```text
X  12345/21453/45231/34512/53124
Y  12345/31452/24531/45213/53124
Z  12345/41253/35412/24531/53124
```

Order 6, with $Y$ as the bound $W$.

```text
X  123456/245361/314625/436512/561234/652143
Y  123456/234561/416325/345612/561234/652143
Z  123456/416325/234561/345612/561234/652143
```

Order 7, with $Y$ as the bound $W$.

```text
X  1234567/2413675/3142756/4567123/5376214/6725341/7651432
Y  1234567/2143675/3412756/4567123/5376214/6725341/7651432
Z  1234567/2413756/3142675/4567123/5376214/6725341/7651432
```

In each row all four are Latin squares and $r_X\ge\min(r_Y,r_Z)$. Thus the principal cut $x$ lies in $y\vee z$ in the sense of inclusion. In each case $X\nleq W$, and the only coordinates where $r_X<r_W$ are as follows.

- Order five: $(3,4,1)$.
- Order six: $(2,2,3),(2,3,3),(2,3,4)$.
- Order seven: $(2,2,1),(2,2,2),(2,2,3)$.

It suffices to verify that each square below $X,Y$ and each below $X,Z$ is below $W$. Only the listed coordinates need tests, because $r_S\ge r_X$ elsewhere already suffices. The first row of $S$ must be the identity: at each $(1,j,j)$ its rank must reach the maximal value $j$. Enumerate permutations $p,q$ of $1,\ldots,n$ for rows two and three, discarding any repeated symbol in a column of the three-row prefix. For each choice of $V$ equal to $Y$ or $Z$, retain only prefixes dominating $\max(r_X,r_V)$ at row cutoffs two and three for all column and symbol cutoffs. The numbers of retained three-row prefixes for these two comparisons are respectively $(0,3)$, $(9,2)$, and $(1,0)$. Every retained prefix dominates $r_W$ on all deficient coordinates. The program in `verification/verify_small_witnesses.py` reproduces each comparison from the displayed rows. Every actual Latin square below the two witnesses has one of these prefixes, so the enumeration suffices whether or not a retained prefix extends to a full Latin square.

Both $x\cap y$ and $x\cap z$ are therefore included in the cut $w$. Their join is included in $w$ as well. But $x\cap(y\vee z)=x$ contains $X$, which is absent from $w$. This proves the strict distributive failure and closes the three remaining orders. The general problem of describing every element in each larger completion remains open in the sources reviewed.

### Sources

- Angela Carnevale and Cian O’Brien, *A Bruhat order for Latin squares and alternating sign hypermatrices* (2026), Theorems 3.5 and 5.2, §§5 and 7. [Original preprint](https://arxiv.org/abs/2605.25727).
- H. M. MacNeille, *Partially ordered sets*, Transactions of the American Mathematical Society 42 (1937), 416–460. The lower/upper bound construction is classical.
- D. I. Ignatov, *Computation of the Dedekind–MacNeille Completion for the Bruhat Order of the Weyl Group W(B6) with Concept Lattices*, a computational precedent for a different ordered set. [Journal article](https://doi.org/10.1134/S1995080226618394).
- R. Fernandes, H. F. da Cruz and D. Salomão, *Latin Squares and their Bruhat Order*. The order defined there uses different data. [Journal article](https://doi.org/10.55016/ojs/cdm.v15i1.62708).
