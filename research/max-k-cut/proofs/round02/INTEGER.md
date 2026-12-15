# The exceptional canonical shortfall is impossible

Assume nonnegative integer weights, D≤238 and 119B<117D. The checkpoint leaves (D,B)=(178,175) or (237,233). Both are still open. **In either case all 27 canonical boundaries have joint value B.** Below are also new attachment and size restrictions. These results need no swap hypothesis.

## Signed edge surpluses

Use the notation of checkpoint high/K7_NEXT_RETURN/PROOF.md §§1–3. At seven colors Q=2142, D is the sum of the three canonical minima and B the joint maximum over all common boundaries. Let Z and P be the total weights of type-zero edges from private vertices to extras and to primaries respectively. Let O be the weight of edges joining two different ordinary globals, summed over all three graphs. Let Δ(x) be B less the summed optimized value at the canonical ternary input x, with the globals set by name. Put S equal to the sum of Δ over the eighteen inputs with exactly two equal digits.

For each pair of tables the following single inequality holds, also with arbitrary nonnegative real edge weights.

    2142 B ≥ q D + m S + z Z + p P + o O.                              (5)

All five coefficients are computed together for that pair. Coefficients z,p,o may have either sign. The new step is to retain the actual signed minima on these classes and combine separate necessary inequalities by branching on integer weights.

Here is the derivation. Draw the common boundary using the tables of mass 2142, align output colors even when labels collide, then use the certified recolorings of canonical optima. Boundary optimization leaves nonnegative slack including at least mS, since m is the common mass on each of the eighteen patterns. Canonical allocations are nonnegative of total q per type, giving the qD term. On each edge compare the mass cutting it against the allocated mass cutting it in the witnesses. Apply the table transfers, which cancel between scopes at the very same input and endpoint comparison. As in the original proof, the type-one table is reflected for type two.

* Private pairs have nonnegative corrected surplus in every local orbit. Equal local words give zero on both sides with no pair transfer.
* Fixed pairs are checked after the group average. For the ordinary-ordinary block retain o, the average surplus over the three unordered edges. It agrees across the tables. All other fixed-pair averages are nonnegative.
* For each scope and each fixed slot, minimize its corrected surplus to a private word after averaging over the stabilizer. A physical attachment sees the slots of its block uniformly. Average these minima over the block, then sum over scopes. The lower bound is valid even when different minima cannot be reached simultaneously. For type zero retain the resulting z for extras and p for primaries. All other block minima must be nonnegative.

The code in proof/charged.py adapts the restricted-growth calculation of checkpoint proof/review.py. It checks every local orbit, both laws, weights, transfers and normalizations. An independent orbit traversal in proof/folded.py adapted from checkpoint proof/fold.py recomputes and matches the exact five coefficients and the other unary minima used. Both use arbitrary-precision integers and fractions. The allocation ceiling is Q here since any losses on marked edge classes are paid explicitly. An allocation total above 2106 alone gives no unrestricted improvement.

## Exact disjunction

The checkpoint saturation certificate proves S=0 at 237. At 178 there can be at most one unit of shortfall, and only at a two-equal input. Suppose S=1. In the following rows evaluate the right side of (5) less 2142·175. Each tested corner gives a strictly positive lower bound throughout the indicated range by the checked signs. The margins shown are rounded down.

| Table pair | Range excluded | Margin at least |
|---|---|---:|
| tr26 | Z≤26 | 0.287067 |
| rev28 | Z≥28 | 0.862328 |
| exz27o0 | Z=27, O=0 | 3.265011 |
| exz27p13 | Z=27, P≤13 | 11.423599 |
| exz27p14o1 | Z=27, P≥14, O≥1 | 1.547393 |

In a row with an unspecified variable its coefficient is nonnegative. The cases exhaust nonnegative integer Z,P,O. In particular no certificates' slack budgets are added. This eliminates the shortfall.

For arbitrary real weights ch14 gives (q−2106)/(−z)>0.0816 with z<0 and p,o nonnegative. Thus any strict improvement requires **Z>0.0816D**. With Z=0, the table zero even gives 2142B≥2106.55D. For the two integer pairs ch18 gives Z>18.47 and Z>27.31 respectively, so Z≥19 and Z≥28. The table ch12 retains an earlier intermediate bound.

## Active vertices

Use the connected combined graph of checkpoint review/integer/INTEGER_CUT_NOTE.md, with parallel weights aggregated and no isolated vertices. Its maximum seven-cut is B. Let n be its order, W total weight, t=W−B and E=2W−7n. We use the checkpoint deletion conclusions that every nontrivial cut has weight at least seven and W+n≤floor(4B/3). In particular t≥D−B≥3. Call a vertex low if it has weighted degree seven.

Partition the graph into batches. Start a batch at a vertex of maximum current degree d. Delete it, then repeatedly delete any vertex of remaining degree at most six until none is available. Start another batch until exhausted. In the graph at the start of a batch all degrees are at least seven. Write s for the number of batches, C for the total weight between batches, U for the sum over vertices of their degrees at the start of their own batch minus seven per vertex. Then

    E = C + U,    U ≥ d_max−7,    U ≥ 7(t−s).

Indeed each cross edge loses one incidence in this sum and each internal edge keeps both. Greedy reverse coloring loses nothing except at the first vertex of each batch, where it loses at most floor(d/7)≤1+(d−7)/7. For s≥2, C≥ceil(7s/2) by the original cut lower bound on each batch. For s=1 use U≥7(t−1). In both cases 2E≥7t. The original maximum degree is at least eight since an all-low connected graph gives only one batch and at most one loss.

Move each type-exclusive active global into its type as a private vertex and leave an isolated named replacement. B is unchanged and D cannot decrease. For either integer candidate any increase of D by at least one contradicts the checkpoint unrestricted rational bound with the same B. Thus all the necessary conditions apply after this operation. The active combined graph is unchanged up to renaming. The signed-law test requires all three primaries and at least two remaining ordinary names. Write e for the number of remaining active extras, each used in at least two graphs. The lower bounds on Z force 1≤e≤4. Some such extra has degree at least 1+ceil(Z/e), including at least one unit outside graph zero. The original private count is bounded above by n−5−e.

The loop in proof/count.py enumerates these necessary integer inequalities. At 175 the only rows with n≥49 have n=49 and (W,s,E) equal to (178,3,13) or (179,4,15). Here is the additional exclusion used in that loop.

* In both rows U≤2. If the remainder after the first batch is seven-regular, each of its connected components is exactly one further batch. They have no edges to each other. Each sends at least seven units to the first batch, implying E≥7(s−1)+1, impossible.
* Otherwise the second batch contributes at least one to U. This excludes the second row since C≥14 there. In the first row both initial maxima must be eight, with exactly one degree-eight vertex removed in batch one. This conclusion holds for every choice of the first degree-eight root. The original graph has thirteen degree-eight vertices and the rest low.
* Each low component has at least two distinct high neighbors. With only one, its cut and that of the remaining vertices outside the component and its neighbor would both weigh at least seven at that same degree-eight neighbor. If one high vertex has at least two units to a low component, start at a different high neighbor. The whole low component peels by connectivity, then the former high vertex also peels, a contradiction. Thus each incidence between a high vertex and a low component has weight at most one.
* Start at a high vertex touching a low component. Batch one consists of this vertex and all incident low components. Its cut weighs at least 8+7−2=13, as every absorbed component adds at least 7−2. The other two cuts each weigh at least seven, forcing C≥14>13.

Hence at (178,175) there are at most **48 active and 42 private** vertices. At (237,233) the respective limits are **65 and 58**. These are upper bounds, with no assertion of attainability.
