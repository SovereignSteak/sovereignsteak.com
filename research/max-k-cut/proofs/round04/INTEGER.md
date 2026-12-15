# Integer exclusion at seven colors

## Theorem

In the finite three-graph, single-primary formulation with seven colors and nonnegative integer edge weights, every instance of actual D at most 295 satisfies **119B ≥ 117D**. At the cap 238 the minimum ratio is exactly 117/119, attained by the inherited example with D=238 and B=234. The lower bound uses no swap hypothesis. Here “actual” counts the sum of the three minima before any rescaling. Dividing arbitrary weights by a common denominator does not establish this hypothesis.

The proof combines the earlier exact laws, elementary combinatorial reductions below and new finite comparisons in TABLES.md. All inequalities are for the finite criterion. We have no reduction bounding the size of D required for unrestricted optimality.

## Premises and notation

Use ../round03/INCIDENCE.md, ../round02/INTEGER.md and the underlying checkpoint's high/K7_NEXT_RETURN/PROOF.md, high/conflicts/CONFLICTS.md and review/integer/INTEGER_CUT_NOTE.md. In each type t, let V_t be the optimized cut with boundary fixed. At a canonical input x in the ternary cube, the globals have their named colors. Type t is satisfied when the sum of x is t modulo 3. Write C_t for its minimum on satisfying inputs, D for the sum of the C_t, and B for the largest sum of the V_t over a common boundary, allowing every collision.

Suppose 119B<117D. The unrestricted bound in checkpoint 01 high/OTHER_RESULTS.md (the two discovery/proof7 tables) leaves only (178,175) and (237,233) through 295. For 239 through 295 this is just division, checked again in proof/range.py. At either surviving scale work after privatizing every global exclusive to one type. B is unchanged and D cannot decrease since the old witnesses are available. Even an increase by one is impossible by the same unrestricted bound. All prior screens apply afresh. Keep the names of unused slots as isolates. Remove loops and combine parallel weights. Set L=D−B, either 3 or 4. The previous theorems give the following facts.

* Every canonical boundary attains B. Write δ_t(x)=C_t−V_t(x). Then the three δ sum to L. A satisfying δ is initially only known to be nonpositive.
* There are at least two active ordinary names. Every active vertex in the combined graph has degree at least seven and every incident aggregate weight is at most its degree divided by seven rounded down. Primary-to-ordinary weight is zero. Every primary-private and ordinary-private edge is cut in every satisfying optimum.
* Use H for the sum of the three primary degrees, G for the sum at ordinary globals, J and O for the weights within these respective groups, counting each edge once. Use p0,g0,z0 for type-zero private attachments to primaries, ordinary and extra names. At 178 there are two ordinary names, 14≤G≤16, O=1, J=0, g0≤2, p0≥13. At 237, G≤23.
* The fixed-G bounds in notes/integer are recovered independently in proof/audit.py by testing integer values in each earlier fee inequality. At 178 the H caps for G=14,15,16 are 67,65,63 respectively. Do not pool the margins of separate comparisons.

New certificate IDs below each signify a strictly positive lower bound on **2142 times the excess over B**, after inserting the indicated necessary conditions into one table pair. Thus that branch is impossible. The individual assumptions and checks are specified in proof/lines.py and proof/scale.py. A negative key denotes an upper bound. TABLES.md proves why these finite comparisons are sufficient. All tables with only two visible ordinary names are used after establishing that the third is isolated.

## Primary lines and the initial split at 237

At 237 and two active ordinary names, the prior projected pairlaw has excess on a single primary-primary unit greater than its entire available budget in both types of maps. Hence J=0. With three names, G≥21, and the ordinary2 certificate after its own G fee excludes nonzero-type primary-primary edges. See proof/audit.py for a fresh count of cuts among the three primaries on each row and allocated input. The three margins in millionths rounded down are 53844841, 1867597 and 11736739. Type two is obtained by reflection. The original verification pays for the remaining blocks.

Fix the other two primary digits and delete primary i from one satisfying optimum in each type at its respective completion. Let s be the total satisfying excess over the minima and u the incident uncut weight before deletion. Reinsertion with a common color c loses the load w(c) on neighbors of that color, giving

    w(c) ≥ L + s + u,       d_i ≥ 7(L+s+u).

When the fixed digits agree, the type-zero completion is constant. All primary-primary edges are by now confined to type zero. Summing over the deleted primary yields H≥21L+14J.

At 237 with three names apply full comparisons n10 and a30. They exclude H≥89 and g0≥3, so H≤88, J=0 and g0≤2. Comparison a23 excludes O=0. At G≥22, n16 excludes O≤1. Every ordinary degree is at most nine, so all ordinary edges are unit edges and O≤3.

At 237 with two names the smaller degree is at most 11, hence O≤1. Comparisons a0, a9, a3, a6 and n0 respectively exclude G≥19, O=0, g0≥2, p0≥21 and H≥85. Thus

    14≤G≤18,    O=1,    g0≤1,    p0≤20,    H=84.

In every remaining branch, H≤21L+4, so each d_i≤7L+4. Integrality forces s=u=0 on every line and for every choice of satisfying optima. In particular, every satisfying value equals its C_t. Choose a single such witness for each input and type and keep it for every calculation below.

Write w_t(c) for the individual loads on one line. At an ordinary digit c the individual reinsertion gives w_t(c)≥δ_t(x(c)). Thus

    Σ_{c<3,t} (w_t(c)−δ_t(x(c))) + Σ_{c≥3} (w(c)−L) = d_i−7L.

All terms are nonnegative. If d_i=7L every term vanishes. The same private choices then optimize at every reinsertion including extras, because their joint value is already B. For example, at a private neighbor with edge weight a and original uncut load u_v, moving the primary to that neighbor's color must leave every alternative for the neighbor costing at least u_v+a. Its original load at the old primary color was therefore at least u_v+2a. Other alternative colors cost at least u_v+a. This recovers the contact test even though the following proof will need only aggregate loads. A single tight direction already implies all canonical δ are nonnegative.

## Six ordinary orientations

Fix a minority position and put a physical digit 1 there and 0 at the other positions. Permute the three ordinary names' colors through all six permutations, leaving extra names fixed. When a name is isolated, retain its formal position. Relabel back to named colors. These six canonical inputs are precisely the six with this minority position. The two sets of native requests for types 1 and 2 are the two cyclic triples, and each slot sees each digit once in either triple.

Delete the active ordinary vertices, keeping physical primaries and extras. Let K_t be the outside optimum and T_t the weight removed, counted once. The nonnegative integer loss

    l_t = K_t + T_t − V_t

has a constant sum l on all six requests by saturation. Each type 1 or 2 has a constant native loss n_t on its triple. At an opposite request its δ_t equals l_t−n_t. At every product of outside optima, any coloring of the deleted slots must incur at least l hits, counting uncut weight including mutual edges. Otherwise it beats B. Zero loss at a request is equivalent to an outside optimum avoiding all its attachment hits there, since the prescribed slot colors differ.

Write A_p for the sum of the six opposite deficits at this position, one per request. The native deficits are zero. Then

    A_p = 6(l−n_1−n_2) − Σ_requests l_0,
    δ_0 = L − (l−n_1−n_2) + l_0.

We show l−n_1−n_2≤1. In all cases one may arrange the slots so that greedy reinsertion costs at most two. Each slot with at most six incident units to already colored vertices costs zero, and each with at most thirteen costs at most one. With two slots this is immediate from the degrees. With three, some edge exists. For G=21 choose one endpoint second and the other last. For G≥22 the graph is connected, as O≥2. Place a degree-seven vertex second with a neighbor last. Thus the second slot is free. These orders are checked for all labeled degree and edge choices in proof/audit.py.

The only possible exception would have l=2 and n_1=n_2=0. Fix an arbitrary type-zero outside optimizer. At the first slot choose a ternary color absent from its outside neighbors, possible since g0≤2, extra edges lead to extra colors and primary-ordinary edges are absent. In each nonzero type choose the native request placing that color at that slot, and an avoiding outside optimizer. Take their product. Color the first slot with this color. Greedy completion now costs at most one in total, a contradiction. This argument allows multiplicities and handles (8,8) without a rainbow assumption. For comparison, the minimum at two adjacent slots is the sum of the two minimum outside loads plus one only when both minimum sets are the same singleton. For seven outside units on each side a total minimum of two requires two rainbows, checked by integer partitions.

Consequently A_p≤6 and δ_0≥L−1 everywhere on the 18 minority inputs. Put A=Σ_p A_p≤18. By saturation, the sum of δ_0 over those inputs is 18L−A. At positive contrast of either type the corresponding opposite loss is above its native loss somewhere. For two slots with a degree-seven vertex, l≤1 just by coloring that vertex first. At (8,8), if l=2 all outside products are rainbow at both slots, and independent choices fix each type's palettes. A type with zero native loss therefore has zero loss on all six. Positive contrast would require a native loss of one and an opposite loss of two, forcing the other type to have zero native loss and hence zero loss everywhere. Type zero would need to hit all three native requests of the first type, impossible with at most two ordinary-private contacts. This independently verifies the contrast premise in notes/ordinary/ORDINARY.md. At 178 on such a position with l=1 the two nonzero native losses are zero, and K_t+T_t equals C_t there for both nonzero types and C_0−2 for type zero. This gives the three bridge identities. We will also use the weaker unconditional formulas above, so no positivity is presumed at the other positions.

## Charged loads

In each primary deletion count the type-zero ordinary loads, split into U if the other two digits agree and D if they differ. Denote their totals by zeroU, zeroD. The suffix D here means different. There is no primary-primary or primary-ordinary weight and primary-extra neighbors have extra colors, so these loads involve only private neighbors. Every minority target occurs once with other digits equal and twice with them different, according as the changed digit is or is not the minority. Thus

    zeroU ≥ 18L−A,         zeroD ≥ 2(18L−A).

At H=21L these are equalities. For the nonzero types, count loads to the opposite nonzero sum as opp, and to sum zero as same. The latter label is a file convention. At H=21L the identical line argument gives

    oppU=A,   oppD=2A,   sameU=9L,   sameD=18L.

For the last two equalities, sum the two nonzero deficits at each sum-zero target. The three constants each have three equal-other-digit directions, and the six permutations each have three different-other-digit directions. These identities hold for the same chosen witnesses, irrespective of ties. They charge every actual contact, with multiplicity, in the known direction. A vertex appearing in several directions cannot receive incompatible private colors.

At 237 with three ordinary names, zeroU≥54 and zeroD≥108. The full certificate n20 with G≥21 and O≤3 now excludes the entire three-name branch. This step uses neither a projected law nor a tight primary.

## Two-slot support audit

Order the slots by increasing degree. Rename them 1 and 0 respectively by relabeling ternary colors and names together, exchanging the nonzero type indices if necessary. This is a change of notation allowed without swap symmetry. For each physical minority position with A_p>0 we need avoiding native choices. When G≤15, l≤1 so necessarily l=1 and both native losses vanish. At G=16 the same conclusion follows at (7,9) by the degree-seven argument and at (8,8) by the fixed-rainbow argument above.

Take the very same six satisfying witnesses already chosen, transported into this physical orientation. Each restricts to an outside optimum, since its loss is zero. The two triples of requests are (i+1,i) and (i−1,i) for i modulo three. Record the sets of ternary colors displayed at each slot, using an arbitrary type-zero outside optimum and the six nonzero choices. For each of the nine independent products, let S be a slot's union and m the sum of its three set sizes. An outside degree d can show at most d−m distinct extras. Either one slot displays all seven colors, or both display identical sets of six. This follows by choosing two distinct missing colors if possible. The latter case requires equal ternary unions and at least 6−|S| extras at both slots. The bounds are necessary even when several edges display the same color. No surviving sets are assumed realizable.

For a given opposite request, a loss of one requires a hit in **all three** chosen outside optima of that type. This bounds A_p from above using only the recorded sets. The independent set enumeration in proof/ordinary.py and proof/audit.py gives

| Degrees | Arrays | Maximum number of forced opposite hits allowed | Arrays allowing six |
|---|---:|---:|---:|
| 7,7 | 0 | none | 0 |
| 7,8 | 18 | 4 | 0 |
| 7,9 | 16,285 | 6 | 1 |
| 8,8 | 7,565 | 6 | 2 |

At 178, G=14 is already impossible. To see why some A_p is positive, take the native law for type two. It pays the 117/119 targets for type zero and type two, so under strict improvement type one must miss its own target there. Its own native law pays that target. Their difference is (6/17)(U_1−U_2) on boundaries, with U_t uniform on the nine canonical inputs of type t. Hence the mean of δ_1 on the opposite triple is positive for some minority position. Exchanging types gives the same conclusion for δ_2, possibly at another position. Their combined sum A is positive, contradicting the first row at G=14. At G=15 the nonzero choices force the type-zero support uniquely across all its outside optima. The high slot has nonempty ternary support and the low slot is empty or shows the same singleton. This recovers the stated bridge consequences, including g0≥1. A high-slot hit gives δ_0=3 on at least one request in each triple at a contrast position. More generally, at every type-zero satisfying input, changing one digit to its two alternatives costs at most the primary-private weight there in sum. At a contrast position this gives at least five at that primary by using constants, and at least three at either other primary by changing a distinct input to the target with deficit three. The aggregate test below supersedes further incidence splitting.

## Finish at 178

* At G≤15 each A_p≤4, including positions without positive A_p. Hence A≤12. For G=15 use **small** with zeroU≥42, zeroD≥84 and O=1. Its margin exceeds 12.32368.
* At G=16 all primaries are tight. If any minority target x has δ_0=3, for **each** i choose the sum-zero input differing from x at i. The two alternative digits give x and another minority target with deficit at least two. The i-th primary has type-zero private weight at least five. Thus p0≥15, excluded by **uniform**.
* Otherwise all minority deficits of type zero are two by integrality, saturation and tightness. Then A=18. Use **p18** with H=63, p0≥13, zeroU=36, zeroU+zeroD=108, oppD=36, sameU=27 and sameD=54. Its margin exceeds 1.81992.

This covers every loose direction in the smaller case. It avoids enumerating named graphs, since the charged sums exclude even a relaxation containing all their possible incidence splits.

## Finish at 237

In the remaining two-name case all primaries are tight. Comparison a14 excludes zeroD≥112, so A≥17. At G≤15 the preceding array bound gives A≤12. At G≥16, comparison n2 excludes A=17 using the displayed equalities. Thus A=18. Every minority target has δ_0=3 and opposite deficit one. Each type-zero primary has private weight at least six, hence 18≤p0≤20.

At every sum-zero target z both nonzero deficits equal two. Indeed, for t=1,2 subtract t modulo three at any two positions of z. This produces a satisfying input of type t. Each single change back gives an opposite input costing exactly one by tightness. Using the unchanged private witness, the two changes together cost two because J=0. Saturation forces equality in both types. The resulting complete array of δ is

| Sum | Type zero | Type one | Type two |
|---:|---:|---:|---:|
| 0 | 0 | 2 | 2 |
| 1 | 3 | 0 | 1 |
| 2 | 3 | 1 | 0 |

This permits the adjusted comparison adj1, which excludes G≥17. Only G=16 remains. Every position must allow six opposite hits. The three surviving arrays in the last column of the support table have an important rigidity. For each of the six nonzero choices some product has exactly two ternary colors visible at both slots, with the sums of mask sizes at both slots equal to the corresponding outside degree minus four. Four distinct extra colors must appear at each. Hence each recorded ternary occurrence is a single unit and no further ternary occurrence is possible in that choice. The other units are all extra-colored, including any fixed extra edges. This checks multiplicity and the full extra support without assigning artificial identities to neighbors.

Normalize each nonzero input by reflecting type two and rotating the majority digit to zero. For each normalized ordinary slot j count private neighbors displaying j+1 or j−1 modulo three, across the chosen witnesses of both nonzero types. Call these f_j and b_j. The physical orientation already has majority zero and minority one. The permutation from physical colors to named ones, followed by the stated normalization, fixes 0 and 1 and therefore all three digits. Thus a physical slot displaying the prescribed digit y becomes normalized slot y, and its neighbor of color x remains x. In proof/audit.py a second computation explicitly transports the named slots and primary digits and obtains the same counts. Two provisional checks used an extra relabeling or shift. Their assignments of counts to cases have been discarded.

For one minority position the (7,9) array gives forward counts (3,3,3) and backward counts (3,3,3). The two (8,8) arrays give (4,4,4) with (2,2,2), or the reverse. The actual degrees stay fixed across positions. Therefore all f_j are a common f, all b_j are 18−f, and f belongs to {6,8,9,10,12}. The selected tables use exactly these totals.

* For f=6,8,12 use u6,u8,u12 respectively.
* For f=10 use ten0 through ten5, indexed by 2(p0−18)+g0 with g0 in {0,1}.
* For f=9 use c followed by p0, g0 and 9 in the file naming convention, except at (p0,g0)=(18,0). There l4 excludes z0≤35 and b2 excludes z0≥36. The latter uses the special type-zero marginal in TABLES.md.

Each individual branch has positive rational margin. No optimizer or choice of witness needs to be unique. This completes both integer exclusions.
