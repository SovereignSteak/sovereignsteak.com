# A smaller ratio for Ni’s three-type MAX-k-CUT gadget criterion at every k ≥ 10

## Scope

This construction applies to the criterion of Theorem 4.1 in Ziang Ni, [*Improved NP-Hardness of Approximation for Max-3-Cut and for Max-k-Cut with Small k*, arXiv:2611.01402v1](https://arxiv.org/html/2611.01402v1#S4). It improves on the specific Section 5 family for every integer k ≥ 10. A comparison with the strongest available inapproximability results requires a separate literature check.

Write L = k − 3. Let p₁,p₂,p₃ denote the primaries, and let Z be the L named reference vertices with canonical colors 3 through k−1. The other three named reference vertices have no incident edges. The source predicates are the three equations on {0,1,2}³ with sum t modulo 3 for t = 0,1,2. For type t, V_t(x,y) is the maximum cut weight over all auxiliary colorings extending the primary and reference colors (x,y). C_t is the minimum V_t on the nine satisfying primary inputs at canonical reference colors. D is their sum, and B is the maximum of the sum of the three V_t at a common unrestricted boundary.

**Proposition.** A family in this criterion has

$$
D=W=57k^2+741k-720,\qquad B=W-114,\qquad
\rho=1-\frac{114}{57k^2+741k-720}.
$$

Every local satisfying input has an extension that cuts all edges in its gadget. The source theorem still has a completeness loss. This does not by itself yield a hardness result on exactly k-colorable input graphs.

## Construction

All type-specific auxiliary sets are private. Use the following three graphs.

- **Type 0.** Use Ni’s E gadget from Section 3, with six auxiliaries and 18 edges. Add every auxiliary-to-Z edge. Give all these edges weight 57. Add all primary-to-Z edges and all edges inside Z with weight 114.
- **Type 1.** Use the graph T below, on three primaries, 19 auxiliaries, and Z.
- **Type 2.** Use a single auxiliary q joined to all three primaries and all of Z by edges of weight 62.

The weight of T is 804 + 394L. Altogether

$$
W=57(18+6L) + 114\left(3L+\binom L2\right) + (804+394L) + 62k.
$$

The graph T is specified using words of length three in 0,1,2 as vertex labels. The words 001, 010, and 100 denote the three ordered primaries. All other words appearing in the tables denote auxiliary vertices. For every listed core edge include its full orbit under simultaneous permutations of the three positions, using each resulting undirected edge once. In the second table, take the orbit of each vertex and join every resulting vertex to each element of Z at the indicated weight per edge.

| Endpoint | Endpoint | Edge weight |
|---|---|---:|
| 001 | 110 | 36 |
| 001 | 112 | 3 |
| 001 | 120 | 27 |
| 001 | 122 | 3 |
| 001 | 220 | 24 |
| 001 | 222 | 4 |
| 011 | 102 | 15 |
| 011 | 122 | 6 |
| 011 | 202 | 12 |
| 011 | 222 | 12 |
| 012 | 120 | 9 |
| 012 | 121 | 3 |
| 012 | 220 | 12 |
| 012 | 221 | 9 |
| 022 | 211 | 3 |

| Vertex | Weight to each member of Z |
|---|---:|
| 222 | 16 |
| 011 | 36 |
| 022 | 24 |
| 112 | 3 |
| 122 | 9 |
| 012 | 27 |

The orbits give 69 core edges and 19 distinct auxiliary labels. The simultaneous coordinate action on the primary words realizes every permutation of the three primaries. Thus T is fully primary-symmetric. Ni’s E is primary-symmetric as well, which the checker also verifies by graph automorphisms. The other edges preserve this symmetry.

## Exact evaluation

If any two members of Z receive the same color, or any primary matches a member of Z, at least 114 weight is uncut in type 0 alone. Otherwise Z occupies L different colors, leaving three ordinary colors for the primaries. Up to primary permutations and color relabeling there are three cases, denoted A (000), B′ (001), C (012).

For each auxiliary of E or T, replace its color by one of four states. Three are the ordinary colors. The fourth is a private escape state representing any color used in Z. Charge this state the weight of one incident edge to Z and disregard all of its core conflicts, including those with another escaping vertex. This is a relaxation of the minimum uncut weight, since a vertex taking a color used in Z must incur the stated cost. Conversely, restricting auxiliaries to the three ordinary colors gives an upper bound on the minimum. The two short calculations agree in all cases.

| Primary pattern | E before scaling | T | q star | Total uncut |
|---|---:|---:|---:|---:|
| A | 0 | 114 | 0 | 114 |
| B′ | 2 | 0 | 0 | 114 |
| C | 0 | 52 | 62 | 114 |

The q star has zero loss if one of the ordinary colors is absent. When all three are used, its neighbors use all k colors exactly once and the loss is 62.

The verifier computes the first two columns exactly using integer variable elimination. Each edge gives a unary or binary cost table after the boundary is pinned. To eliminate a vertex, sum its incident cost tables and minimize over its state, retaining the resulting function on the remaining neighbors. Other costs are independent of the eliminated variable, so the operation preserves the global minimum. The largest neighborhood when eliminating T has size eight. Both state domains and all three primary patterns are checked separately.

C₀ equals the total type-zero weight because the satisfying patterns are A and C. In type 1, exactly two primaries have the same color. A witness coloring of T is projection to a single word coordinate followed by a relabeling of the three ordinary colors. The primaries then have the prescribed B′ pattern, and each core edge has different digits in all three positions. For type 2, q takes the absent ordinary color. Thus D = W. The table and the 114-weight collision edges give B ≤ W−114, and the table also witnesses attainment. This proves the proposition for every k ≥ 3.

## Improvement

Ni’s Section 5 family has ratio 1−2/G with G = 29+18L+3 binom(L,2). Comparing the two ratios reduces to positivity of 57G−W. The identity

$$
2(57G-W)=57(k-10)^2+513(k-10)+72
$$

proves strict improvement for every integer k ≥ 10. At k=10, G=218, W=12390, and

$$
\frac{108}{109}-\frac{2046}{2065}=\frac6{225085}>0.
$$

For each fixed k the primary-swap symmetry required by Ni’s Theorem 4.1 holds, so the theorem’s usual epsilon slack can be applied. Optimality of this new family is open in this analysis.

## Checking

Run `python3 -S -B check_family.py`. This requires only the Python standard library. The finite graph data and the checker are self-contained. The proof relies on the finite uncut table and the elementary reductions above. An optimization program’s success status plays no role.

The family was found through AI-assisted linear programming on ternary columns. In type 1, the three primary patterns with one minority symbol give three witness positions. Candidate columns recorded the assigned ternary color in each position. A search over nonnegative edge orbits and approximate separation over possible auxiliary colorings produced a tentative weighted graph. Rational reconstruction and the exact color elimination above removed the need for any assumptions about pricing completeness or solver optimality.
