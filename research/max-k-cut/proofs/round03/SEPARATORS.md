# Matching two-vertex separators at nine and ten

Use the witness order, reflected type-two convention and fixed tables of the embedded checkpoint review/PARTITIONS.md and ../round02/PARTITIONS.md. Every ordinary global is incident in at most one graph and can be privatized there. Keep one table on the whole component and one consistent choice of witnesses at a shared vertex. A partition is a joint random assignment of r map indices, independent of the sampled row and its symmetry. Apply a uniform common permutation of the indices.

For edge xy, the uncut mass after the permutation is pS+(1−p)T, where p is the same-index probability. With C=δ+h·agreements, the cap c(x,y) on p is one if S≤C and (C−T)/(S−T) otherwise. The previous checks give T≤C. Here (δ,h)=(36,1080) at nine and (114,4092) at ten. These are the two-map tables at both scales and the three-map table at nine. Their underlying cut ratios remain 90/91 and 2046/2065 in the covered classes.

## Exact composition

For a finite piece with terminals a,b, take all attainable probabilities of equality on a,b. This is an empty set or a closed interval. Indeed one projects a finite probability simplex cut out by the edge inequalities. Extremes for rational caps are rational by solving linear systems on faces. Symmetrize any feasible law by a uniform label permutation. Its terminal law has probability p/r on each equal pair and (1−p)/(r(r−1)) on each ordered unequal pair.

Two otherwise disjoint pieces with those same terminals compose in parallel exactly by **intersecting** their intervals. Choose a common p, sample a terminal pair, then sample each piece conditionally on those labels. Null conditioning events can be ignored. Conversely any joint distribution restricts to both. A literal terminal edge simply intersects with [0,c]. A tree of pieces needs a consistent joint law for all its incident separators in each piece. It is insufficient to optimize several incident marginals separately.

There is also an exact series rule. Join pieces (a,b) and (b,c) with no other overlap. For attainable probabilities x,y at the two pieces the probability z at (a,c) has range

    r = 2     |x+y−1| ≤ z ≤ 1−|x−y|
    r ≥ 3     max(0,x+y−1) ≤ z ≤ 1−|x−y|.

To see this, sample b uniformly. Couple the events a=b and c=b with intersection t from max(0,x+y−1) to min(x,y). Both events force equality, exactly one forces inequality. If neither occurs, binary labels force equality, while with at least three labels the two remaining labels can coincide or differ with any chosen probability. Use uniform choices among the permitted indices and complete the two pieces conditionally. This gives the displayed extrema and convexity fills the interval. For interval inputs minimize the lower bound and maximize the upper bound on their rectangle. In the binary case the lower endpoint is the distance of 1 to the interval of sums. In the other case it is the positive part of the sum of the lower endpoints less one. The upper endpoint in both cases is one minus the distance between the two input intervals. Starting from an edge interval [0,c], the rules decide any given two-terminal series-parallel decomposition. They also accept arbitrary pieces with known terminal intervals.

## Explicit extremal pieces

Number the vertices 0 through 2r, with terminals 0,1. Piece A is a clique on 0 through r with the terminal edge omitted. Let s be the sum of its edge caps. Its exact interval is [max(0,1−s),1]. Distinct terminals force a collision on some edge by the pigeonhole principle. Equal terminals admit a proper coloring. When terminals are distinct any one edge can be the sole collision by merging its endpoints in the clique. Mix the latter assignments up to the individual caps, and fill with the proper one.

Piece B consists of a clique on r+1 through 2r. Attach vertex r+1 to terminal 0 and the other clique vertices to terminal 1. Let u be the sum of these edge caps including the clique. Its interval is [0,min(1,u)]. Identifying the terminals creates an (r+1)-clique, and each of its edges can be the only collision. Distinct terminals permit a proper coloring. The same mixing argument is exact.

The following pairs use the displayed words in vertex order. L is A's lower endpoint and U is B's upper endpoint. Numbers are floors in millionths. The exact fractions are stored in certificates/parts. The verifier recomputes them directly by injecting the extra digits and permuting positions. It also exhausts the small labelings to check all the coloring claims.

| k | r | Words | L | U | Result |
|---|---|---|---:|---:|---|
| 9 | 2 | 867 357 413 254 162 | 669135 | 317903 | disjoint |
| 9 | 2 | 143 342 187 231 814 | 334133 | 667892 | interior overlap |
| 9 | 3 | 080 280 126 437 574 003 328 | 666407 | 326641 | disjoint |
| 9 | 3 | 227 132 326 801 624 758 486 | 333178 | 667161 | interior overlap |
| 10 | 2 | 552 800 255 007 040 | 645809 | 315853 | disjoint |
| 10 | 2 | 471 195 396 762 212 | 332324 | 665981 | interior overlap |

In each overlap, choosing probability 1/2 works while no deterministic equality status works. In each disjoint example both pieces are individually feasible. Three more examples in glue*.json have the extreme endpoints L=1,U=0. These separations concern this fixed comparison method. They do not exclude a different table, a row-dependent scheme, different witnesses or the underlying gadget inequality.
