# Weighted paths at seven and stars at eight

## Statement and conventions

For type one at seven colors the reflected estimate holds on every private four-vertex path. For type one at eight colors it holds on every finite private star. All private-to-boundary weights and private edge weights can be arbitrary nonnegative reals, with zeros allowed. Reversing the roles of ordinary names and digits 1 and 2 gives type two. These assertions concern the indicated components. They do not assume that the graphs have symmetric weights.

Use the embedded checkpoint's high/K7_NEXT_RETURN/PROOF.md §§1–3 and 5, high/TRIPLES.md, high/pairs/ and ../round02/STARS.md. Put k=7 or 8, Q=2142 or 2682, r=(Q−36)/Q, h=(Q−36)/9=234 or 294. Let W be total component weight, ℓ(b) the minimum uncut weight for a pinned boundary b and F=W−ℓ the maximum cut. The first three boundary slots are primaries. Slots 3 through k+2 are names 0 through k−1. Input u[3a+j] has all globals set by name and primaries a except for a+1 modulo 3 in position j, starting at zero. These are the nine canonical type-one inputs.

Write L for the checkpoint seed measure of mass Q on ordered boundary equality patterns and M for the average of its three ordinary-slot rotations, the reflected measure Qμ′. The checkpoint verifies the identity including collisions. A normalized pattern numbers colors by first appearance. Colorings of it transfer to any realization by a permutation of all k colors, extending the bijection arbitrarily on unused colors. Our claim is

    M·ℓ ≤ 36W + h Σ_u ℓ(u).                                             (R)

Equivalently E_{μ′} F ≥ r A₁(F) with A₁ the canonical mean.

Choose a whole-component optimum on each u, resolving ties arbitrarily. Rotate each majority block, moving the ordinary names with the ordinary digits, so that the block is 100,010,001 in that order. Each vertex now has a three-digit word in base k, first digit most significant. The fixed words are the three primary columns followed by the constant words. Write A_e for the number of agreements at edge e in this block, w_e for its weight. The seed correction η_e is the appropriate entry of adjust divided by the seed denominator on private attachments to ordinary names, zero elsewhere. The frame test is

    L·ℓ ≤ Σ_e (36 + 3h A_e + η_e) w_e.                                (S)

The average of the three tests gives (R), since the corrections sum to zero and the chosen costs are optimal. A strict violation of (R) therefore violates (S) in some frame. We work in such a frame. Permuting primary slots together with word positions, or extra slots together with extra digits, preserves both measures, the input set and all budgets. This follows also by applying adjacent exchanges in the verified seed symmetries. All actions must be applied to the entire component.

## One mixture for the whole component

Let T be a nonnegative vector whose weighted cost is at most the sum of losses on the six inputs outside this frame. If both tests fail, every convex combination, including the endpoints, gives a strict lower bound on the cost of any plan with the indicated marginal. Thus it suffices to find t in [0,1] and a random coloring with marginal (1−t)L+tM and uncut mass on each edge at most

    (1−t)(36 + 3h A_e + η_e) + t(36 + h(A_e + T_e)).                     (C)

This suffices because the true minimum is at most any coloring cost. All inequalities may be multiplied by nonnegative real weights. The charge T can depend on the weights and the chosen optima. A repeated leaf can sample independently given its parent and the boundary. At a path, first sample a joint pair of middle colors, then the two conditional endpoints. Conditional laws are only required on positive atoms.

For a leaf, indices 0 through k+2 refer to attachments, index k+3 to the edge toward its parent. A charge list gives multiplicities. Use

    I = {0,1,2,3} ∪ {6,…,k+2},  J = {0,1,2,4} ∪ {6,…,k+2}.

Each of u[3..5] displays all k colors on I, and each of u[6..8] on J. For word 222 a leaf may pay three times a cheapest attachment in I plus three times one in J. If both choices are a single primary p, take instead three copies of p and three of a cheapest other slot in the union. Removing p still leaves all colors on four inputs. Those four hits plus the other two pay the proposed charge, since p was cheapest. Place the two slots in the allowed block order. This argument only spends the leaf's own attachments. It is valid independently of any choices made at other vertices.

## Seven colors, the seed part

Use ../round02/proof/path.py, ../round02/tables/path.json and the review/mixed checker, rectangles and couplings. For each unordered distinct middle-pair orbit use one representative (i,j). Reverse the path if necessary. Each old rectangle lists excluded endpoints on the two sides. Compatible-state sets compress the residual search. The checker independently unions bit masks for the right endpoints at every left word. Equal middle words are covered by the previous proof. For distinct pairs the orbit-size multiplier is twice the unordered orbit size.

| Certified in the frame | Full orbits | Partial | None | Ordered quadruples including equal middles |
|---|---:|---:|---:|---:|
| Round 02 | 575 | 54 | 421 | 8,340,064,225 |
| With reviewed mixtures | 589 | 68 | 393 | 8,799,368,233 |
| With new seed joints | 1,042 | 8 | 0 | 13,841,155,489 |

All 461 incomplete orbits have new tables, totaling 709 joint laws and 357,519 conditional allocations. Each table is one rectangle of allowed words. It is valid for a double star if all leaves on each side fit that side of a single rectangle, in the same orientation. This is a sufficient frame test. To deduce a reflected estimate from these seed rectangles alone, check every majority frame. The 131,712 remaining ordered quadruples are gaps in this union. Neither a failed pricing LP nor an uncovered quadruple proves seed infeasibility.

## Seven colors, mixed part

The 3,430 remaining representative quadruples all transport to one of the following triples (i,j,x), with arbitrary far leaf y. The path order is x,i,j,y. The checker tests these transports explicitly, allowing reversal.

    (9,50,112)    (9,112,50)     (10,50,168)   (10,168,50)
    (74,157,225)  (66,107,169)   (66,169,107)  (114,171,228)

Skip a whole quadruple if listed in the next section. In the other cases y uses the rule for 222 (code 114) or an empty list. All unspecified charges vanish.

* For 9, 10 and 74 no further charges are needed.
* For 66 read colors c,d of i,j in a common optimum at u[5]=112. Charge all their matching attachments at this input and one joining hit if c=d. At x use all hits of its actual color against the boundary augmented by c. All seven alternatives are checked. Extra permutations fixing 3 give 26 ordered (c,d) cases per orientation. They preserve the three specified words and the exceptional y in that orientation.
* For 114 the exceptional y=114 is handled separately. In each off block take a whole-path optimum of least loss among the three inputs. The sum pays three times each selected loss. Choose an actual matching attachment a in I and b in J respectively at i and charge each three times. Primary permutations and exchange of the two unused extra names 5,6 reduce the ordered choices while preserving the constant specified words. If b=6, the color at i is 3. Vertex j sees all colors on J augmented by the joining edge, removing slot 6. Choose one actual hit there and triple it. If b=7, do the same at x removing slot 7 and using its edge to i. The selected incidences are disjoint. The uncharged far leaf may be arbitrary.

The 119 mixed joints check 44,498 leaf allocations. In particular the proof does not combine two independently optimized center marginals after seeing different endpoints.

## Seven colors, five remaining quadruples

In (i,j,x,y) order these are

    (9,50,112,114)  (10,50,168,114)  (66,107,169,64)
    (66,169,107,114)  (114,171,228,114).

Use an independent disjunction on actual off-input losses. Number the first 40 edges as ten attachments per vertex in the displayed order, then the edges ix, jy, ij. For every off input enumerate the 7⁴ assignments as 43-bit uncut masks. For the third case keep six lists with multiplier f=1. For the others take the union of the three lists in each block and f=3, choosing a least-loss whole optimum in each block. For any such selections the sum of off losses pays f times their combined incidences.

At an internal tree node choose one list. Every current mask in that list must contain some child mask. For that child retain **all** current masks containing its label. At a terminal node take T to be f times the sum of the intersections of the surviving lists, one intersection per list. This lower charge is valid for every selection reaching the node. Overlapping branches are harmless.

A plan assigns four colors at each of the 381 patterns. Compute vectors of actual uncut masses minus the right side of (S) for L, and minus 36+h A for M. For the latter subtract hT as well. All vectors use the seed denominator. Each terminal names a nonempty positive integer combination of these vectors which is componentwise nonpositive. Dividing by the coefficient sum gives the required bound. The checker equivalently computes the minimum integer T needed in each coordinate and compares the guaranteed charges. It never uses an optimality assertion about the plans. There are 1,706 deterministic plans, 6,360 mixtures and 12,297 tree nodes across five files.

This contradicts simultaneous strict failure and proves (R). Combined with the previous stars and triangles, a surviving positive-deficit component at seven with exactly four private vertices must contain a cycle. A strict gain needs a positive-deficit component in both nonzero types, by the two signed laws. The full nine-digit word restriction, pinning, low-degree peeling and additivity argument of ../round02/STARS.md remains applicable.

## Eight colors

There are 25 center orbits. The 21 seed orbits cover 392 of the 512 center words, with every leaf word simultaneously available. The other four representatives have the following choices.

| Center code | Word | t | Additional charge |
|---|---|---:|---|
| 75 | 113 | 1/12 | none |
| 91 | 133 | 1/7 | none |
| 92 | 134 | 1/12 | none |
| 83 | 123 | 1/6 | u[5] |

All four use the 222 rule at leaves of code 146. For 83 choose the actual center color c at u[5] and charge its matching attachments. Extra permutations fixing 3 reduce c to 0 through 4. On leaves 138, 217 and 201 use every hit of the actual leaf color at that input, including the possible hit on c. Each of the eight alternatives is checked per such word. All other leaves use zero. Apply the same extra permutation to all leaves before using the table. The single selected optimum and the disjoint 222 payments justify the charges even with arbitrary repetitions. This proves (R) for all weighted stars, and hence removes all stars from the opposite-law penalty at eight.

## Exact encoding

The proof directories are certificates/seed, mix, plans and stars8. The scripts proof/paths.py and proof/stars8.py with split8.py use integer arithmetic. D_seed denotes den from the appropriate high/pairs/pair file, distinct from gadget D.

* In a seven-color seed file the pair is followed by a list of [e,h′,P,sides], with h′=0. A mixed file holds the pair and one such record with t=h′/e. The denominator is e D_seed. Atoms [49r+7c+d,m] give the pattern r, two colors and positive numerator. The seed order is the original one. Mixed order is lexicographic on the union of the three rotations. At eight a seed file is [i,e,P,A] with index 8r+c and denominator e D_seed. A mixed file is [i,c,d,e,P,A] with t=1/d and denominator 3de D_seed. Here c is the charge case, with −1 for no selected center color.
* In a conditional record [word,charges,z], z starts with base64 default colors on the ordered parent marginal. Additional data either give an explicit split denominator and transfers or the rows and columns of a small square system recovering candidate transfers. A column number is k times the marginal index plus its alternative color. Every candidate is checked for nonnegativity, available mass and all attachment and edge budgets, independently of how it was obtained. No transfer is needed if the defaults already pass.
* A plan file holds words, multiplier, base64 plans, sparse mixtures and the tree. Coefficient index 2j uses plan j on L, 2j+1 on M. A tree leaf is an integer mixture index. An internal node is a list index with pairs of child masks and subtrees.
